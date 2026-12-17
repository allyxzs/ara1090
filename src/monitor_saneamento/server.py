"""Servidor local 127.0.0.1:10900, só biblioteca padrão."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from .core import demo, relatorio
from .web import PAGINA

PORTA = 10900


def make_handler():
    class Handler(BaseHTTPRequestHandler):
        def _json(self, status, obj):
            corpo = json.dumps(obj, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("content-type", "application/json; charset=utf-8")
            self.send_header("content-length", str(len(corpo)))
            self.end_headers()
            self.wfile.write(corpo)

        def do_GET(self):
            if self.path == "/":
                corpo = PAGINA.encode("utf-8")
                self.send_response(200)
                self.send_header("content-type", "text/html; charset=utf-8")
                self.send_header("content-length", str(len(corpo)))
                self.end_headers()
                self.wfile.write(corpo)
            elif self.path == "/api/health":
                self._json(200, {"ok": True, "agente": "ara1090", "porta": PORTA})
            elif self.path == "/api/demo":
                self._json(200, demo())
            else:
                self._json(404, {"ok": False, "error": "not found"})

        def do_POST(self):
            if self.path != "/api/monitor":
                self._json(404, {"ok": False, "error": "not found"})
                return
            try:
                tamanho = int(self.headers.get("content-length", 0))
                dados = json.loads(self.rfile.read(min(tamanho, 1 << 20)).decode("utf-8"))
                self._json(200, relatorio(dados))
            except Exception as e:
                self._json(400, {"ok": False, "error": str(e)})

        def log_message(self, *args):
            pass

    return Handler


def serve(porta=PORTA):
    print("ARA 1090 · Sanitation Monitor — http://127.0.0.1:%d" % porta)
    HTTPServer(("127.0.0.1", porta), make_handler()).serve_forever()
