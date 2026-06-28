#!/bin/bash
# Start both Gateway and Web UI

cd "$(dirname "$0")"

echo "Starting Hermes Web Chat..."
echo

# Start gateway in background
echo "[1/2] Starting gateway server on port 8080..."
python3 gateway-server.py > gateway.log 2>&1 &
GATEWAY_PID=$!
echo "Gateway PID: $GATEWAY_PID"

# Wait for gateway
sleep 2

# Start Next.js
echo "[2/2] Starting web UI on port 3000..."
npm run dev

# Cleanup on exit
trap "kill $GATEWAY_PID 2>/dev/null" EXIT
