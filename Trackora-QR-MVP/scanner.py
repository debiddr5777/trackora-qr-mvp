#!/usr/bin/env python3
"""
Module A: Trackora Local Bus Scanner
=====================================
Runs on a bus device (Raspberry Pi / tablet) with a USB camera.
Decodes dynamic TOTP QR codes, checks a local SQLite whitelist,
detects rapid-scan SOS emergencies, and publishes MQTT events.

Features:
  - Auto-reconnects on camera disconnect (loose cable friendly)
  - Live video feed with status overlay
  - QR decode + whitelist verification
  - Rapid-scan SOS detection (5 scans in 5s)
  - MQTT publish (event_code 0/3/4)

MQTT Events:
  event_code=0: Normal valid boarding
  event_code=3: Panic SOS (5 rapid scans within 5s)
  event_code=4: Unauthorized / wrong-route attempt
"""
import os
os.environ["OPENCV_LOG_LEVEL"] = "ERROR"

import sys
import time
import json
import sqlite3
import subprocess
import datetime
import cv2
import numpy as np
from pyzbar import pyzbar
import paho.mqtt.client as mqtt
from dotenv import load_dotenv

load_dotenv()

# Suppress OpenCV backend probing spam during camera open
def _suppress_stderr():
    null = os.open(os.devnull, os.O_WRONLY)
    old = os.dup(2)
    os.dup2(null, 2)
    os.close(null)
    return old

def _restore_stderr(old):
    os.dup2(old, 2)
    os.close(old)

MQTT_BROKER = os.getenv("MQTT_BROKER", "localhost")
MQTT_PORT = int(os.getenv("MQTT_PORT", "1883"))
MQTT_TOPIC = os.getenv("MQTT_TOPIC", "trackora/bus/BUS_DEV_001/events")
ROUTE_ID = os.getenv("ROUTE_ID", "ROUTE_10")
DEVICE_ID = os.getenv("DEVICE_ID", "BUS_DEV_001")
DB_PATH = os.getenv("DB_PATH", "trackora_local.db")
CAMERA_INDEX = int(os.getenv("CAMERA_INDEX", "0"))
W = int(os.getenv("CAMERA_WIDTH", "720"))
H = int(os.getenv("CAMERA_HEIGHT", "720"))
scan_cooldown = float(os.getenv("SCAN_COOLDOWN", "3.0"))
sos_window = float(os.getenv("SOS_WINDOW", "5.0"))
sos_threshold = int(os.getenv("SOS_THRESHOLD", "5"))
FRAME_DEDUP_MS = int(os.getenv("FRAME_DEDUP_MS", "800"))
MOCK_LAT = float(os.getenv("MOCK_LATITUDE", "20.296059"))
MOCK_LON = float(os.getenv("MOCK_LONGITUDE", "85.824539"))

last_scan_time = {}
sos_scan_counter = {}
last_payload_hash = {}
last_event_text = ""
last_event_color = (200, 200, 200)
last_event_time = 0
camera_connected = False
total_scans = 0
valid_count = 0
invalid_count = 0
sos_count = 0
last_sms_time = {}

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect(MQTT_BROKER, MQTT_PORT, 60)
client.loop_start()


def verify_whitelist(student_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT route_id, student_name FROM student_whitelist WHERE student_id = ?",
        (student_id,),
    )
    row = cursor.fetchone()
    conn.close()
    if row and row[0] == ROUTE_ID:
        return True, row[1]
    return False, None


def log_scan_locally(student_id, status, event_type, lat, lon):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO scan_logs (student_id, status, event_type, latitude, longitude) VALUES (?, ?, ?, ?, ?)",
        (student_id, status, event_type, lat, lon),
    )
    conn.commit()
    conn.close()


def update_student_boarding(student_id, bus_id):
    conn = sqlite3.connect(DB_PATH)
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    conn.execute(
        "UPDATE student_whitelist SET last_boarding = ?, last_bus_id = ? WHERE student_id = ?",
        (now, bus_id, student_id),
    )
    conn.commit()
    conn.close()


def get_student_phone(student_id):
    conn = sqlite3.connect(DB_PATH)
    row = conn.execute("SELECT parent_phone FROM student_whitelist WHERE student_id = ?", (student_id,)).fetchone()
    conn.close()
    return row[0] if row and row[0] else os.getenv("SMS_TO", "")


