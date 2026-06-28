# Trackora QR-Code MVP Pipeline

Real-time bus boarding and emergency panic SOS system using dynamic TOTP-based QR codes,
USB camera scanning, local SQLite whitelisting, MQTT event streaming, and a FastAPI backend
with police station geo-dispatch.

## Architecture

```
[Mobile/Display]    [Local Bus Scanner]          [Backend Ingestion]
      |                     |                            |
      |-- QR (TOTP) ----->|-- USB camera decode       |-- Validate TOTP
      |                    |-- SQLite whitelist check  |-- Nearest police station
      |                    |-- Rapid-scan SOS detect   |-- Alert dispatch
      |                    |-- MQTT publish (0/3/4)    |
```

## Quick Start

```bash
cd Trackora-QR-MVP

# Python virtual env
python3 -m venv venv
source venv/bin/activate

# Install deps
pip install -r requirements.txt

# Init database
python init_db.py

# Start Mosquitto MQTT broker (pick ONE):
docker run -d --name mosquitto -p 1883:1883 eclipse-mosquitto:2
# OR: sudo systemctl start mosquitto (if installed natively)
```

## Full Experience (USB Camera)

You need a USB camera detected at `/dev/video0`. Run three terminals:

### Terminal 1 — Backend
```bash
source venv/bin/activate
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### Terminal 2 — QR Display (shows QR on your monitor)
Open a QR source on your **phone** or use the display tool:

```bash
source venv/bin/activate
python qr_display.py
```

A window opens showing a rotating TOTP QR code (valid student). Point your USB camera at it.

| Key | Action |
|-----|--------|
| `v` | Toggle valid / invalid student |
| `Space` | Hide QR (hold/release for SOS flash test) |
| `q` / `ESC` | Quit |

Alternatively, serve the QR page for your phone:
```bash
python -m http.server 8080
# Open http://YOUR_IP:8080/qr_test_page.html on your phone
```

### Terminal 3 — Scanner
```bash
source venv/bin/activate
python scanner.py
```

You'll see the camera feed with detected QR data printed to terminal.

## Test Cases

### Test 1: Normal Boarding
1. Show the **valid** student QR to the camera once.
2. Scanner prints:
   ```
   [ACCESS] Authorized student: 550e8400-...
   [BUZZER] *Beep* (Green LED ON) - Boarded Successfully
   ```
3. Backend prints:
   ```
   [INFO] Student 550e8400... boarded ROUTE_10 @ (20.296059, 85.824539)
   ```

### Test 2: Unauthorized Attempt
1. Press `v` in qr_display.py (or tap "Switch to Invalid" on phone) to show an unknown student's QR.
2. Scanner prints:
   ```
   [WARN] Access Denied / Wrong route for student ID: 00000000-...
   [BUZZER] *Beep Beep Beep* (Red LED FLASHING)
   ```
3. Backend rejects with invalid TOTP.

### Test 3: Emergency SOS (5 Rapid Scans)
1. Switch back to **valid** student (`v` key).
2. Press and hold `Space` to hide QR, release to show again — do this 5 times within 5 seconds.
   (On phone: hold and release the **HOLD TO FLASH** button.)
3. Scanner prints:
   ```
   [EMERGENCY] 5 scans detected in X.XXs for ID: 550e8400-...
   [BUZZER] *Silent Alert* (Status LED pulsing Red) - Panic SOS Active!
   ```
4. Backend fires emergency dispatch:
   ```
   [🚨 EMERGENCY PANIC SOS BROADCAST 🚨]
   Closest unit: InfoCity Police Station (782m)
   Dispatch:     +91 674 2300001
   Parents:      Notified (mock)
   ```

## Headless Test (No Camera)

Run all 3 test cases via direct MQTT publish:

```bash
source venv/bin/activate
python test_pipeline.py
```

## Files

| File | Purpose |
|------|---------|
| `init_db.py` | Creates SQLite DB with student whitelist + scan logs |
| `scanner.py` | USB camera QR scanner with whitelist + SOS detection |
| `main.py` | FastAPI backend — MQTT consumer, TOTP verify, police dispatch |
| `qr_display.py` | On-screen rotating QR code for camera testing |
| `qr_test_page.html` | Phone-ready QR page (serve via HTTP) |
| `test_pipeline.py` | Headless E2E test via MQTT |
| `student_qr_page.dart` | Flutter widget for real mobile app |
| `start_backend.sh` | nohup backend launcher |

## MQTT Protocol

| Topic | Direction | Event Codes |
|-------|-----------|-------------|
| `trackora/bus/{device_id}/events` | Scanner → Backend | `0`: Normal, `3`: SOS, `4`: Unauthorized |

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | `{"status": "running"}` |
| `/stations` | GET | List registered police stations |
