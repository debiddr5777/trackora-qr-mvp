# 04 — Hardware Reverse Engineering

> **Classification:** INTERNAL — CONFIDENTIAL  
> **Last Updated:** June 2026  
> **Confidence Level:** Most of this section is `[INFERENCE]` based on industry standards, AIS-140 requirements, and observable product features.

---

## 4.1 Hardware Ecosystem Overview

NeoTrack's hardware stack consists of multiple device categories installed in each vehicle:

```
┌──────────────────────────────────────────────────────────────────────┐
│                    VEHICLE HARDWARE ECOSYSTEM                        │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │
│  │ GPS Tracker   │  │ RFID Reader  │  │ MDVR/CCTV    │              │
│  │ (AIS-140)     │  │ (UHF 865MHz) │  │ System       │              │
│  │               │  │              │  │              │              │
│  │ • GPS+NavIC   │  │ • Card reader│  │ • 4-ch DVR   │              │
│  │ • 4G LTE      │  │ • USB/Serial │  │ • 4G modem   │              │
│  │ • SOS button  │  │ • Antenna    │  │ • 4 cameras  │              │
│  │ • Accelero.   │  │              │  │ • Storage    │              │
│  │ • Internal    │  │              │  │ • Cloud sync │              │
│  │   battery     │  │              │  │              │              │
│  │ • Tamper-     │  │              │  │              │              │
│  │   evident     │  │              │  │              │              │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘              │
│         │                  │                  │                      │
│         └──────────────────┼──────────────────┘                      │
│                            │                                         │
│                     ┌──────┴───────┐                                 │
│                     │ Vehicle Power │                                 │
│                     │ 12V/24V DC    │                                 │
│                     └──────────────┘                                 │
└──────────────────────────────────────────────────────────────────────┘
```

---

## 4.2 GPS Tracking Device — Detailed BOM Estimate

### 4.2.1 AIS-140 Compliant Vehicle Location Tracking Device (VLTD)

`[INFERENCE]` `Confidence: HIGH` — Based on AIS-140 requirements and typical Indian GPS tracker designs:

#### Microcontroller Options

| Component | Likely Option | Alternatives | Est. Cost | Reasoning |
|-----------|--------------|-------------|-----------|-----------|
| **MCU** | **ESP32-S3** or **STM32L4** | ARM Cortex-M4/M7, NXP LPC | $2-5 | ESP32 is extremely popular in Indian IoT; STM32 for more professional designs |
| **Alt: SoC Module** | Quectel SC200E (Android-based) | SIMCom A7670, Fibocom | $15-25 | Some trackers use cellular SoC modules that handle both MCU + modem functions |

> **Engineering Note:** For AIS-140 compliance, many Indian manufacturers use all-in-one cellular modules from Quectel or SIMCom that combine the MCU, cellular modem, and GNSS receiver into a single module. This dramatically simplifies the PCB design and reduces BOM cost.

#### GNSS (GPS + NavIC) Module

| Component | Likely Option | Alternatives | Est. Cost | Reasoning |
|-----------|--------------|-------------|-----------|-----------|
| **GNSS Module** | **u-blox NEO-M8N** or **Quectel L76K** | MediaTek MT3339, ISRO NavIC-capable modules | $3-8 | Must support GPS + NavIC (IRNSS) for AIS-140 compliance |
| **GNSS Antenna** | Active patch antenna (25x25mm) | Helical, chip antenna | $1-3 | Magnetic mount or internal patch |

#### Cellular (4G LTE) Module

| Component | Likely Option | Alternatives | Est. Cost | Reasoning |
|-----------|--------------|-------------|-----------|-----------|
| **LTE Module** | **Quectel EC200U-CN** or **SIMCom A7672S** | Fibocom L610, u-blox SARA-R5 | $8-15 | 4G Cat-1 modules are standard for AIS-140 trackers; must support Indian LTE bands |
| **SIM Card Holder** | Standard SIM / eSIM | Nano SIM, Dual SIM | $0.50 | Some designs use dual SIM for reliability |
| **4G Antenna** | PCB trace antenna or external SMA | FPC antenna, chip antenna | $0.50-2 | Vehicle mounting typically uses external antenna for better signal |

#### Motion Sensors

