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

    def test_what_the_texts_say_about_noise_holds_in_the_table(self):
        import csv
        with open(os.path.join(ROOT, "sources", "dubai-coastline", "land_added.csv"), encoding="utf-8") as f:
            land = {(r["source"], int(r["year"])): float(r["land_added_km2"]) for r in csv.DictReader(f) if r["zone"] == "all"}
        years = sorted(y for s, y in land if s == "Landsat")
        falls = {b: land["Landsat", a] - land["Landsat", b] for a, b in zip(years, years[1:])}
        fall = max(falls, key=falls.get)
        both = [land["Landsat", y] - land["Sentinel-2", y] for s, y in land if s == "Sentinel-2"]
        readme, method, llms = (re.sub(r"\s+", " ", read(p)) for p in ("README.md", "METHOD.md", "llms.txt"))
        for text in (readme, method, llms):
            self.assertIn(f"up to {round(falls[fall])} km²", text)
            self.assertRegex(text, rf"\b{round(min(both))} (?:to|and) {round(max(both))} km²")
        self.assertIn(f"to the next ({fall})", readme)
        self.assertLess(max(abs(land["Landsat", y]) for y in years if y < 2002), 2)   # "within about 2 km² of its 1984 line"
        self.assertGreater(land["Landsat", fall + 2], land["Landsat", fall - 1])      # "it came back later"

    def test_the_newest_island(self):
        f = json.loads(read("data", "figures.json"))
        for text in (read("README.md"), read("llms.txt")):
            self.assertIn(f"{f['naia.s2']['text']} km²", text)
            self.assertIn(f"{f['naia.landsat']['text']} km²", text)

    def test_the_shipyard_is_not_called_a_contractor(self):
        pages = [read(p) for p in ("README.md", "METHOD.md", "llms.txt", "docs/index.html", "docs/method/index.html")]
        charts = [read("docs", "charts", n) for n in os.listdir(os.path.join(DOCS, "charts")) if n.endswith(".svg")]
        for text in pages + charts:
            self.assertNotRegex(text, r"(?i)dredging contractor|by the builders")
        self.assertTrue(all("Royal IHC" in t for t in pages))

    def test_the_count_of_figures(self):
        self.assertIn(f"works out {len(self.saved)} figures", read("METHOD.md"))
        self.assertIn(f"whole coast and {self.saved['coast.zones']['text']} zones", read("SOURCES.md"))


class Pages(unittest.TestCase):
    def test_one_main_address_everywhere(self):
        import build
        home = build.home()
        for page in ("index.html", "embed/index.html"):
            self.assertIn(f'<link rel="canonical" href="{home}">', read("docs", page))
        self.assertIn(f'<meta property="og:url" content="{home}">', read("docs", "index.html"))
        self.assertIn(f'<link rel="canonical" href="{build.PAGES}method/">', read("docs", "method", "index.html"))
        self.assertIn(f"[Read the story]({home}{build.README_TAGS})", read("README.md"))
        self.assertIn(f"[The story]({home})", read("llms.txt"))

    def test_chart_letters_can_be_read_on_a_phone(self):
        shown = re.findall(r'src="(charts/[^"]+\.svg)" width="(\d+)"', read("docs", "index.html"))
        self.assertEqual(len(shown), 3)
        for name, width in shown:
            smallest = min(float(s) for s in re.findall(r'font-size="([\d.]+)"', read("docs", name)))
            self.assertGreaterEqual(smallest * 350 / int(width), 10, name)

    def test_one_version(self):
        version = re.search(r"^## (\S+)", read("CHANGELOG.md"), re.M)[1]
        self.assertIn(f'version: "{version}"', read("CITATION.cff"))
        self.assertEqual(json.loads(read(".zenodo.json"))["version"], version)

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