def send_sms_alert(student_id, name, bus_id, route_id, ts, lat, lon):
    global last_sms_time
    now = time.time()
    prev = last_sms_time.get(student_id, 0)
    if now - prev < 30:
        return
    last_sms_time[student_id] = now
    phone = get_student_phone(student_id)
    if not phone:
        print(f"[SMS] No phone for {name}, skipping")
        return
    script = os.path.join(os.path.dirname(__file__), "send_sms_alert.py")
    try:
        out = subprocess.run(
            [sys.executable, script, name, bus_id, route_id, ts, phone, str(lat), str(lon)],
            capture_output=True, text=True, timeout=25,
        )
        out_data = json.loads(out.stdout.strip())
        sms_status = out_data.get("status", "unknown")
        sms_msgid = out_data.get("messageId", "")
        sms_delivery = out_data.get("delivery", "")
        now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        conn = sqlite3.connect(DB_PATH)
        conn.execute(
            "UPDATE student_whitelist SET last_sms_status = ?, last_sms_msgid = ?, last_sms_time = ? WHERE student_id = ?",
            (f"{sms_status}|delivered:{sms_delivery}", sms_msgid, now_str, student_id),
        )
        conn.commit()
        conn.close()
        print(f"[SMS] {sms_status} msgid={sms_msgid} delivery={sms_delivery}")
    except Exception as e:
        print(f"[SMS] error: {e}")


def set_status(text, color=(255, 255, 255)):
    global last_event_text, last_event_color, last_event_time
    last_event_text = text
    last_event_color = color
    last_event_time = time.time()
    print(text)


