#!/usr/bin/env python3
from http.server import HTTPServer, BaseHTTPRequestHandler
import json

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            self.wfile.write(b"Hello from Effective Mobile!")
        elif self.path == '/health':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            health_response = json.dumps({
                "status": "healthy",
                "service": "backend"
            }).encode('utf-8')
            self.wfile.write(health_response)
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"404 Not Found")
    
    def log_message(self, format, *args):
        # Кастомное логирование для чистоты вывода
        print(f"[BACKEND] {self.address_string()} - {format % args}")

def run_server():
    port = 8080
    server = HTTPServer(('0.0.0.0', port), Handler)
    print(f"Backend server running on port {port}")
    print(f"Health check available at http://localhost:{port}/health")
    server.serve_forever()

if __name__ == '__main__':
    run_server()