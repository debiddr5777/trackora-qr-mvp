#!/usr/bin/env python3
"""Send SMS alert and verify API accepted it. Prints JSON result."""
import sys
import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("FAST2SMS_API_KEY", "")

if not API_KEY:
    print(json.dumps({"status": "skipped", "reason": "FAST2SMS_API_KEY not set"}))
    sys.exit(0)

if len(sys.argv) < 6:
    print(json.dumps({"status": "error", "reason": "Usage: <name> <bus_id> <route_id> <timestamp> <phone> [lat] [lon]"}))
    sys.exit(1)

name = sys.argv[1]
bus_id = sys.argv[2]
route_id = sys.argv[3]
ts = sys.argv[4]
phone = sys.argv[5]
lat = sys.argv[6] if len(sys.argv) > 6 else "20.296059"
lon = sys.argv[7] if len(sys.argv) > 7 else "85.824539"

maps_url = f"https://maps.google.com/?q={lat},{lon}"
msg = (
    f"Trackora Alert — {name} has boarded the bus {bus_id} "
    f"on route {route_id} at {ts}. "
    f"Track live location: {maps_url}"
)

number = phone.replace("+", "").replace(" ", "")
result = {"status": "unknown", "name": name, "bus_id": bus_id, "ts": ts}

try:
    params = {
        "authorization": API_KEY,
        "route": "q",
        "message": msg,
        "numbers": number,
    }
    resp = requests.get("https://www.fast2sms.com/dev/bulkV2", params=params, timeout=15)
    data = resp.json()

    if resp.status_code == 200 and data.get("return"):
        result["status"] = "sent"
        result["messageId"] = data.get("messageId") or str(data.get("request_id", ""))
    else:
        result["status"] = "failed"
        result["error"] = str(data)

except Exception as e:
    result["status"] = "error"
    result["error"] = str(e)

print(json.dumps(result))
