import os
import http.server
import json
import socket


class AppHandler(http.server.BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/health":
            self._ok({"status": "ok"})
            return

        body = {
            "path": self.path,
            "headers": dict(self.headers),
            "backend": "python3",
        }
        self._ok(body)

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length) if length else b""
        body = {
            "path": self.path,
            "headers": dict(self.headers),
            "body": raw.decode("utf-8", errors="replace"),
            "backend": "python3",
        }
        self._ok(body)

    def _ok(self, data):
        payload = json.dumps(data, indent=2).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, fmt, *args):
        print(f"[backend] {self.client_address[0]} - {fmt % args}")


def _resolve_host(host):
    try:
        socket.getaddrinfo(host, 0)
    except socket.gaierror:
        return host
    return host


if __name__ == "__main__":
    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", "8080"))
    server = http.server.HTTPServer((host, port), AppHandler)
    print(f"Backend listening on {host}:{port}")
    server.serve_forever()
