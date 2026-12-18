import json
import os
import re
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from mobility_lab.core import demo_result, grafico_svg, plan_routine
from mobility_lab.server import make_server
from mobility_lab.web import pagina_html

ROOT = os.path.join(os.path.dirname(__file__), "..")


class CoreTest(unittest.TestCase):
    def test_demo(self):
        d = demo_result()
        self.assertEqual(d["joints"], ["ankles", "hips", "thoracic"])
        self.assertEqual(len(d["drills"]), 6)
        self.assertAlmostEqual(d["totalMinutes"], 15.0, delta=0.2)

    def test_sport_suggests_joints(self):
        d = plan_routine({"sport": "swimming", "minutes": 10})
        self.assertIn("shoulders", d["joints"])

    def test_joint_order_ground_up(self):
        d = plan_routine({"joints": ["neck", "ankles"], "minutes": 10})
        self.assertEqual(d["joints"], ["ankles", "neck"])

    def test_high_stiffness_adds_third_drill(self):
        soft = plan_routine({"joints": ["hips"], "minutes": 10, "stiffness": 3})
        stiff = plan_routine({"joints": ["hips"], "minutes": 10, "stiffness": 9})
        self.assertGreater(len(stiff["drills"]), len(soft["drills"]))

    def test_drill_seconds_capped(self):
        d = plan_routine({"joints": ["hips"], "minutes": 45, "stiffness": 9})
        self.assertTrue(all(x["seconds"] <= 180 for x in d["drills"]))

    def test_validation(self):
        for bad in ({"sport": "golf"}, {"minutes": 2}, {"stiffness": 99},
                    {"joints": ["elbows"]}):
            with self.assertRaises(ValueError):
                plan_routine(bad)

    def test_demo_deterministic(self):
        self.assertEqual(demo_result(), demo_result())

    def test_grafico(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("#22d3ee", grafico_svg())


class I18nTest(unittest.TestCase):
    def _keys(self, html, lang):
        m = re.search(r'"%s":\{([^}]*)\}' % lang, html)
        self.assertIsNotNone(m, lang)
        return sorted(re.findall(r'"([A-Za-z0-9_]+)":', m.group(1)))

    def test_page_trilingual(self):
        html = pagina_html()
        for lang in ("en", "pt", "es"):
            self.assertIn(f'data-lang="{lang}"', html)
        self.assertIn("localStorage", html)
        self.assertEqual(self._keys(html, "pt"), self._keys(html, "en"))
        self.assertEqual(self._keys(html, "es"), self._keys(html, "en"))

    def test_readmes(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            path = os.path.join(ROOT, name)
            self.assertTrue(os.path.exists(path), name)
            txt = open(path, encoding="utf-8").read()
            self.assertIn("README.pt-BR.md", txt)
            self.assertIn("README.es.md", txt)
            self.assertIn("assets/demo.gif", txt)


class ServerTest(unittest.TestCase):
    def test_health_demo_and_plan(self):
        server = make_server(0)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                self.assertEqual(json.load(r),
                                 {"ok": True, "agente": "ara1718", "porta": 17180})
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/plan",
                data=json.dumps({"sport": "desk", "minutes": 10}).encode(),
                headers={"content-type": "application/json"})
            with urllib.request.urlopen(req) as r:
                self.assertEqual(json.load(r)["agent"], "ara1718")
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/") as r:
                self.assertIn('data-lang="es"', r.read().decode())
        finally:
            server.shutdown()


if __name__ == "__main__":
    unittest.main()
