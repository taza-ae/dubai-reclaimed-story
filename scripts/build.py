#!/usr/bin/env python3
"""Build the pages in docs/ from the templates in src/ and the figures.

    python scripts/build.py
    python scripts/build.py --home https://taza.ae/research/how-dubai-built-its-coast/   # move the main address there

1. scripts/figures.py works out every figure again from sources/.
2. Each {{key}} in src/*.html becomes that figure's text. {{pct:a/b}} is a ratio in percent (for bar widths),
   {{abs:key}} the figure without its sign. A key that does not exist stops the build.
3. Pictures from space are copied from sources/ to docs/img/space/.

The coast shapes (docs/data/coast.json) are made by scripts/coast_vectors.py; charts by scripts/charts.py.
Standard library only.
"""
import gzip, json, os, re, shutil, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figures  # noqa: E402

PAGES = "https://taza-ae.github.io/dubai-reclaimed-story/"
# The main address of the story: the one search engines should file and the README leads to. It is kept in src/home.txt.
# --home writes a new one, after checking that the page answers. The method page stays at PAGES: it exists only there.
HOME = os.path.join(ROOT, "src", "home.txt")
README_TAGS = "?utm_source=github&utm_medium=referral&utm_campaign=dubai-reclaimed-story&utm_content=readme"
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


def home():
    with open(HOME, encoding="utf-8") as f:
        return f.read().strip()


def move(url):
    """Make url the main address: src/home.txt, and the links to the story in README.md and llms.txt."""
    if not re.fullmatch(r"https://[a-z.-]+/([a-z0-9-]+/)*", url):
        sys.exit(f"not an address of a page that ends with a slash: {url}")
    ask = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(ask, timeout=30) as r:
            if r.geturl() != url:
                sys.exit(f"{url} leads on to {r.geturl()}; nothing changed")
    except OSError as err:
        sys.exit(f"{url} does not answer ({err}); nothing changed")
    old = home()
    new = {HOME: url + "\n"}
    for name, link in (("README.md", "[Read the story]({}" + README_TAGS + ")"), ("llms.txt", "[The story]({})")):
        path = os.path.join(ROOT, name)
        with open(path, encoding="utf-8") as f:
            text = f.read()
        if text.count(link.format(old)) != 1:
            sys.exit(f"{name}: expected {link.format(old)} once; nothing changed")
        new[path] = text.replace(link.format(old), link.format(url))
    for path, text in new.items():
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print("main address:", url)


def main():
    if "--home" in sys.argv:
        move(sys.argv[sys.argv.index("--home") + 1])
    fig = figures.main()
    docs = os.path.join(ROOT, "docs")
    for name, dst in (("1984.webp", "1984.webp"), ("1990.webp", "1990.webp"), ("2000.webp", "2000.webp"),
                      ("2010.webp", "2010.webp"), ("2020.webp", "2020.webp"), ("2026.webp", "2026.webp")):
        shutil.copyfile(os.path.join(ROOT, "sources/dubai-from-space/docs/years", name), os.path.join(docs, "img/space", dst))
    shutil.copyfile(os.path.join(ROOT, "sources/dubai-from-space/docs/green/2026.png"), os.path.join(docs, "img/space/green-2026.png"))
    embed = sum(gz(os.path.join(docs, p)) for p in ("embed/index.html", "story.js", "data/coast.json", "data/story.json",
                                                   "fonts/ibm-plex-sans-latin-600.woff2"))
    site = {"site.pages": PAGES, "site.canonical": home(), "loop.seconds": LOOP_SECONDS,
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
