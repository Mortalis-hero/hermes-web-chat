# Hermes Web Chat

Web interface lokal untuk Hermes Agent dengan UI dark theme mirip Claude.ai.

## ✅ Status

**FULLY WORKING** — Gateway + Web UI tested end-to-end.

- ✅ Next.js 16 (App Router + Tailwind CSS v4)
- ✅ Python gateway server (port 8080)
- ✅ Chat API integration dengan Hermes CLI
- ✅ Real-time messaging
- ✅ Dark UI (Claude.ai-inspired)
- ✅ CORS enabled
- ✅ Health check endpoint
- ✅ Optional API key auth

## Quick Start

```bash
# 1. Install dependencies
npm install

# 2. Build (optional, untuk production)
npm run build

# 3. Start everything (gateway + web UI)
./start-all.sh
```

Buka http://localhost:3000

## Manual Start (separate terminals)

```bash
# Terminal 1: Gateway
./start-gateway.sh
# atau: python3 gateway-server.py

# Terminal 2: Web UI
npm run dev
```

## Architecture

```
Browser (localhost:3000)
    ↓ HTTP POST /api/chat
Next.js API Route
    ↓ HTTP POST
Gateway Server (localhost:8080)
    ↓ subprocess
Hermes CLI (hermes chat -q "message")
    ↓ tool execution
Your Codespace filesystem/terminal/etc
```

## Endpoints

### Gateway (port 8080)
- `GET /health` — Health check
- `POST /api/chat` — Send message to Hermes
  ```json
  {
    "message": "your prompt here"
  }
  ```

### Web UI (port 3000)
- `/` — Chat interface
- `/api/chat` — Next.js API proxy to gateway

## Configuration

`.env.local`:
```bash
GATEWAY_PORT=8080
HERMES_API_KEY=  # optional, untuk auth
HERMES_GATEWAY_URL=http://localhost:8080
```

## Features

✅ **Implemented:**
- Real-time chat dengan Hermes Agent
- Claude.ai-inspired dark UI
- Message history (in-memory)
- Typing indicators
- Mobile responsive
- CORS support
- Health checks
- Optional bearer token auth

🚧 **Coming Soon:**
- Session persistence (localStorage/backend)
- File upload
- Streaming responses (SSE)
- Multi-session management
- Message editing/regeneration

## Deployment

Lihat [DEPLOYMENT.md](./DEPLOYMENT.md) untuk:
- Vercel deployment (frontend only)
- Docker full-stack
- VPS all-in-one setup
- Cloudflare Tunnel / ngrok

## Testing

```bash
# Health check
curl http://localhost:8080/health

# Send message
curl -X POST http://localhost:8080/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "hi"}'
```

## Tech Stack

- **Frontend:** Next.js 16, React 19, Tailwind CSS v4
- **Backend:** Python 3 HTTP server
- **Agent:** Hermes Agent CLI
- **Deployment:** Vercel-ready (frontend) + standalone gateway

## Security Notes

- Gateway runs on `0.0.0.0:8080` (accessible from network)
- Set `HERMES_API_KEY` untuk enable auth
- Gunakan HTTPS di production (reverse proxy/tunnel)
- Timeout: 3 menit per request
