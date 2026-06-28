# 05 — Firmware Architecture

> **Classification:** INTERNAL — CONFIDENTIAL  
> **Last Updated:** June 2026  
> **Note:** This section is primarily `[INFERENCE]` and `[RECOMMENDATION]` as firmware details are not publicly available.

---

## 5.1 Firmware State Machine

`[INFERENCE]` `Confidence: HIGH` — Standard for AIS-140 GPS trackers:

```mermaid
stateDiagram-v2
    [*] --> BOOT
    BOOT --> SELF_TEST: Power on
    SELF_TEST --> INIT_MODEM: All tests pass
    SELF_TEST --> ERROR_STATE: Test failure
    INIT_MODEM --> CONNECTING: Modem initialized
    CONNECTING --> ONLINE: Server connected
    CONNECTING --> OFFLINE_MODE: Connection failed (retry queue)
    ONLINE --> TRACKING: GPS fix acquired
    ONLINE --> GPS_SEARCHING: No GPS fix
    GPS_SEARCHING --> TRACKING: Fix acquired
    GPS_SEARCHING --> OFFLINE_MODE: Timeout (use last known)
    TRACKING --> TRACKING: Normal operation (5-sec GPS push)
    TRACKING --> ALERT_STATE: Event detected (SOS, speed, tamper)
    ALERT_STATE --> TRACKING: Alert acknowledged/cleared
    TRACKING --> OFFLINE_MODE: Connection lost
    OFFLINE_MODE --> CONNECTING: Connection restored
    OFFLINE_MODE --> OFFLINE_MODE: Buffer GPS data locally
    TRACKING --> SLEEP_MODE: Ignition off + timeout
    SLEEP_MODE --> BOOT: Ignition on / motion detected
    ERROR_STATE --> BOOT: Watchdog reset
```

### 5.1.1 State Descriptions

| State | Description | Actions |
|-------|-------------|---------|
| **BOOT** | Power-on initialization | Load config from flash, initialize peripherals, check firmware version |
| **SELF_TEST** | Hardware verification | Test GPS module, LTE modem, accelerometer, battery level, SIM status |
| **INIT_MODEM** | Cellular initialization | APN configuration, SIM registration, signal strength check |
| **CONNECTING** | Server connection | TLS handshake with NeoTrack server, device authentication |
| **ONLINE** | Connected state | Ready to transmit data, receive commands |
| **GPS_SEARCHING** | Acquiring satellite fix | Cold/warm/hot start, antenna status check |
| **TRACKING** | Normal operation | GPS sampling, data transmission, sensor monitoring |
| **ALERT_STATE** | Event processing | Priority data transmission, alarm escalation |
| **OFFLINE_MODE** | Disconnected operation | Buffer data to flash/SD, periodic reconnection attempts |
| **SLEEP_MODE** | Low-power state | Wake on motion (accelerometer), periodic heartbeat |
| **ERROR_STATE** | Fault recovery | Log error, attempt recovery, watchdog reset if stuck |

---

## 5.2 Data Transmission Protocol

### 5.2.1 GPS Data Packet Structure

`[INFERENCE]` `Confidence: MEDIUM`:

```c
typedef struct {
    uint32_t device_id;          // Unique device identifier
    uint32_t timestamp;          // Unix epoch timestamp
    float    latitude;           // Decimal degrees
    float    longitude;          // Decimal degrees
    float    altitude;           // Meters above sea level
    float    speed;              // km/h
    float    heading;            // 0-360 degrees
    uint8_t  satellite_count;    // Number of satellites
    float    hdop;               // Horizontal dilution of precision
    uint16_t battery_voltage;    // mV
    uint16_t vehicle_voltage;    // mV
    uint8_t  ignition_status;    // 0=off, 1=on
    uint8_t  gps_valid;          // 0=invalid, 1=valid
    uint8_t  gsm_signal;         // 0-31 (CSQ)
    uint32_t odometer;           // Total distance in meters
    uint16_t event_code;         // Event code: 0=normal, 1=hardware SOS button, 2=speed, 3=rapid-tap RFID SOS, 4=unauthorized RFID board attempt
    uint8_t  digital_inputs;     // Bitmask: door, ignition, etc.
    float    accel_x;            // Accelerometer X (g)
    float    accel_y;            // Accelerometer Y (g)
    float    accel_z;            // Accelerometer Z (g)
    uint8_t  rfid_tag_count;     // Number of RFID tags in payload
    // Followed by variable-length RFID tag data
} __attribute__((packed)) GPSPacket;
```

