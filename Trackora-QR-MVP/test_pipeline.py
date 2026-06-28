#!/usr/bin/env python3
"""Test the Trackora QR-MVP pipeline via MQTT."""
import json
import time
import sqlite3
import os
import paho.mqtt.client as mqtt
from pyotp import TOTP
from dotenv import load_dotenv

load_dotenv()

UNKNOWN_ID = "00000000-0000-0000-0000-000000000099"
MQTT_BROKER = os.getenv("MQTT_BROKER", "localhost")
MQTT_PORT = int(os.getenv("MQTT_PORT", "1883"))
TOPIC = os.getenv("MQTT_TOPIC", "trackora/bus/BUS_DEV_001/events")
ROUTE_ID = os.getenv("ROUTE_ID", "ROUTE_10")
DB_PATH = os.getenv("DB_PATH", "trackora_local.db")
MOCK_LAT = float(os.getenv("MOCK_LATITUDE", "20.296059"))
MOCK_LON = float(os.getenv("MOCK_LONGITUDE", "85.824539"))

conn = sqlite3.connect(DB_PATH)
row = conn.execute("SELECT student_id, shared_secret FROM student_whitelist LIMIT 1").fetchone()
conn.close()

if not row:
    print("[ERROR] No students in DB. Run: python init_db.py")
    exit(1)

STUDENT_ID, SHARED_SECRET = row
print(f"[TEST] Using student: {STUDENT_ID[:8]}...")


def make_payload(student_id, event_code, use_valid_totp=True):
    ts = int(time.time())
    if use_valid_totp and student_id == STUDENT_ID:
        TOTP_INTERVAL = int(os.getenv("TOTP_INTERVAL", "10"))
        totp_code = TOTP(SHARED_SECRET, interval=TOTP_INTERVAL).now()
    else:
        totp_code = "000000"

    qr = json.dumps({"student_id": student_id, "timestamp": ts, "totp": totp_code})
    return json.dumps({
        "device_id": "BUS_DEV_001",
        "route_id": ROUTE_ID,
        "timestamp": ts,
        "latitude": MOCK_LAT,
        "longitude": MOCK_LON,
        "event_code": event_code,
        "student_id": student_id,
        "qr_payload": qr,
    })


client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect(MQTT_BROKER, MQTT_PORT, 60)

print("=" * 60)
print("TEST 1: Normal Boarding (event_code=0)")
print("=" * 60)
client.publish(TOPIC, make_payload(STUDENT_ID, 0))
time.sleep(1)

print("\n" + "=" * 60)
print("TEST 2: Unauthorized Attempt (event_code=4)")
print("=" * 60)
client.publish(TOPIC, make_payload(UNKNOWN_ID, 4, use_valid_totp=False))
time.sleep(1)

print("\n" + "=" * 60)
print("TEST 3: Emergency SOS - 5 rapid scans (event_code=3)")
print("=" * 60)
for i in range(5):
    client.publish(TOPIC, make_payload(STUDENT_ID, 3))
    time.sleep(0.3)

time.sleep(3)
client.disconnect()
print("\n[DONE] All tests published.")
