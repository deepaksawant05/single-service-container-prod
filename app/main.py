from http.server import BaseHTTPRequestHandler, HTTPServer
import os

class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in ("/", "/health"):
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Single Service Container!")
        else:
            self.send_response(404)
            self.end_headers()

if __name__ == "__main__":
    port = int(os.getenv("APP_PORT", 8080))
    server = HTTPServer(("0.0.0.0", port), HealthHandler)
    print("Starting server on port", port)
    server.serve_forever()

