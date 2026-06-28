#!/usr/bin/env python3
"""Test SMS sending via Fast2SMS (no MQTT, no scanner needed)."""
import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("FAST2SMS_API_KEY", "")
SMS_TO = os.getenv("SMS_TO", "")

if not API_KEY:
    print("[ERROR] FAST2SMS_API_KEY not set in .env")
    exit(1)
if not SMS_TO:
    print("[ERROR] SMS_TO not set in .env")
    exit(1)

number = SMS_TO.replace("+", "").replace(" ", "")
now = __import__('datetime').datetime.now()
time_str = now.strftime('%d-%b %I:%M%p')
message = (
    f"Trackora — SMS Test\n"
    f"System is live and operational.\n"
    f"Time: {time_str}\n"
    f"Test ID: tk-{now.strftime('%y%m%d%H%M')}\n"
    f"Platform: Trackora v1.0 | Bhubaneswar"
)

print(f"Sending to: {number}")
print(f"Message: {message}")
print()

params = {
    "authorization": API_KEY,
    "route": "q",
    "message": message,
    "numbers": number,
}

try:
    resp = requests.get("https://www.fast2sms.com/dev/bulkV2", params=params, timeout=15)
    data = resp.json()
    if resp.status_code == 200 and data.get("return"):
        print(f"[OK] SMS sent successfully!")
        print(f"Response: {data}")
    else:
        print(f"[FAIL] Fast2SMS error:")
        print(f"  HTTP {resp.status_code}")
        print(f"  Response: {data}")
except Exception as e:
    print(f"[ERROR] Request failed: {e}")
