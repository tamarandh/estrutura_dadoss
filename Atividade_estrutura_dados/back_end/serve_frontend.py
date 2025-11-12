import http.server
import socketserver
import os
from pathlib import Path

# Mudar para o diretório do frontend
FRONTEND_DIR = Path(__file__).parent.parent / "frontend"
os.chdir(FRONTEND_DIR)

PORT = 5000

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', '*')
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
    print(f"🌐 Servidor frontend rodando em http://127.0.0.1:{PORT}")
    print(f"📁 Servindo arquivos de: {FRONTEND_DIR}")
    print("Pressione Ctrl+C para parar...")
    httpd.serve_forever()
