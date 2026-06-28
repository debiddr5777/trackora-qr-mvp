#!/usr/bin/env python3
"""
Module C: Trackora Backend Ingestion & SOS Dispatcher
======================================================
FastAPI service that subscribes to MQTT events from bus scanners,
validates TOTP signatures, and dispatches emergency alerts with
nearest police station geo-location.

MQTT Event Handling:
  - event_code=0: Log normal boarding
  - event_code=3: Validate TOTP -> Haversine nearest police station -> dispatch
  - event_code=4: Log unauthorized attempt
"""
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, FileResponse
import paho.mqtt.client as mqtt
import json
import math
import logging
import os
import sqlite3
from pyotp import TOTP
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger("trackora")

app = FastAPI(title="Trackora Backend Ingestion & SOS Dispatcher")

MQTT_BROKER = os.getenv("MQTT_BROKER", "localhost")
MQTT_PORT = int(os.getenv("MQTT_PORT", "1883"))
DB_PATH = os.getenv("DB_PATH", "trackora_local.db")
FAST2SMS_API_KEY = os.getenv("FAST2SMS_API_KEY", "")
SMS_TO = os.getenv("SMS_TO", "")

POLICE_STATIONS = [
    {"name": "InfoCity Police Station", "lat": 20.301548, "lon": 85.819854, "phone": "+91 674 2300001"},
    {"name": "Chandrasekharpur Police Station", "lat": 20.323543, "lon": 85.823654, "phone": "+91 674 2300002"},
    {"name": "Patia Beat House", "lat": 20.317584, "lon": 85.811548, "phone": "+91 674 2300003"},
]

STUDENT_SECRETS = {}
STUDENT_NAMES = {}
try:
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute("SELECT student_id, shared_secret, student_name FROM student_whitelist").fetchall()
    for sid, secret, name in rows:
        STUDENT_SECRETS[sid] = secret
        STUDENT_NAMES[sid] = name
    conn.close()
    log.info(f"Loaded {len(STUDENT_SECRETS)} students from DB")
except Exception as e:
    log.warning(f"Could not load DB (run init_db.py): {e}")


