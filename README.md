# Trackora — QR-Code MVP Pipeline

Real-time bus boarding and emergency panic SOS system using dynamic TOTP-based QR codes, USB camera scanning, local SQLite whitelisting, MQTT event streaming, and FastAPI backend with police station geo-dispatch.

## Quick Start

```bash
git clone <repo-url>
cd rfsecurityproject
```

### One-Command Setup

```bash
chmod +x setup.sh && ./setup.sh
```

This will:
- Install Python dependencies
- Initialize the database
- Start Mosquitto MQTT broker (via Docker)
- Launch the backend on port 8000
- Launch the camera scanner (if camera detected)
- Print the URL to open on your phone

### Manual Setup

```bash
cd Trackora-QR-MVP
cp env.example .env
pip install -r requirements.txt
python init_db.py

# Start MQTT broker
docker run -d --name mosquitto -p 1883:1883 eclipse-mosquitto:2

# Terminal 1 — Backend
uvicorn main:app --host 0.0.0.0 --port 8000 --reload

# Terminal 2 — Scanner (requires USB camera)
python scanner.py
```

Open **http://<your-ip>:8000/** on your phone to access the QR test page.

## Project Structure

| Directory | Contents |
|-----------|----------|
| `Trackora-QR-MVP/` | Core application (backend, scanner, web UI) |
| `Trackora-Business-Plan/` | BRD, PRD, financial models |
| `NeoTrack-Reverse-Engineering/` | Competitive analysis |

## SMS Alerts

Set `FAST2SMS_API_KEY` and `SMS_TO` in `.env` to enable SMS notifications on boarding.

Test SMS: `python Trackora-QR-MVP/test_sms.py`

## Headless Test (No Camera)

```bash
cd Trackora-QR-MVP
python test_pipeline.py
```

## License

Proprietary — Trackora Security Systems