| Component | Likely Option | Alternatives | Est. Cost | Reasoning |
|-----------|--------------|-------------|-----------|-----------|
| **Accelerometer** | **MPU6050** or **LIS2DH12** | ADXL345, BMA456 | $1-3 | Required for harsh braking, sudden acceleration, tamper detection |
| **Gyroscope** | Included in MPU6050 (6-axis IMU) | Separate MEMS gyro | — | Combined with accelerometer for accident detection |

#### Power Management

| Component | Likely Option | Alternatives | Est. Cost | Reasoning |
|-----------|--------------|-------------|-----------|-----------|
| **Vehicle Input** | 9-36V DC input range | Fixed 12V/24V | — | Must handle both car (12V) and bus (24V) systems |
| **Voltage Regulator** | LM2596 / MP2315 (buck converter) | Linear regulators (less efficient) | $0.50-2 | Step-down from 12-24V to 3.3V/5V |
| **Backup Battery** | Li-Ion 3.7V, 500-1000mAh | Li-Po, supercapacitor | $2-5 | AIS-140 mandates battery backup for power disconnect scenarios |
| **Battery Charger** | TP4056 or BQ24075 | MCP73831 | $0.50-1 | Manages battery charging from vehicle power |
| **Power Disconnect Detection** | Voltage comparator circuit | ADC on MCU | $0.50 | AIS-140: Must detect and report power disconnection |

#### Emergency Button

| Component | Details | Est. Cost | Reasoning |
|-----------|---------|-----------|-----------|
| **SOS/Panic Button** | Momentary push button, wired to GPIO | $1-3 | AIS-140 mandatory requirement |
| **Button Housing** | Dedicated enclosure with cable | $2-5 | Must be accessible to passengers |

#### Additional Interfaces

| Component | Likely Option | Est. Cost | Reasoning |
|-----------|--------------|-----------|-----------|
| **CAN Bus Interface** | MCP2515 + TJA1050 | $2-3 | Optional: Vehicle OBD data for fuel, engine status |
| **RS232/RS485** | MAX232 / MAX485 | $1-2 | Communication with RFID reader, MDVR |
| **Digital I/O** | GPIO expansion or direct MCU | $0 | Door sensor, ignition sensor inputs |
| **USB Port** | Micro USB or USB-C | $0.50 | Firmware update, debugging |
| **Status LEDs** | RGB LED or multi-color | $0.50 | GPS fix, cellular connection, power status |

#### Enclosure

| Component | Details | Est. Cost | Reasoning |
|-----------|---------|-----------|-----------|
| **Enclosure** | ABS plastic, IP65 rated, tamper-evident screws | $3-8 | AIS-140: tamper-evident requirement |
| **Mounting** | DIN rail or bracket mount | $1-2 | Under-dash or under-seat installation |
| **Cable Glands** | PG7/PG9 for power, SOS, antenna cables | $1-2 | Weatherproofing |

### 4.2.2 Complete GPS Tracker BOM Summary

| Category | Components | Subtotal |
|----------|-----------|----------|
| MCU / SoC | Microcontroller or cellular SoC module | $3-25 |
| GNSS | Module + Active antenna | $4-11 |
| Cellular | 4G LTE module + Antenna | $9-17 |
| Sensors | Accelerometer/Gyroscope | $1-3 |
| Power | Regulator + Battery + Charger + Protection | $5-13 |
| SOS | Button + Housing | $3-8 |
| Interfaces | CAN, RS232, USB, LEDs | $2-5 |
| PCB | 2/4 layer PCB, ~60x80mm | $2-5 |
| Enclosure | ABS box + mounting hardware | $4-10 |
| Connectors | JST, SMA, SIM holder | $2-4 |
| **TOTAL BOM** | — | **$35-101** |
| **Manufacturing** | Assembly, testing, QC | $5-15 |
| **Total Unit Cost** | — | **$40-116** |
| **INR Equivalent** | — | **₹3,400-9,800** |

> **Business Note:** NeoTrack offers "free GPS hardware" and recovers cost through subscriptions. At ₹800-1,500/vehicle/month subscription, a ₹5,000 hardware cost is recovered in 3-6 months. This is a viable model with 60%+ gross margins after hardware amortization.

---

## 4.3 RFID Reader System — BOM Estimate

### 4.3.1 UHF RFID Reader (Bus-mounted)

`[FACT]` — NeoTrack uses UHF RFID technology (mentioned on solutions page).

