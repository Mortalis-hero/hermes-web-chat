# Deployment Guide

## Local Development

### Quick Start
```bash
./start-all.sh
```
This starts both gateway (port 8080) and web UI (port 3000).

### Separate Processes
```bash
# Terminal 1: Gateway
./start-gateway.sh

# Terminal 2: Web UI
npm run dev
```

Open http://localhost:3000

## Production Deployment

### Option 1: Vercel (Web UI only)

1. **Deploy Gateway separately** (VPS/cloud)
   ```bash
   # On your server
   nohup python3 gateway-server.py &
   ```

2. **Deploy to Vercel**
   ```bash
   vercel
   ```
   
3. **Set env vars in Vercel dashboard:**
   - `HERMES_GATEWAY_URL`: Your gateway public URL
   - `HERMES_API_KEY`: (optional) Auth token

### Option 2: Docker (Full Stack)

```dockerfile
# Dockerfile
FROM node:20-slim

RUN apt-get update && apt-get install -y python3 python3-pip curl

# Install Hermes
RUN curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash

WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build

EXPOSE 3000 8080

CMD ["./start-all.sh"]
```

Build & run:
```bash
docker build -t hermes-web-chat .
docker run -p 3000:3000 -p 8080:8080 \
  -e OPENROUTER_API_KEY=sk-xxx \
  hermes-web-chat
```

### Option 3: VPS (All-in-one)

```bash
# Install dependencies
curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt-get install -y nodejs

# Clone & setup
git clone <your-repo>
cd hermes-web-chat
npm install
npm run build

# Run with PM2
npm install -g pm2
pm2 start gateway-server.py --name hermes-gateway --interpreter python3
pm2 start npm --name hermes-web -- start
pm2 save
pm2 startup
```

## Security Notes

1. **Always use HTTPS in production** (Cloudflare Tunnel / nginx reverse proxy)
2. **Set HERMES_API_KEY** in .env.local for auth
3. **Firewall**: Only expose 3000 (web) publicly, keep 8080 (gateway) internal
4. **Rate limiting**: Add nginx rate limits or Cloudflare protection

## Tunneling for Dev/Demo

### Cloudflare Tunnel (recommended)
```bash
cloudflared tunnel --url http://localhost:3000
```

### ngrok
```bash
ngrok http 3000
```

Set the tunnel URL as `HERMES_GATEWAY_URL` in Vercel.