def draw_overlay(frame, status_text, status_color):
    cv2.rectangle(frame, (0, 0), (W, 60), (0, 0, 0), -1)
    cv2.rectangle(frame, (0, 0), (W, 60), (100, 100, 100), 1)

    if camera_connected:
        cv2.circle(frame, (20, 30), 8, (0, 220, 0), -1)
        cv2.putText(frame, "CAM", (35, 36), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 220, 0), 1)
    else:
        cv2.circle(frame, (20, 30), 8, (0, 0, 220), -1)
        cv2.putText(frame, "NO CAM", (35, 36), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 220), 1)

    cv2.putText(frame, f"OK:{valid_count}", (120, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (100, 220, 100), 1)
    cv2.putText(frame, f"BAD:{invalid_count}", (175, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (100, 100, 220), 1)
    cv2.putText(frame, f"SOS:{sos_count}", (230, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (100, 100, 220), 1)
    cv2.putText(frame, f"TOTAL:{total_scans}", (120, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (180, 180, 180), 1)
    cv2.putText(frame, f"Route: {ROUTE_ID}", (W - 140, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (180, 180, 180), 1)

    elapsed = time.time() - last_event_time
    if elapsed < 3.0:
        overlay_y = H - 50
        cv2.rectangle(frame, (0, overlay_y), (W, H), (0, 0, 0), -1)
        cv2.putText(frame, status_text, (15, overlay_y + 32), cv2.FONT_HERSHEY_SIMPLEX, 0.65, status_color, 2)

    cv2.putText(frame, "q to quit", (W - 100, H - 12), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (80, 80, 80), 1)
    return frame


def process_decoded_qr(payload_str):
    global last_scan_time, sos_scan_counter, last_payload_hash, total_scans, valid_count, invalid_count, sos_count
    current_time = time.time()

    try:
        data = json.loads(payload_str)
        student_id = data.get("student_id")
        if not student_id:
            return
    except Exception:
        set_status("[SCANNER] Bad QR payload", (200, 100, 100))
        return

    prev = last_payload_hash.get(student_id)
    if prev and prev[0] == hash(payload_str) and (current_time - prev[1]) * 1000 < FRAME_DEDUP_MS:
        return
    last_payload_hash[student_id] = (hash(payload_str), current_time)

    sos_prev = last_scan_time.get(student_id, 0)
    time_diff = current_time - sos_prev

    if time_diff > sos_window:
        sos_scan_counter[student_id] = 1
    else:
        sos_scan_counter[student_id] += 1

    last_scan_time[student_id] = current_time

    if sos_scan_counter[student_id] >= sos_threshold:
        _, student_name = verify_whitelist(student_id)
        display_name = student_name or student_id[:8]
        lat, lon = MOCK_LAT, MOCK_LON
        set_status(f"[SOS] {display_name} — Panic dispatched!", (0, 0, 220))
        publish_event(3, student_id, payload_str, lat, lon)
        log_scan_locally(student_id, "BOARD_SUCCESS", "PANIC_SOS", lat, lon)
        sos_scan_counter[student_id] = 0
        total_scans += 1
        sos_count += 1
        return

    if time_diff < scan_cooldown:
        return

    is_valid, student_name = verify_whitelist(student_id)
    display_name = student_name or student_id[:8]
    lat, lon = MOCK_LAT, MOCK_LON

    if is_valid:
        set_status(f"[OK] {display_name} boarded", (100, 220, 100))
        publish_event(0, student_id, payload_str, lat, lon)
        log_scan_locally(student_id, "BOARD_SUCCESS", "NORMAL", lat, lon)
        valid_count += 1
        update_student_boarding(student_id, DEVICE_ID)
        ts = time.strftime("%d-%b %I:%M%p")
        send_sms_alert(student_id, display_name, DEVICE_ID, ROUTE_ID, ts, lat, lon)
    else:
        set_status(f"[BLOCKED] {display_name} — not on route", (100, 100, 220))
        publish_event(4, student_id, payload_str, lat, lon)
        log_scan_locally(student_id, "BOARD_INVALID_ROUTE", "NORMAL", lat, lon)
        invalid_count += 1
    total_scans += 1


def publish_event(event_code, student_id, qr_payload_str, lat, lon):
    payload = {
        "device_id": DEVICE_ID,
        "route_id": ROUTE_ID,
        "timestamp": int(time.time()),
        "latitude": lat,
        "longitude": lon,
        "event_code": event_code,
        "student_id": student_id,
        "qr_payload": qr_payload_str,
    }
    client.publish(MQTT_TOPIC, json.dumps(payload))


def open_camera(cam_index=0):
    old = _suppress_stderr()
    try:
        cap = cv2.VideoCapture(cam_index)
        if cap.isOpened():
            cap.set(cv2.CAP_PROP_FRAME_WIDTH, W)
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, H)
            for _ in range(5):
                ret, _ = cap.read()
                if ret:
                    return cap
                time.sleep(0.1)
            cap.release()
        return None
    finally:
        _restore_stderr(old)


def run():
    global camera_connected
    print("[SYSTEM] Trackora Scanner — waiting for camera...")

    cap = None
    while True:
        if cap is None or not cap.isOpened():
            if cap:
                cap.release()
                cap = None
            cap = open_camera(CAMERA_INDEX)
            if cap is not None:
                camera_connected = True
                print("[SYSTEM] Camera connected.")
                set_status("Camera ready", (100, 220, 100))
            else:
                camera_connected = False
                blank = 255 * np.ones((H, W, 3), dtype=np.uint8)
                cv2.putText(blank, "NO CAMERA", (W // 2 - 120, H // 2 - 30),
                            cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 200), 2)
                cv2.putText(blank, "Connect USB camera at /dev/video0", (W // 2 - 200, H // 2 + 20),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.55, (100, 100, 100), 1)
                cv2.putText(blank, "Retrying every 2s...   (q to quit)", (W // 2 - 160, H // 2 + 60),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (80, 80, 80), 1)
                cv2.imshow("Trackora Scanner", blank)
                key = cv2.waitKey(2000) & 0xFF
                if key in (ord("q"), 27):
                    break
                continue

        try:
            ret, frame = cap.read()
        except Exception:
            ret = False

        if not ret:
            print("[WARN] Frame grab failed — camera disconnected.")
            camera_connected = False
            cap.release()
            cap = None
            set_status("Camera lost — reconnecting...", (0, 0, 200))
            continue

        frame = cv2.resize(frame, (W, H))

        decoded_objs = pyzbar.decode(frame)
        for obj in decoded_objs:
            qr_data = obj.data.decode("utf-8")
            process_decoded_qr(qr_data)

        status_color = last_event_color if time.time() - last_event_time < 3 else (60, 60, 60)
        frame = draw_overlay(frame, last_event_text, status_color)

        cv2.imshow("Trackora Scanner", frame)
        key = cv2.waitKey(1) & 0xFF
        if key in (ord("q"), 27):
            print("[SYSTEM] Stopped by user")
            break

    if cap:
        cap.release()
    cv2.destroyAllWindows()
    client.loop_stop()
    client.disconnect()


if __name__ == "__main__":
    run()
