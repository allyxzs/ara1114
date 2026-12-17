"""Local HTTP server (127.0.0.1 only, stdlib)."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import DEMO_INPUT, plan
from .web import PAGE_HTML

PORT = 11140


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def _send(self, code, body, ctype):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/":
            self._send(200, PAGE_HTML, "text/html; charset=utf-8")
        elif self.path == "/api/health":
            self._send(200, json.dumps({"ok": True, "agente": "ara1114", "porta": PORT}),
                       "application/json; charset=utf-8")
        elif self.path == "/api/demo":
            self._send(200, json.dumps(plan(dict(DEMO_INPUT))), "application/json; charset=utf-8")
        else:
            self._send(404, json.dumps({"error": "not found"}), "application/json")

    def do_POST(self):
        if self.path != "/api/plan":
            self._send(404, json.dumps({"error": "not found"}), "application/json")
            return
        length = min(int(self.headers.get("Content-Length") or 0), 100000)
        try:
            payload = json.loads(self.rfile.read(length) or b"{}")
            self._send(200, json.dumps(plan(payload)), "application/json; charset=utf-8")
        except Exception as exc:  # validation / JSON errors -> 400
            self._send(400, json.dumps({"error": str(exc)}), "application/json")


def make_server(port=PORT):
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


def serve(port=PORT):
    server = make_server(port)
    print(f"ARA 1114 Daily Movement Plan at http://127.0.0.1:{port}")
    server.serve_forever()
