import json
import os
import random
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

PORT = int(os.environ.get("PORT", "10000"))
APP_NAME = "RA Community Bot"
POSTS = []


def load_html():
    html_path = os.path.join(os.path.dirname(__file__), "templates", "index.html")
    if os.path.exists(html_path):
        with open(html_path, "r", encoding="utf-8") as f:
            return f.read().replace("{{APP_NAME}}", APP_NAME)
    return f"<h1>{APP_NAME} Live</h1>"


class Handler(BaseHTTPRequestHandler):
    def _send_json(self, status_code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_html(self, html_text):
        body = html_text.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path

        if path == "/":
            self._send_html(load_html())
            return

        if path == "/api/health":
            self._send_json(200, {
                "ok": True,
                "app": APP_NAME,
                "mode": "BOTH",
                "groqConfigured": bool(os.environ.get("GROQ_AI_API_KEY", "").strip()),
                "geminiConfigured": bool(os.environ.get("GEMINI_AI_API_KEY", "").strip()),
            })
            return

        if path == "/api/signal":
            qs = parse_qs(parsed.query)
            pair = (qs.get("pair", ["EUR/USD"])[0] or "EUR/USD").strip().upper()
            tf = (qs.get("tf", ["1M"])[0] or "1M").strip().upper()
            direction = random.choice(["UP", "DOWN"])
            confidence = random.randint(76, 94)
            self._send_json(200, {
                "ok": True,
                "pair": pair,
                "timeframe": tf,
                "direction": direction,
                "confidence": confidence,
                "time": datetime.now(timezone.utc).strftime("%H:%M:%S UTC"),
            })
            return

        self._send_json(404, {"ok": False, "error": "Not found"})

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path != "/api/post":
            self._send_json(404, {"ok": False, "error": "Not found"})
            return

        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length > 0 else b"{}"
        try:
            data = json.loads(raw.decode("utf-8"))
        except Exception:
            data = {}

        direction = str(data.get("direction", "UP")).strip().upper()
        if direction not in ("UP", "DOWN"):
            direction = "UP"

        entry = {
            "pair": str(data.get("pair", "EUR/USD")).strip().upper(),
            "direction": direction,
            "confidence": data.get("confidence", 82),
            "time": datetime.now(timezone.utc).strftime("%H:%M:%S UTC"),
        }
        POSTS.insert(0, entry)
        del POSTS[15:]
        self._send_json(200, {"ok": True, "posts": POSTS})

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    server.serve_forever()
