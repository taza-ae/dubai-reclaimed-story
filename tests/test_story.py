"""Checks that need nothing but Python: python3 -m unittest discover tests"""
import gzip
import hashlib
import json
import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
DOCS = os.path.join(ROOT, "docs")


def read(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def gz(*p):
    with open(os.path.join(ROOT, *p), "rb") as f:
        return len(gzip.compress(f.read(), 9))


class Sources(unittest.TestCase):
    def test_every_pinned_file_matches_its_hash(self):
        lock = json.loads(read("sources", "LOCK.json"))
        self.assertGreaterEqual(len(lock), 20)
        for name, rec in lock.items():
            with open(os.path.join(ROOT, "sources", name), "rb") as f:
                self.assertEqual(hashlib.sha256(f.read()).hexdigest(), rec["sha256"], name)


class Figures(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.saved = json.loads(read("data", "figures.json"))
        import figures
        cls.fresh = figures.main()

    def test_saved_figures_equal_a_fresh_run(self):
        self.assertEqual(set(self.saved), set(self.fresh))
        for k, v in self.fresh.items():
            self.assertEqual(self.saved[k]["text"], v["text"], k)
            self.assertAlmostEqual(self.saved[k]["value"], v["value"], places=6, msg=k)

    def test_every_figure_names_a_pinned_source(self):
        lock = json.loads(read("sources", "LOCK.json"))
        for k, v in self.saved.items():
            self.assertIn(v["source"], lock, k)

    def test_claims_of_the_text_hold(self):
        f = {k: v["value"] for k, v in self.saved.items()}
        self.assertGreater(f["coast.added_landsat"], f["coast.added_s2"])            # "between 68 and 80"
        self.assertGreater(f["coast.top_year_added"], f["palm.landsat"])             # "more than the whole of Palm Jumeirah"
        self.assertGreater(f["coast.share_2003_2010"], 75)
        self.assertLess(abs(f["pja.change_2010_2022"]), f["coast.quiet_span"])       # "inside the shiver"
        self.assertLess(abs(f["coast.added_s2"] - f["built.1990"]), 2)               # "about as much as the roofs of 1990"
        self.assertTrue(f["coast.added_s2"] <= f["picture.added"] <= f["coast.added_landsat"])
        self.assertTrue(f["palm.official"] < f["palm.dredger"] < f["palm.s2"] < f["palm.landsat"] < f["palm.footprint"])


class Pages(unittest.TestCase):
    def test_pages_are_the_templates_filled_from_the_figures(self):
        import build
        fig = json.loads(read("data", "figures.json"))
        for src, dst in build.PAGE_FILES.items():
            html = read("docs", dst)
            self.assertFalse("{{" in html, dst + " has an unfilled placeholder")
            keys = re.findall(r"\{\{([^{}]+)\}\}", read("src", src))
            for key in keys:
                key = key.strip()
                if key.split(":")[0] in ("pct", "abs") or key.split(".")[0] in ("site", "loop", "embed"):
                    continue
                self.assertIn(key, fig, f"{src}: {key}")

    def test_nothing_is_asked_from_other_servers(self):
        for dirpath, _, files in os.walk(DOCS):
            for name in files:
                if not name.endswith((".html", ".js", ".css")):
                    continue
                with open(os.path.join(dirpath, name), encoding="utf-8") as f:
                    text = re.sub(r"<pre.*?</pre>", "", f.read(), flags=re.S)   # code shown to the reader is not a request
                for bad in re.findall(r"""(?:src|srcset)=["']https?://[^"']+|url\(["']?https?://[^)]+|@import[^;]+|fetch\(["']https?://[^"']+""", text):
                    self.fail(f"{name}: loads {bad}")

    def test_local_links_and_pictures_exist(self):
        for dirpath, _, files in os.walk(DOCS):
            for name in files:
                if not name.endswith(".html"):
                    continue
                page = os.path.join(dirpath, name)
                with open(page, encoding="utf-8") as f:
                    text = re.sub(r"<pre.*?</pre>", "", f.read(), flags=re.S)
                for ref in re.findall(r"""(?:href|src|poster)=["']([^"'#?]+)""", text):
                    if re.match(r"[a-z]+:", ref):
                        continue
                    target = os.path.normpath(os.path.join(dirpath, ref))
                    if ref.endswith("/"):
                        target = os.path.join(target, "index.html")
                    self.assertTrue(os.path.exists(target), f"{os.path.relpath(page, DOCS)} -> {ref}")

    def test_the_page_stays_light(self):
        self.assertLess(gz("docs", "index.html"), 12_000)
        self.assertLess(gz("docs", "story.js"), 12_000)
        self.assertLess(gz("docs", "story.css"), 6_000)
        self.assertLess(gz("docs", "data", "coast.json"), 110_000)
        self.assertLess(os.path.getsize(os.path.join(DOCS, "loop", "dubai-coast-1984-2026.gif")), 900_000)

    def test_the_story_reads_without_scripts(self):
        html = read("docs", "index.html")
        self.assertIn('class="no-js"', html)
        self.assertGreaterEqual(html.count('class="fallback"'), 7)
        for img in re.findall(r"<img[^>]+>", html):
            self.assertRegex(img, r'alt="[^"]{12,}', img[:80])

    def test_the_counter_never_shows_a_value_between_two_years(self):
        js = read("docs", "story.js")
        body = js[js.index("function added("):js.index("function shownYear(")]
        self.assertIn("ys.indexOf(shownYear(year))", body)

    def test_shapes_cover_every_year(self):
        coast = json.loads(read("docs", "data", "coast.json"))
        story = json.loads(read("docs", "data", "story.json"))
        self.assertEqual(coast["years"], story["years"])
        self.assertEqual(len(story["added"]["all"]), len(story["years"]))


if __name__ == "__main__":
    unittest.main()
