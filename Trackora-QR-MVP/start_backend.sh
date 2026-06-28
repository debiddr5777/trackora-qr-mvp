#!/bin/bash
cd "$(dirname "$0")"
source venv/bin/activate
nohup uvicorn main:app --host 0.0.0.0 --port 8000 > /tmp/trackora_backend.log 2>&1 &
echo $! > /tmp/trackora_backend.pid
echo "Backend started (PID: $(cat /tmp/trackora_backend.pid))"
