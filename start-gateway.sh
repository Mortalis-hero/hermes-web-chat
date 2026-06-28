#!/bin/bash
# Start Hermes Gateway Server

cd "$(dirname "$0")"

echo "Starting Hermes Gateway Server..."
python3 gateway-server.py
