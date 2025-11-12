#!/usr/bin/env python3
import http.server
import socketserver
import os

# Muda para o diretório do frontend
os.chdir(os.path.dirname(os.path.abspath(__file__)))

PORT = 3000
Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"🌐 Servidor do Frontend rodando em: http://localhost:{PORT}")
    print(f"Pressione Ctrl+C para parar")
    httpd.serve_forever()
