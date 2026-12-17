import json
import os
import re
import sys
import threading
import unittest
import urllib.request
from http.server import HTTPServer

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from monitor_saneamento.core import alertas, demo, grafico_svg, indice, relatorio, status
from monitor_saneamento.server import make_handler
from monitor_saneamento.web import PAGINA

RAIZ = os.path.join(os.path.dirname(__file__), "..")


class TestCore(unittest.TestCase):
    def test_indice_e_status(self):
        b = {"name": "X", "water": 100, "sewage": 100, "losses": 0}
        self.assertEqual(indice(b), 100.0)
        self.assertEqual(status(100), "good")
        self.assertEqual(status(50), "critical")

    def test_alertas_por_limiar(self):
        b = {"name": "Y", "water": 90, "sewage": 60, "losses": 40}
        self.assertEqual(len(alertas(b)), 3)
        bom = {"name": "Z", "water": 99, "sewage": 95, "losses": 15}
        self.assertEqual(alertas(bom), [])

    def test_demo_e_exemplo(self):
        rel = demo()
        self.assertEqual(rel["summary"]["neighborhoods"], 6)
        self.assertGreater(rel["summary"]["alerts"], 0)
        with open(os.path.join(RAIZ, "exemplo", "bairros.json"), encoding="utf-8") as f:
            self.assertEqual(relatorio(json.load(f))["summary"]["neighborhoods"], 6)
        with self.assertRaises(ValueError):
            relatorio([])
        with self.assertRaises(ValueError):
            relatorio([{"name": "A", "water": 101, "sewage": 50, "losses": 10}])

    def test_grafico_deterministico(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("#3ddc84", grafico_svg())


class TestServidor(unittest.TestCase):
    def test_health_demo_monitor(self):
        srv = HTTPServer(("127.0.0.1", 0), make_handler())
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        base = "http://127.0.0.1:%d" % srv.server_address[1]
        try:
            with urllib.request.urlopen(base + "/api/health") as r:
                self.assertEqual(json.load(r), {"ok": True, "agente": "ara1090", "porta": 10900})
            with urllib.request.urlopen(base + "/api/demo") as r:
                self.assertEqual(json.load(r)["agent"], "ara1090")
            req = urllib.request.Request(
                base + "/api/monitor", method="POST",
                data=json.dumps([{"name": "A", "water": 99, "sewage": 95, "losses": 10}]).encode())
            with urllib.request.urlopen(req) as r:
                self.assertEqual(json.load(r)["neighborhoods"][0]["status"], "good")
            with urllib.request.urlopen(base + "/") as r:
                self.assertIn('data-lang="es"', r.read().decode("utf-8"))
        finally:
            srv.shutdown()


class TestTrilingue(unittest.TestCase):
    def chaves(self, lang):
        fim = {"en": '\n "pt":', "pt": '\n "es":', "es": "\n};"}[lang]
        bloco = PAGINA.split('"%s": {' % lang)[1].split(fim)[0]
        return sorted(re.findall(r'^\s*"([a-zA-Z0-9_]+)":', bloco, re.M))

    def test_chaves_iguais(self):
        en, pt, es = self.chaves("en"), self.chaves("pt"), self.chaves("es")
        self.assertGreaterEqual(len(en), 20)
        self.assertEqual(en, pt)
        self.assertEqual(en, es)
        for trecho in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       "localStorage", "ara1090-lang"):
            self.assertIn(trecho, PAGINA)

    def test_readmes(self):
        with open(os.path.join(RAIZ, "README.md"), encoding="utf-8") as f:
            readme = f.read()
        self.assertIn("README.pt-BR.md", readme)
        self.assertIn("README.es.md", readme)
        self.assertTrue(os.path.exists(os.path.join(RAIZ, "README.pt-BR.md")))
        self.assertTrue(os.path.exists(os.path.join(RAIZ, "README.es.md")))


if __name__ == "__main__":
    unittest.main()
