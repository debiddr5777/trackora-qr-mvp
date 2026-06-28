#!/usr/bin/env bash
set -e

# ─────────────────────────────────────────────────────────
# Trackora — One-command Setup & Launch
# ─────────────────────────────────────────────────────────

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
APP_DIR="$SCRIPT_DIR/Trackora-QR-MVP"

RED='\033[0;31m'; GREEN='\033[0;32m'; YELLOW='\033[1;33m'; CYAN='\033[0;36m'; NC='\033[0m'
info()  { echo -e "${CYAN}[INFO]${NC} $1"; }
ok()    { echo -e "${GREEN}[OK]${NC} $1"; }
warn()  { echo -e "${YELLOW}[WARN]${NC} $1"; }
err()   { echo -e "${RED}[ERR]${NC} $1"; }

cleanup() {
    info "Shutting down..."
    kill $(jobs -p) 2>/dev/null
    exit 0
}
trap cleanup SIGINT SIGTERM

# ── Detect IP ──────────────────────────────────────────────
detect_ip() {
    if command -v hostname &>/dev/null; then
        hostname -I 2>/dev/null | awk '{print $1}'
    elif command -v ip &>/dev/null; then
        ip route get 1 | awk '{print $NF; exit}'
    else
        echo "127.0.0.1"
    fi
}

IP=$(detect_ip)
if [ -z "$IP" ] || [ "$IP" = "127.0.0.1" ]; then
    warn "Could not detect local IP, using 127.0.0.1"
    IP="127.0.0.1"
fi

# ── Check prerequisites ────────────────────────────────────
info "Checking prerequisites..."

command -v python3 &>/dev/null || { err "Python3 not found"; exit 1; }
command -v pip3 &>/dev/null  || pip3=$(command -v pip) 2>/dev/null || { err "pip not found"; exit 1; }
ok "Python $(python3 --version 2>&1)"

# Docker check (optional — only needed for Mosquitto)
DOCKER_AVAILABLE=false
if command -v docker &>/dev/null && docker info &>/dev/null 2>&1; then
    DOCKER_AVAILABLE=true
    ok "Docker available"
else
    warn "Docker not found — MQTT broker won't start automatically."
    warn "Install Docker or start Mosquitto manually on port 1883."
fi

# ── Install Python deps ────────────────────────────────────
info "Installing Python dependencies..."
cd "$APP_DIR"
pip3 install -r requirements.txt --quiet 2>&1 | tail -1
ok "Dependencies installed"

# ── Setup .env ─────────────────────────────────────────────
if [ ! -f .env ]; then
    info "Creating .env from env.example..."
    cp env.example .env
    # Auto-fill IP-dependent values
    if grep -q "127.0.0.1" .env; then
        sed -i "s/127.0.0.1/$IP/g" .env
    fi
    warn ".env created with defaults — edit FAST2SMS_API_KEY and SMS_TO if needed"
else
    ok ".env already exists"
fi

# Source .env
set -a; source .env; set +a

# ── Initialize DB ─────────────────────────────────────────
info "Initializing database..."
python3 init_db.py
ok "Database ready"

# ── Start Mosquitto (Docker) ───────────────────────────────
if [ "$DOCKER_AVAILABLE" = true ]; then
    if docker ps --format '{{.Names}}' 2>/dev/null | grep -q mosquitto; then
        ok "Mosquitto already running"
    else
        info "Starting Mosquitto via Docker..."
        docker run -d --name mosquitto --restart unless-stopped \
            -p 1883:1883 -p 9001:9001 \
            eclipse-mosquitto:2 2>/dev/null || true
        sleep 2
        if docker ps --format '{{.Names}}' 2>/dev/null | grep -q mosquitto; then
            ok "Mosquitto started"
        else
            warn "Mosquitto container may already exist. Run: docker start mosquitto"
        fi
    fi
fi

# ── Start Backend ──────────────────────────────────────────
info "Starting Trackora backend on port 8000..."
cd "$APP_DIR"
if command -v gnome-terminal &>/dev/null; then
    gnome-terminal -- bash -c "cd '$APP_DIR' && uvicorn main:app --host 0.0.0.0 --port 8000; exec bash" 2>/dev/null
    sleep 2
elif command -v xterm &>/dev/null; then
    xterm -e "cd '$APP_DIR' && uvicorn main:app --host 0.0.0.0 --port 8000; bash" &
    sleep 2
else
    uvicorn main:app --host 0.0.0.0 --port 8000 &
    sleep 3
fi
ok "Backend starting..."

# ── Start Scanner ──────────────────────────────────────────
info "Starting camera scanner..."
if [ -e /dev/video0 ]; then
    if command -v gnome-terminal &>/dev/null; then
        gnome-terminal -- bash -c "cd '$APP_DIR' && python3 scanner.py; exec bash" 2>/dev/null
    elif command -v xterm &>/dev/null; then
        xterm -e "cd '$APP_DIR' && python3 scanner.py; bash" &
    else
        python3 scanner.py &
    fi
    ok "Scanner starting..."
else
    warn "No camera at /dev/video0 — scanner not started"
    warn "Connect a USB camera or use test_pipeline.py for headless testing"
fi

# ── Done ───────────────────────────────────────────────────
echo ""
echo -e "${GREEN}╔══════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║        Trackora is UP and Running!             ║${NC}"
echo -e "${GREEN}╠══════════════════════════════════════════════════╣${NC}"
echo -e "${GREEN}║${NC}  Open on your phone:                           ${GREEN}║${NC}"
echo -e "${GREEN}║${NC}  ${CYAN}http://$IP:8000${NC}                           ${GREEN}║${NC}"
echo -e "${GREEN}║${NC}                                              ${GREEN}║${NC}"
echo -e "${GREEN}║${NC}  Backend API: ${CYAN}http://$IP:8000/health${NC}           ${GREEN}║${NC}"
echo -e "${GREEN}║${NC}  SMS test:    ${CYAN}http://$IP:8000/send-test-sms${NC}    ${GREEN}║${NC}"
echo -e "${GREEN}║${NC}                                              ${GREEN}║${NC}"
echo -e "${GREEN}║${NC}  Press ${YELLOW}Ctrl+C${NC} to stop everything               ${GREEN}║${NC}"
echo -e "${GREEN}╚══════════════════════════════════════════════════╝${NC}"
echo ""

# Wait for background processes
wait
