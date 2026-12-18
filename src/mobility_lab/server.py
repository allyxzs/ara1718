"""Local HTTP API + page. 127.0.0.1 only, stdlib only."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import demo_result, plan_routine
from .web import pagina_html

PORTA_PADRAO = 17180


def make_handler():
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def _send(self, status, body, ctype):
            data = body.encode("utf-8")
            self.send_response(status)
            self.send_header("content-type", ctype)
            self.send_header("content-length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def _json(self, status, obj):
            self._send(status, json.dumps(obj), "application/json; charset=utf-8")

        def do_GET(self):
            if self.path == "/":
                self._send(200, pagina_html(), "text/html; charset=utf-8")
            elif self.path == "/api/health":
                self._json(200, {"ok": True, "agente": "ara1718", "porta": PORTA_PADRAO})
            elif self.path == "/api/demo":
                self._json(200, demo_result())
            else:
                self._json(404, {"ok": False, "error": "not found"})

        def do_POST(self):
            if self.path != "/api/plan":
                self._json(404, {"ok": False, "error": "not found"})
                return
            try:
                length = int(self.headers.get("content-length") or 0)
                raw = self.rfile.read(min(length, 1000000)).decode("utf-8")
                self._json(200, plan_routine(json.loads(raw) if raw.strip() else {}))
            except Exception as exc:  # validation / bad JSON
                self._json(400, {"ok": False, "error": str(exc)})

    return Handler


def make_server(port=PORTA_PADRAO):
    return ThreadingHTTPServer(("127.0.0.1", port), make_handler())


def serve(port=PORTA_PADRAO):
    server = make_server(port)
    print(f"ARA 1718 Mobility and Stretching Lab at http://127.0.0.1:{port}/ (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