`[INFERENCE]` `Confidence: HIGH`:

| Component | Likely Option | Est. Cost | Reasoning |
|-----------|--------------|-----------|-----------|
| **RFID Reader Module** | ThingMagic M6e-Nano or Impinj R2000 chipset | $30-80 | UHF readers with 1-3m range for passive card detection |
| **UHF Antenna** | Circular polarized, 6-9 dBi | $10-25 | Mounted near bus entry door |
| **MCU** | ESP32 or STM32 | $2-5 | Processes tag reads, communicates with GPS tracker |
| **Interface** | RS232/RS485/USB to GPS tracker | $1-2 | Data link to main tracker unit |
| **Power** | 5V from vehicle or GPS tracker | $2-3 | Shared power supply |
| **Enclosure** | Compact ABS housing | $3-5 | Mounted near bus ceiling at entry |
| **TOTAL** | — | **₹5,000-12,000** | Per bus reader unit |

### 4.3.2 UHF RFID Cards/Tags (Student-issued)

| Component | Details | Est. Cost | Reasoning |
|-----------|---------|-----------|-----------|
| **RFID Card** | UHF 860-960MHz, EPC Gen 2 | ₹20-50 each | Passive cards, printed with student details |
| **Alternative: Wristband** | Silicone UHF wristband | ₹30-80 each | For younger students who may lose cards |

### 4.3.3 Alternative: Caretaker Terminal

`[FACT]` — NeoTrack mentions "Caretaker terminal based attendance & authorization":

`[INFERENCE]` `Confidence: MEDIUM` — This is likely a rugged Android tablet or custom terminal device used by the bus attendant:

| Component | Details | Est. Cost |
|-----------|---------|-----------|
| **Device** | 7-8" rugged Android tablet | ₹8,000-15,000 |
| **Features** | Touchscreen, built-in NFC/RFID, 4G, GPS, Camera | — |
| **Software** | NeoTrack attendant app | Included |
| **Mounting** | Vehicle mount bracket | ₹500-1,000 |

---

## 4.4 CCTV / MDVR System — BOM Estimate

### 4.4.1 Mobile Digital Video Recorder (MDVR)

`[FACT]` — NeoTrack offers "MDVR with 4G – video, audio recording & playback, cloud storage"

`[INFERENCE]` `Confidence: HIGH`:

| Component | Likely Option | Est. Cost (INR) | Reasoning |
|-----------|--------------|-----------------|-----------|
| **MDVR Unit** | 4-channel MDVR (Hikvision DS-M5504HM/GW or equivalent) | ₹15,000-30,000 | 4G, H.265 encoding, GPS, HDD/SD storage |
| **Interior Camera** | Dome camera, 1080p, IR night vision, wide-angle | ₹2,000-5,000 | Student monitoring |
| **Front Camera** | Bullet/dome, 1080p, 120° FOV | ₹2,000-5,000 | Road view |
| **Rear Camera** | Waterproof bullet, 720p | ₹1,500-3,000 | Reverse monitoring |
| **Audio Mic** | Omnidirectional mic | ₹200-500 | In-bus audio recording |
| **Storage** | 256GB-1TB SD card or SSD | ₹3,000-8,000 | Local recording (1 week - 2 months) |
| **SIM Card** | 4G data SIM (monthly recurring) | ₹200-500/month | Cloud upload connectivity |
| **Cabling** | Power + video cables, connectors | ₹1,000-2,000 | 4-camera wiring |
| **Security Enclosure** | Locked box for MDVR + storage | ₹1,000-3,000 | `[FACT]` — Anti-tamper requirement |
| **Power Supply** | 12V vehicle power adapter | ₹500-1,000 | With filtering for clean power |
| **TOTAL per Bus** | — | **₹25,000-55,000** | Full 4-camera MDVR setup |

### 4.4.2 Alternative: IP Camera System