### 5.2.2 Communication Protocols

| Protocol | Usage | Reasoning |
|----------|-------|-----------|
| **MQTT** | Primary data transmission | Lightweight, bidirectional, ideal for IoT | `[INFERENCE]` `Confidence: HIGH` |
| **HTTPS** | Firmware updates, configuration | Secure, firewall-friendly | `[INFERENCE]` `Confidence: HIGH` |
| **TCP (raw)** | Legacy protocol fallback | Some AIS-140 servers require raw TCP | `[INFERENCE]` `Confidence: MEDIUM` |
| **CoAP** | Alternative lightweight protocol | Less common but growing | `[INFERENCE]` `Confidence: LOW` |

### 5.2.3 MQTT Topic Structure

`[INFERENCE]` `Confidence: MEDIUM`:

```
neotrack/
├── {device_id}/
│   ├── gps          # GPS location data (publish every 5 sec)
│   ├── rfid         # RFID tag events (publish on event)
│   ├── alert        # Alert events (publish on event)
│   ├── status       # Device status heartbeat (every 60 sec)
│   ├── config       # Configuration commands (subscribe)
│   ├── ota          # Firmware update commands (subscribe)
│   └── ack          # Acknowledgments (publish)
```

---

## 5.3 Offline Caching Strategy

`[INFERENCE]` `Confidence: HIGH` — Essential for Indian deployment where cellular coverage is inconsistent:

```
┌──────────────────────────────────────────────┐
│           OFFLINE DATA FLOW                   │
├──────────────────────────────────────────────┤
│                                               │
│  GPS Data → Buffer (RAM, 1000 points)        │
│     │                                         │
│     ├── If Online → Send immediately          │
│     │     └── If ACK received → Clear buffer  │
│     │     └── If no ACK → Retain in buffer    │
│     │                                         │
│     └── If Offline → Write to Flash/SD        │
│           └── Circular buffer (24h capacity)  │
│           └── Priority queue (alerts first)   │
│                                               │
│  When reconnected:                            │
│  ├── Send buffered alerts first (FIFO)       │
│  ├── Then send GPS history (batch upload)    │
│  └── Throttle to avoid server overload       │
│                                               │
│  RFID Events → Never discard                  │
│  ├── Validate locally against sync'd whitelist│
│  │     └── If invalid: Trigger negative buzzer│
│  │     └── If valid: Log board/deboard event  │
│  ├── Monitor scan frequency of each card ID   │
│  │     └── If 5 scans of same card in 5s      │
│  │           └── Set event_code = 3 (Silent)  │
│  │           └── Bypass queue, send priority  │
│  ├── Write to Flash immediately              │
│  ├── Send when connected                     │
│  └── Retry until server ACK received         │
└──────────────────────────────────────────────┘
```

---

## 5.4 OTA (Over-The-Air) Update Architecture

`[INFERENCE]` `Confidence: MEDIUM`:

```mermaid
sequenceDiagram
    participant Server as NeoTrack Server
    participant Device as GPS Tracker
    participant Flash as Device Flash
    
    Server->>Device: MQTT: OTA update available (version, size, checksum)
    Device->>Device: Check current version
    alt Update needed
        Device->>Server: HTTPS: Download firmware binary
        Server->>Device: Firmware binary (signed, encrypted)
        Device->>Flash: Write to secondary partition (A/B scheme)
        Device->>Device: Verify checksum (SHA-256)
        alt Checksum valid
            Device->>Device: Set boot flag to new partition
            Device->>Device: Reboot
            Device->>Device: Boot from new partition
            Device->>Server: Report: OTA success, new version
        else Checksum invalid
            Device->>Server: Report: OTA failed, checksum mismatch
            Device->>Device: Remain on current firmware
        end
    end
```

### OTA Safety Mechanisms

| Mechanism | Purpose | Implementation |
|-----------|---------|---------------|
| **A/B Partitioning** | Rollback capability | Dual firmware partitions, boot from working one |
| **Firmware Signing** | Prevent unauthorized firmware | RSA/ECDSA signature verification |
| **Checksum Verification** | Data integrity | SHA-256 hash comparison |
| **Watchdog Timer** | Recovery from bad firmware | If new firmware doesn't report health in 60s, revert |
| **Staged Rollout** | Minimize blast radius | Update 1% → 10% → 50% → 100% of fleet |
| **Retry Logic** | Handle download failures | Exponential backoff, resume support |

