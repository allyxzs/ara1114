import json
import sys
import threading
import unittest
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from plano_movimento.core import DEMO_INPUT, grafico_svg, plan, validate, weeks_to_goal
from plano_movimento.server import make_server
from plano_movimento.web import DICTIONARIES, PAGE_HTML


class CoreTests(unittest.TestCase):
    def test_demo_staircase(self):
        result = plan(dict(DEMO_INPUT))
        sessions = [r["session"] for r in result["weeks"]]
        self.assertEqual(sessions, [10, 11, 12, 11, 13, 15, 16, 14, 18, 19, 21, 24])
        self.assertEqual(result["summary"]["totalMinutes"], 920)
        self.assertEqual(result["summary"]["finalSession"], 24)
        self.assertEqual(result["summary"]["weeklyAtGoal"], 150)
        kinds = [r["kind"] for r in result["weeks"]]
        self.assertEqual(kinds[3], "deload")
        self.assertEqual(kinds[7], "deload")

    def test_gradual_no_big_jumps(self):
        result = plan({"currentMinutes": 5, "goalMinutes": 60, "weeks": 26,
                       "daysPerWeek": 4, "intensity": "low"})
        sessions = [r["session"] for r in result["weeks"]]
        peak = sessions[0]
        for cur in sessions[1:]:
            self.assertLessEqual(cur - peak, max(2, round(peak * 0.12)))
            peak = max(peak, cur)

    def test_goal_reached_and_maintenance(self):
        cfg = validate({"currentMinutes": 28, "goalMinutes": 30, "weeks": 6,
                        "daysPerWeek": 3, "intensity": "moderate"})
        self.assertLessEqual(weeks_to_goal(cfg), 3)
        result = plan({"currentMinutes": 30, "goalMinutes": 30, "weeks": 4,
                       "daysPerWeek": 3, "intensity": "moderate"})
        self.assertEqual(result["summary"]["weeksToGoal"], 0)
        self.assertIn("already_at_goal", [a["code"] for a in result["alerts"]])

    def test_validation(self):
        with self.assertRaises(ValueError):
            validate({"weeks": 99})
        with self.assertRaises(ValueError):
            validate({"intensity": "extreme"})
        with self.assertRaises(ValueError):
            validate({"daysPerWeek": 0})

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("ARA 1114", grafico_svg())


class I18nTests(unittest.TestCase):
    def test_dictionaries_same_keys(self):
        en = set(DICTIONARIES["en"])
        self.assertEqual(set(DICTIONARIES["pt"]), en)
        self.assertEqual(set(DICTIONARIES["es"]), en)
        for lang, d in DICTIONARIES.items():
            for k, v in d.items():
                self.assertTrue(v.strip(), f"{lang}.{k}")

    def test_page_embeds_i18n_selector_and_localstorage(self):
        self.assertIn('id="i18n-data"', PAGE_HTML)
        for lang in ("en", "pt", "es"):
            self.assertIn(f'data-lang="{lang}"', PAGE_HTML)
        self.assertIn("localStorage.getItem('ara1114-lang')", PAGE_HTML)
        self.assertIn("localStorage.setItem('ara1114-lang'", PAGE_HTML)
        self.assertIn('<html lang="en">', PAGE_HTML)
        self.assertNotIn("https://", PAGE_HTML)
        self.assertNotIn("http://cdn", PAGE_HTML)

    def test_readmes_link_each_other(self):
        files = ["README.md", "README.pt-BR.md", "README.es.md"]
        for name in files:
            text = (ROOT / name).read_text(encoding="utf-8")
            for other in files:
                if other != name:
                    self.assertIn(other, text[:1200], f"{name} links {other}")
            self.assertIn("assets/demo.gif", text)
            self.assertIn("127.0.0.1:11140", text)


class ServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = make_server(0)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()

    def _get(self, path):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}{path}") as resp:
            return resp.status, resp.read().decode("utf-8")

    def test_health_demo_page(self):
        status, body = self._get("/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body), {"ok": True, "agente": "ara1114", "porta": 11140})
        _, body = self._get("/api/demo")
        self.assertEqual(json.loads(body)["summary"]["totalMinutes"], 920)
        _, body = self._get("/")
        self.assertIn("ARA 1114", body)

    def test_post_plan_and_validation_error(self):
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/plan",
            data=json.dumps({"currentMinutes": 8, "goalMinutes": 20, "weeks": 8,
                             "daysPerWeek": 4, "intensity": "low"}).encode(),
            headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req) as resp:
            self.assertEqual(resp.status, 200)
            self.assertEqual(len(json.loads(resp.read())["weeks"]), 8)
        bad = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/plan",
            data=json.dumps({"weeks": 500}).encode(),
            headers={"Content-Type": "application/json"}, method="POST")
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(bad)
        self.assertEqual(ctx.exception.code, 400)


if __name__ == "__main__":
    unittest.main()