| Component | Details | Est. Cost (INR) |
|-----------|---------|-----------------|
| **IP Camera** | 1080p with built-in 4G modem | ₹8,000-15,000 each |
| **Count** | 1-2 cameras per bus (interior + front) | x2 = ₹16,000-30,000 |
| **Advantage** | Live streaming (vs. MDVR's record-only) | — |
| **Disadvantage** | Higher data cost per camera | — |

---

## 4.5 AI Dashcam Module (Optional Add-on)

`[FACT]` — Employee transport page mentions "AI Dashcam (Optional Add-on)" with ADAS and DMS.

### 4.5.1 Advanced Driver Assistance System (ADAS) + Driver Monitoring System (DMS)

`[INFERENCE]` `Confidence: HIGH`:

| Component | Details | Est. Cost (INR) |
|-----------|---------|-----------------|
| **AI Dashcam** | Dual-lens (road + driver facing), edge AI processor | ₹15,000-30,000 |
| **ADAS Features** | Forward collision warning, lane departure, tailgating detection | Embedded in camera |
| **DMS Features** | Drowsiness detection, phone use, smoking, distraction | Embedded in camera |
| **Processor** | Ambarella CV25/CV28 or similar edge AI SoC | Included |
| **Connectivity** | 4G LTE for event upload, WiFi for bulk download | Included |
| **Storage** | 128-256GB SD card | ₹2,000-5,000 |

> **Engineering Note:** AI dashcams are a rapidly growing segment. Companies like Howen (China), Cipia, and Lytx dominate. NeoTrack likely sources from Chinese OEMs (Howen, Jimi IoT, or similar) and integrates the event data with their platform. The real value is in the integration and alerting, not the hardware.

---

## 4.6 Complete Per-Vehicle Hardware Cost Summary

### 4.6.1 Tier 1: Basic Tracking

| Component | Cost (INR) |
|-----------|-----------|
| GPS Tracker (AIS-140) | ₹4,000-8,000 |
| SOS Button | ₹200-500 |
| Installation | ₹500-1,000 |
| **Total** | **₹4,700-9,500** |

### 4.6.2 Tier 2: Tracking + RFID Attendance

| Component | Cost (INR) |
|-----------|-----------|
| GPS Tracker (AIS-140) | ₹4,000-8,000 |
| UHF RFID Reader | ₹5,000-12,000 |
| RFID Cards (50 per bus) | ₹1,000-2,500 |
| SOS Button | ₹200-500 |
| Installation | ₹1,000-2,000 |
| **Total** | **₹11,200-25,000** |

### 4.6.3 Tier 3: Tracking + RFID + CCTV

| Component | Cost (INR) |
|-----------|-----------|
| GPS Tracker (AIS-140) | ₹4,000-8,000 |
| UHF RFID Reader | ₹5,000-12,000 |
| RFID Cards (50 per bus) | ₹1,000-2,500 |
| 4-Ch MDVR + 4 Cameras | ₹25,000-55,000 |
| SOS Button | ₹200-500 |
| Installation | ₹2,000-5,000 |
| **Total** | **₹37,200-83,000** |

### 4.6.4 Tier 4: Premium (+ AI Dashcam)

| Component | Cost (INR) |
|-----------|-----------|
| All Tier 3 | ₹37,200-83,000 |
| AI Dashcam (ADAS + DMS) | ₹15,000-30,000 |
| **Total** | **₹52,200-113,000** |

---

## 4.7 Manufacturing & Supply Chain Analysis

### 4.7.1 PCB Design Estimation

`[INFERENCE]` `Confidence: MEDIUM`:

| Aspect | Estimate |
|--------|----------|
| **PCB Layers** | 2-4 layers |
| **PCB Size** | ~60mm x 80mm |
| **PCB Material** | FR-4, 1.6mm thickness |
| **Surface Finish** | HASL or ENIG |
| **Component Count** | 80-150 SMD components |
| **Assembly** | Outsourced to PCB assembly house in Shenzhen or local (Coimbatore/Bangalore) |
| **MOQ** | 500-1000 units per batch |
| **PCB Cost** | ₹50-150 per board (at scale) |
| **Assembly Cost** | ₹100-300 per board |

### 4.7.2 Supply Chain

`[INFERENCE]` `Confidence: HIGH`:

```
┌──────────────────────────────────────────────────┐
│              SUPPLY CHAIN FLOW                    │
├──────────────────────────────────────────────────┤
│                                                   │
│  Component Sourcing                               │
│  ├── Quectel/SIMCom modules → Shenzhen, China    │
│  ├── u-blox GNSS modules → Distributor (India)   │
│  ├── PCB fabrication → Shenzhen or local          │
│  ├── RFID readers → China OEMs                    │
│  ├── MDVR systems → Hikvision/Dahua OEM           │
│  ├── Enclosures → Local injection molding         │
│  └── Passive components → Distributor (India)     │
│                                                   │
│  Assembly                                         │
│  ├── GPS Trackers → In-house or local EMS         │
│  ├── RFID integration → In-house                  │
│  └── MDVR → Pre-assembled from OEM                │
│                                                   │
│  Quality Control                                  │
│  ├── GPS fix testing                              │
│  ├── Cellular connectivity testing                │
│  ├── RFID range testing                           │
│  ├── Power consumption testing                    │
│  └── Environmental testing (temperature)          │
│                                                   │
│  Deployment                                       │
│  ├── Inventory at Coimbatore HQ                   │
│  ├── Shipped to regional installers               │
│  └── Field installation by trained technicians    │
└──────────────────────────────────────────────────┘
```

### 4.7.3 Installation Process

`[INFERENCE]` `Confidence: HIGH`:

| Step | Duration | Details |
|------|----------|---------|
| 1. Vehicle Survey | 15 min | Check power source, mounting locations, cable routing |
| 2. GPS Tracker Install | 30 min | Mount under dashboard, connect to vehicle power, route SOS button cable |
| 3. GPS Antenna Mount | 10 min | Magnetic mount on roof or internal placement |
| 4. 4G Antenna | 10 min | External mount or internal (signal check) |
| 5. RFID Reader Install | 20 min | Ceiling mount near door, connect to tracker |
| 6. RFID Antenna Positioning | 15 min | Adjust for optimal read range at entry/exit |
| 7. CCTV Install (if applicable) | 60-90 min | Mount cameras, route cables, install MDVR, security enclosure |
| 8. Power Wiring | 20 min | Connect to vehicle battery with inline fuse |
| 9. SIM Activation | 10 min | Insert SIM, verify connectivity |
| 10. Testing | 30 min | GPS fix, RFID read test, cellular connectivity, SOS test |
| 11. Platform Registration | 15 min | Register device on NeoTrack platform, assign to vehicle |
| **Total per vehicle** | **2.5-4 hours** | Varies with CCTV inclusion |

---

## 4.8 Hardware Improvement Recommendations

### For a Competing Product

| # | Improvement | Reasoning | Priority |
|---|------------|-----------|----------|
| 1 | **Use eSIM instead of physical SIM** | Eliminates SIM management, enables OTA carrier switching, reduces hardware failure point | HIGH |
| 2 | **Edge computing on tracker** | Process basic alerts (speed, geofence) on device, reducing server load and latency | HIGH |
| 3 | **BLE beacon alternative to RFID** | Smartphones can act as BLE beacons, eliminating the need for RFID cards entirely | MEDIUM |
| 4 | **Solar-powered portable tracker** | For vehicles without permanent installation (rental buses, temporary routes) | MEDIUM |
| 5 | **Integrated GPS+RFID+4G in one device** | Single device reduces installation time, cost, and failure points | HIGH |
| 6 | **OBD-II plug-in tracker** | For quick deployment without wiring — plug into OBD port, done | MEDIUM |
| 7 | **Driver authentication via NFC phone tap** | Replace physical driver authentication cards with smartphone NFC | HIGH |
| 8 | **Environmental sensors** | Temperature, humidity, CO2 monitoring inside bus — premium safety feature | LOW |
| 9 | **Child-left-behind detection** | Pressure sensors or IR sensors to detect child left in parked bus — life-saving feature | HIGH |
| 10 | **Fuel level sensor integration** | Direct fuel tank sensor for accurate consumption tracking, pilferage detection | MEDIUM |

---

> **CTO Note:** The hardware is the commodity part of this business. The real defensibility is in the software platform, the data network effects, and the customer relationships. When building a competing product, use off-the-shelf AIS-140 trackers from established OEMs (Quectel, Teltonika, CalAmp) rather than designing custom hardware from scratch. Custom hardware should only be pursued once you have 5,000+ deployments and need cost optimization at scale.

> **Startup Note:** NeoTrack's "free hardware" model requires ₹5K-25K upfront hardware investment per vehicle that is recovered over 6-18 months of subscription. This means NeoTrack must finance hardware inventory — a working capital constraint for a bootstrapped company. A competitor with funding can offer more generous hardware terms or even fully subsidize premium hardware (RFID + CCTV) to win deals from NeoTrack's existing customers.