---

## 5.5 Security Architecture (Firmware Level)

### 5.5.1 Device Identity & Authentication

| Security Feature | Implementation | Recommendation |
|-----------------|---------------|----------------|
| **Device ID** | Unique ID burned in factory | Use hardware-backed unique ID (eFuse) |
| **Authentication** | `[INFERENCE]` API key or certificate-based | **Recommend:** Mutual TLS (mTLS) with per-device certificates |
| **Secure Boot** | `[INFERENCE]` `Confidence: LOW` — Unlikely in current implementation | **Recommend:** Enable secure boot chain (ROM → bootloader → firmware) |
| **Encryption** | TLS 1.2/1.3 for data in transit | Ensure TLS 1.3, disable legacy ciphers |
| **Key Storage** | `[INFERENCE]` Flash-based | **Recommend:** Hardware secure element (ATECC608B) |
| **Tamper Detection** | Accelerometer-based | Add enclosure switch, light sensor, voltage monitoring |

### 5.5.2 Recommended Security Improvements for Competing Product

```
┌───────────────────────────────────────────────────────────────┐
│              FIRMWARE SECURITY STACK (RECOMMENDED)             │
├───────────────────────────────────────────────────────────────┤
│                                                                │
│  Layer 1: Hardware Root of Trust                               │
│  ├── Secure element (ATECC608B / SE050)                       │
│  ├── Hardware-unique key (HUK) in eFuse                       │
│  └── Tamper-resistant key storage                             │
│                                                                │
│  Layer 2: Secure Boot Chain                                    │
│  ├── ROM bootloader verifies 1st stage                        │
│  ├── 1st stage verifies 2nd stage                             │
│  ├── 2nd stage verifies application firmware                  │
│  └── All signatures use ECDSA P-256                           │
│                                                                │
│  Layer 3: Runtime Security                                     │
│  ├── Mutual TLS (mTLS) with per-device X.509 certificates    │
│  ├── Certificate rotation via device management API           │
│  ├── Encrypted flash storage for sensitive data               │
│  └── Watchdog timer (hardware + software)                     │
│                                                                │
│  Layer 4: Communication Security                               │
│  ├── TLS 1.3 only (disable TLS 1.2 and below)               │
│  ├── Certificate pinning for server endpoints                 │
│  ├── Payload encryption (AES-256-GCM) on top of TLS         │
│  └── Anti-replay protection (sequence numbers)                │
│                                                                │
│  Layer 5: Physical Security                                    │
│  ├── Tamper-evident enclosure with micro-switch               │
│  ├── Light sensor (detects enclosure opening)                 │
│  ├── Accelerometer tamper detection                           │
│  └── Remote disable capability via server command             │
│                                                                │
└───────────────────────────────────────────────────────────────┘
```

---

## 5.6 Power Management

### 5.6.1 Power Consumption Budget

`[INFERENCE]` `Confidence: MEDIUM`:

| Component | Active (mA) | Sleep (mA) | Peak (mA) |
|-----------|-------------|------------|-----------|
| MCU (ESP32/STM32) | 80-240 | 0.01-0.15 | 500 |
| GNSS Module | 25-40 | 0.01 | 50 |
| 4G LTE Module | 50-200 | 1-5 | 2000 (TX burst) |
| Accelerometer | 0.1-0.5 | 0.001 | 1 |
| RFID Reader | 0 (separate) | 0 | 0 |
| LEDs | 5-20 | 0 | 20 |
| **Total** | **~160-500** | **~5-10** | **~2,570** |

### 5.6.2 Battery Life (Backup Mode)

With a 1000mAh Li-Ion battery:
- **Active tracking:** ~2-6 hours (depends on transmission frequency)
- **Sleep with periodic heartbeat:** ~100-200 hours (4-8 days)
- **This meets AIS-140 requirement for backup operation**

---

> **CTO Note:** The firmware is the least visible but most critical component. A bug in firmware means physically visiting each vehicle for a fix. Invest heavily in OTA reliability, staged rollouts, and automatic rollback. The best IoT companies (Tesla, Ring, etc.) can update millions of devices overnight without human intervention.

> **Startup Note:** Don't build firmware from scratch initially. Use reference designs from Quectel or SIMCom that come with pre-built firmware for GPS tracking. Customize the application layer on top. Custom firmware should be a Year 2 investment after proving product-market fit.