def calculate_haversine(lat1, lon1, lat2, lon2):
    R = 6371000
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)
    a = math.sin(delta_phi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c


def find_nearest_police_station(lat, lon):
    closest = None
    min_dist = float("inf")
    for station in POLICE_STATIONS:
        dist = calculate_haversine(lat, lon, station["lat"], station["lon"])
        if dist < min_dist:
            min_dist = dist
            closest = station
    return closest, min_dist


def send_sms(to, message):
    if FAST2SMS_API_KEY:
        try:
            import requests
            params = {
                "authorization": FAST2SMS_API_KEY,
                "route": "q",
                "message": message,
                "numbers": to.replace("+", "").replace(" ", ""),
            }
            resp = requests.get(
                "https://www.fast2sms.com/dev/bulkV2",
                params=params,
                timeout=10,
            )
            if resp.status_code == 200:
                data = resp.json()
                if data.get("return"):
                    log.info(f"[SMS] Sent to {to} via Fast2SMS")
                else:
                    log.warning(f"[SMS] Fast2SMS error: {data}")
            else:
                log.warning(f"[SMS] Fast2SMS HTTP {resp.status_code}: {resp.text}")
        except ImportError:
            log.warning("[SMS] requests not installed. Run: pip install requests")
        except Exception as e:
            log.warning(f"[SMS] Failed to send: {e}")
    else:
        log.info(f"[SMS] MOCK -> To: {to} | {message[:80]}")
        log.info("[SMS] Set FAST2SMS_API_KEY in .env for real SMS (free: fast2sms.com)")


TOTP_INTERVAL = int(os.getenv("TOTP_INTERVAL", "10"))

def verify_totp(student_id, totp_code):
    secret = STUDENT_SECRETS.get(student_id)
    if not secret:
        return False
    try:
        return TOTP(secret, interval=TOTP_INTERVAL).verify(totp_code)
    except Exception as e:
        log.warning(f"TOTP verify error for {student_id}: {e}")
        return False


def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        log.info("MQTT broker connected successfully")
        client.subscribe("trackora/bus/+/events")
        log.info("Subscribed to trackora/bus/+/events")
    else:
        log.error(f"MQTT connection failed with code {reason_code}")


def on_disconnect(client, userdata, flags, reason_code, properties):
    log.warning(f"MQTT disconnected (code {reason_code})")


def on_message(client, userdata, message):
    try:
        raw = message.payload.decode("utf-8")
        payload = json.loads(raw)
        qr_meta = json.loads(payload["qr_payload"])
        student_id = payload["student_id"]
        totp_code = qr_meta["totp"]
        lat = payload["latitude"]
        lon = payload["longitude"]
    except Exception as e:
        log.error(f"Parse error: {e}")
        return

    event_code = payload["event_code"]
    name = STUDENT_NAMES.get(student_id, student_id[:8])
    ts = payload.get("timestamp", 0)
    time_str = __import__("datetime").datetime.fromtimestamp(ts).strftime("%d-%b %I:%M%p") if ts else "N/A"
    maps_url = f"https://maps.google.com/?q={lat},{lon}"

    log.info(f"[MQTT] event={event_code} student={name} totp={totp_code[:4]}...")

    if event_code == 4:
        pass
    elif not verify_totp(student_id, totp_code):
        log.warning(f"Invalid TOTP for {name} ({student_id[:8]}) — code {totp_code}")
        return

    if event_code == 0:
        log.info(f"{name} boarded {payload['route_id']} @ ({lat}, {lon})")
        if SMS_TO:
            msg = (
                f"Trackora Alert — {name} has boarded the bus "
                f"{payload['device_id']} on route {payload['route_id']} "
                f"at {time_str}. Track live location: {maps_url}"
            )
            log.info(f"[SMS] Sending to {SMS_TO}")
            send_sms(SMS_TO, msg)

    elif event_code == 3:
        station, distance = find_nearest_police_station(lat, lon)
        log.info(
            "\n" + "=" * 60 + "\n"
            "[🚨 EMERGENCY PANIC SOS BROADCAST 🚨]\n"
            f"  Vehicle:      {payload['device_id']}\n"
            f"  Location:     {lat}, {lon}\n"
            f"  Student:      {name} ({student_id[:8]})\n"
            f"  Closest unit: {station['name']} ({distance:.0f}m)\n"
            f"  Dispatch:     {station['phone']}\n"
            f"  Parents:      Notified (mock)\n"
            + "=" * 60
        )
        if SMS_TO:
            msg = (
                f"🚨 Trackora — SOS EMERGENCY\n"
                f"Student: {name}\n"
                f"Bus: {payload['device_id']} | Route: {payload['route_id']}\n"
                f"Time: {time_str}\n"
                f"Location: {maps_url}\n"
                f"Nearest Police: {station['name']} ({distance:.0f}m)\n"
                f"Dispatch: {station['phone']}"
            )
            send_sms(SMS_TO, msg)

    elif event_code == 4:
        log.warning(f"Unauthorized scan attempt: {name} ({student_id[:8]}) on {payload['route_id']}")

    else:
        log.warning(f"Unknown event_code {event_code} from {student_id}")


mqtt_client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
mqtt_client.on_connect = on_connect
mqtt_client.on_disconnect = on_disconnect
mqtt_client.on_message = on_message

try:
    mqtt_client.connect(MQTT_BROKER, MQTT_PORT, 60)
    mqtt_client.loop_start()
    log.info("MQTT client started")
except Exception as e:
    log.error(f"Failed to connect MQTT: {e}")


@app.get("/", response_class=HTMLResponse)
def index():
    return FileResponse("qr_test_page.html")


@app.get("/qr-test", response_class=HTMLResponse)
def qr_test():
    return FileResponse("qr_test_page.html")


@app.get("/health")
def health():
    return {"status": "running", "service": "Trackora Ingestion v1.0"}


@app.get("/students")
def list_students():
    students = [{"id": sid, "name": STUDENT_NAMES.get(sid, "Unknown"), "secret": STUDENT_SECRETS.get(sid, "")} for sid in STUDENT_SECRETS]
    return {"students": students}


@app.get("/stations")
def list_stations():
    return {"stations": POLICE_STATIONS}


@app.get("/sms-config")
def sms_config():
    return {
        "sms_to": SMS_TO or "(not set)",
        "fast2sms_api_key_set": bool(FAST2SMS_API_KEY),
        "mode": "real" if FAST2SMS_API_KEY else "mock",
    }


@app.post("/sms-to")
def set_sms_to(number: str):
    global SMS_TO
    SMS_TO = number
    log.info(f"[SMS] Target number set to {SMS_TO}")
    return {"sms_to": SMS_TO}


@app.get("/send-test-sms")
def send_test_sms():
    """Direct SMS test — no MQTT, no scanner needed."""
    now = __import__("datetime").datetime.now()
    time_str = now.strftime("%d-%b %I:%M%p")
    name = "Anita Das"
    msg = (
        f"Trackora Alert — {name} has boarded the bus BUS_DEV_001 "
        f"on route ROUTE_10 at {time_str}. "
        f"Track live location: https://maps.google.com/?q=20.296059,85.824539"
    )
    if SMS_TO:
        send_sms(SMS_TO, msg)
        return {"status": "sent", "to": SMS_TO, "message": msg}
    return {"status": "error", "message": "SMS_TO not set"}


@app.on_event("shutdown")
def shutdown():
    log.info("Shutting down MQTT client...")
    mqtt_client.loop_stop()
    mqtt_client.disconnect()
