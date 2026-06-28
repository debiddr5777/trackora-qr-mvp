#!/usr/bin/env python3
"""
Trackora QR Code Display - shows a rotating TOTP QR code on screen.
Cycles through all students from the database.
Point your USB camera at this window to test the scanner.

Controls:
  v        - Toggle valid / invalid student ID
  SPACE    - Hide QR (release to show again) - for rapid-SOS flash test
  q / ESC  - Quit
"""
import cv2
import numpy as np
import json
import time
import sqlite3
import os
import sys
from pyotp import TOTP
import qrcode
from dotenv import load_dotenv

load_dotenv()

DB_PATH = os.getenv("DB_PATH", "trackora_local.db")
QR_SIZE = int(os.getenv("QR_DISPLAY_SIZE", "400"))
ROTATION_SEC = int(os.getenv("QR_ROTATION_SEC", "5"))
UNKNOWN_ID = "00000000-0000-0000-0000-000000000099"

WINDOW_NAME = "Trackora QR Code (point camera here)"


def load_students():
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute("SELECT student_id, student_name, shared_secret FROM student_whitelist").fetchall()
    conn.close()
    return [(sid, name, secret) for sid, name, secret in rows]


def make_qr_data(student_id, secret):
    totp_code = TOTP(secret).now()
    payload = {
        "student_id": student_id,
        "timestamp": int(time.time()),
        "totp": totp_code,
    }
    return json.dumps(payload)


def qr_to_opencv(data, size=QR_SIZE):
    img = qrcode.make(data, box_size=10, border=2)
    img = img.convert("RGB")
    arr = np.array(img)
    arr = cv2.cvtColor(arr, cv2.COLOR_RGB2BGR)
    return cv2.resize(arr, (size, size))


def main():
    students = load_students()
    if not students:
        print("[ERROR] No students in database. Run: python init_db.py")
        sys.exit(1)

    student_idx = 0
    use_valid = True
    qr_visible = True

    print(f"\n=== Trackora QR Display ({len(students)} students loaded) ===")
    print("Controls:")
    print("  v  - Toggle valid/invalid student")
    print("  SPACE - Hide/show QR (flash for SOS test)")
    print("  q / ESC - Quit\n")

    cv2.namedWindow(WINDOW_NAME, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(WINDOW_NAME, QR_SIZE, QR_SIZE + 80)

    last_refresh = 0
    last_qr_data = ""
    current_name = ""
    current_id = ""

    try:
        while True:
            now = time.time()

            if now - last_refresh > 0.5:
                if use_valid:
                    student_idx = (student_idx + 1) % len(students)
                    sid, name, secret = students[student_idx]
                    student_id = sid
                    current_name = name
                    current_id = sid[:8]
                    last_qr_data = make_qr_data(student_id, secret)
                else:
                    current_name = "UNKNOWN"
                    current_id = UNKNOWN_ID[:8]
                    last_qr_data = make_qr_data(UNKNOWN_ID, "")
                last_refresh = now

            canvas = np.zeros((QR_SIZE + 80, QR_SIZE, 3), dtype=np.uint8)

            if qr_visible:
                qr_img = qr_to_opencv(last_qr_data)
                canvas[0:QR_SIZE, 0:QR_SIZE] = qr_img
            else:
                cv2.putText(canvas, "QR HIDDEN", (QR_SIZE // 2 - 80, QR_SIZE // 2),
                            cv2.FONT_HERSHEY_SIMPLEX, 1.0, (80, 80, 80), 2)

            label = f"{'VALID' if use_valid else 'INVALID'}"
            color = (0, 200, 0) if use_valid else (0, 0, 200)
            countdown = ROTATION_SEC - 1 - (int(now) % ROTATION_SEC)
            cv2.putText(canvas, f"Student: {label} - {current_name}", (10, QR_SIZE + 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.55, color, 2)
            cv2.putText(canvas, f"ID: {current_id}", (10, QR_SIZE + 55),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.45, (180, 180, 180), 1)
            cv2.putText(canvas, f"Next: {countdown}s", (QR_SIZE - 120, QR_SIZE + 55),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.45, (100, 100, 100), 1)

            cv2.imshow(WINDOW_NAME, canvas)
            key = cv2.waitKey(50) & 0xFF

            if key in (ord("q"), 27):
                break
            elif key == ord("v"):
                use_valid = not use_valid
                last_refresh = 0
                print(f"[DISPLAY] Switched to {'VALID' if use_valid else 'INVALID'} student")
            elif key == 32:
                qr_visible = not qr_visible
                status = "HIDDEN (flash for SOS test)" if not qr_visible else "VISIBLE"
                print(f"[DISPLAY] QR {status}")
    except KeyboardInterrupt:
        pass
    finally:
        cv2.destroyAllWindows()
        print("[DISPLAY] Closed.")


if __name__ == "__main__":
    main()
