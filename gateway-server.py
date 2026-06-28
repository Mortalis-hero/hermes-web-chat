#!/usr/bin/env python3
"""
Simple HTTP gateway for Hermes Agent web chat.
Receives chat requests and forwards to Hermes Agent.
"""

import os
import sys
import json
import asyncio
import subprocess
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

PORT = int(os.getenv('GATEWAY_PORT', '8080'))
API_KEY = os.getenv('HERMES_API_KEY', '')

class HermesGatewayHandler(BaseHTTPRequestHandler):
    def _set_headers(self, status=200, content_type='application/json'):
        self.send_response(status)
        self.send_header('Content-Type', content_type)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
        self.end_headers()

    def do_OPTIONS(self):
        self._set_headers(204)

    def do_GET(self):
        if self.path == '/health':
            self._set_headers()
            self.wfile.write(json.dumps({'status': 'ok'}).encode())
        else:
            self._set_headers(404)
            self.wfile.write(json.dumps({'error': 'Not found'}).encode())

    def do_POST(self):
        if self.path == '/api/chat':
            # Check API key if configured
            if API_KEY:
                auth_header = self.headers.get('Authorization', '')
                if not auth_header.startswith('Bearer ') or auth_header[7:] != API_KEY:
                    self._set_headers(401)
                    self.wfile.write(json.dumps({'error': 'Unauthorized'}).encode())
                    return

            # Parse request
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length)
            
            try:
                data = json.loads(body)
                message = data.get('message', '')
                
                if not message:
                    self._set_headers(400)
                    self.wfile.write(json.dumps({'error': 'Message required'}).encode())
                    return

                # Call Hermes Agent
                response = self._call_hermes(message)
                
                self._set_headers()
                self.wfile.write(json.dumps({'response': response}).encode())
                
            except json.JSONDecodeError:
                self._set_headers(400)
                self.wfile.write(json.dumps({'error': 'Invalid JSON'}).encode())
            except Exception as e:
                print(f"Error: {e}", file=sys.stderr)
                self._set_headers(500)
                self.wfile.write(json.dumps({'error': str(e)}).encode())
        else:
            self._set_headers(404)
            self.wfile.write(json.dumps({'error': 'Not found'}).encode())

    def _call_hermes(self, message: str) -> str:
        """Call Hermes Agent CLI and return response."""
        try:
            # Run hermes chat in one-shot mode
            result = subprocess.run(
                ['hermes', 'chat', '-q', message, '-Q'],
                capture_output=True,
                text=True,
                timeout=180,
                cwd='/workspaces/bug-hunting'
            )
            
            if result.returncode == 0:
                return result.stdout.strip()
            else:
                error = result.stderr.strip() or result.stdout.strip()
                return f"Error: {error}"
                
        except subprocess.TimeoutExpired:
            return "Request timeout (3 minutes)"
        except FileNotFoundError:
            return "Hermes CLI not found. Is it installed?"
        except Exception as e:
            return f"Internal error: {str(e)}"

    def log_message(self, format, *args):
        """Suppress default logging, use custom format."""
        print(f"[{self.log_date_time_string()}] {format % args}", file=sys.stderr)


def main():
    server_address = ('0.0.0.0', PORT)
    httpd = HTTPServer(server_address, HermesGatewayHandler)
    
    print(f"Hermes Gateway Server")
    print(f"Listening on http://0.0.0.0:{PORT}")
    print(f"API endpoint: http://localhost:{PORT}/api/chat")
    print(f"Health check: http://localhost:{PORT}/health")
    if API_KEY:
        print(f"Auth: Bearer token required")
    print()
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down...")
        httpd.shutdown()


if __name__ == '__main__':
    main()
