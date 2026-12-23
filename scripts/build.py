#!/usr/bin/env python3
"""Build the pages in docs/ from the templates in src/ and the figures.

    python scripts/build.py

1. scripts/figures.py works out every figure again from sources/.
2. Each {{key}} in src/*.html becomes that figure's text. {{pct:a/b}} is a ratio in percent (for bar widths),
   {{abs:key}} the figure without its sign. A key that does not exist stops the build.
3. Pictures from space are copied from sources/ to docs/img/space/.

The coast shapes (docs/data/coast.json) are made by scripts/coast_vectors.py; charts by scripts/charts.py.
Standard library only.
"""
import gzip, json, os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figures  # noqa: E402

PAGES = "https://taza-ae.github.io/dubai-reclaimed-story/"
# Where search engines should file the story. Change to the taza.ae address once that page is live.
CANONICAL = PAGES
LOOP_SECONDS = 7
PAGE_FILES = {"index.html": "index.html", "method.html": "method/index.html", "embed.html": "embed/index.html",
              "film.html": "film.html", "card.html": "card.html"}


def gz(path):
    return len(gzip.compress(open(path, "rb").read(), 9)) if os.path.exists(path) else 0


def fill(text, fig, site):
    def one(m):
        key = m.group(1).strip()
        if key.startswith("pct:"):
            a, b = key[4:].split("/")
            return f"{fig[a]['value'] / fig[b]['value'] * 100:.1f}"
        if key.startswith("abs:"):
            return fig[key[4:]]["text"].lstrip("−")
        if key.startswith("site.") or key.startswith("loop.") or key.startswith("embed."):
            return str(site[key])
        return fig[key]["text"]
    return re.sub(r"\{\{([^{}]+)\}\}", one, text)


def main():
    fig = figures.main()
    docs = os.path.join(ROOT, "docs")
    for name, dst in (("1984.webp", "1984.webp"), ("1990.webp", "1990.webp"), ("2000.webp", "2000.webp"),
                      ("2010.webp", "2010.webp"), ("2020.webp", "2020.webp"), ("2026.webp", "2026.webp")):
        shutil.copyfile(os.path.join(ROOT, "sources/dubai-from-space/docs/years", name), os.path.join(docs, "img/space", dst))
    shutil.copyfile(os.path.join(ROOT, "sources/dubai-from-space/docs/green/2026.png"), os.path.join(docs, "img/space/green-2026.png"))
    embed = sum(gz(os.path.join(docs, p)) for p in ("embed/index.html", "story.js", "data/coast.json", "data/story.json",
                                                   "fonts/ibm-plex-sans-latin-600.woff2"))
    site = {"site.pages": PAGES, "site.canonical": CANONICAL, "loop.seconds": LOOP_SECONDS,
            "embed.kb": int(round(embed / 1024 / 10.0) * 10) or 120}
    for src, dst in PAGE_FILES.items():
        p = os.path.join(ROOT, "src", src)
        if not os.path.exists(p):
            continue
        out = os.path.join(docs, dst)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        html = fill(open(p, encoding="utf-8").read(), fig, site)
        with open(out, "w", encoding="utf-8") as f:
            f.write(html)
        print("built", dst, len(html) // 1024, "KB,", gz(out) // 1024, "KB gzip")
    open(os.path.join(docs, ".nojekyll"), "w").close()


if __name__ == "__main__":
    main()
