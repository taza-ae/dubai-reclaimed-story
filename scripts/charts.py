#!/usr/bin/env python3
"""Three charts of the story as SVG, a light and a dark version of each.

Every number comes from data/figures.json and docs/data/story.json, which
scripts/figures.py works out from the source tables. Standard library only.

    python3 scripts/charts.py          # writes docs/charts/*.svg
    node scripts/render.mjs charts     # the same charts as PNG, 1600 x 1000
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "charts"
FIG = json.loads((ROOT / "data" / "figures.json").read_text())
STORY = json.loads((ROOT / "docs" / "data" / "story.json").read_text())

W, H = 1600, 1000
CREDIT = "Source: Taza (taza.ae), from Landsat and Sentinel-2 pictures"
THEMES = {
    "light": dict(bg="#ffffff", ink="#0b2230", soft="#55707c", grid="#e2e9eb", band="#eef4f3",
                  a="#0f9d86", b="#d8572a"),
    "dark": dict(bg="#061826", ink="#eef4f2", soft="#a9bcc2", grid="#173242", band="#0b2434",
                 a="#1fae94", b="#e26a36"),
}
FONT = "'IBM Plex Sans', 'Helvetica Neue', Helvetica, Arial, sans-serif"


def v(key):
    return FIG[key]["value"]


def t(key):
    return FIG[key]["text"]


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Svg:
    def __init__(self, th, title, sub, note):
        self.th, self.p = th, []
        self.p.append(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'role="img" aria-label="{esc(title)}. {esc(sub)}">'
            f'<style>@font-face{{font-family:"IBM Plex Sans";font-weight:400;src:url(../fonts/ibm-plex-sans-latin-400.woff2) format("woff2")}}'
            f'@font-face{{font-family:"IBM Plex Sans";font-weight:600;src:url(../fonts/ibm-plex-sans-latin-600.woff2) format("woff2")}}'
            f'text{{font-family:{FONT}}}</style>'
            f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>')
        self.text(80, 104, title, 46, w=600)
        self.text(80, 152, sub, 26, fill=th["soft"])
        self.text(80, H - 46, note, 21, fill=th["soft"])
        self.text(W - 80, H - 46, "CC BY 4.0 · taza.ae", 21, fill=th["soft"], a="end")
        self.line(80, H - 88, W - 80, H - 88, th["grid"], 2)

    def text(self, x, y, s, size, fill=None, w=400, a="start"):
        self.p.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{w}" '
                      f'fill="{fill or self.th["ink"]}" text-anchor="{a}">{esc(s)}</text>')

    def line(self, x1, y1, x2, y2, c, sw=2, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.p.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{sw}"{d}/>')

    def rect(self, x, y, w, h, c, o=1):
        self.p.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" opacity="{o}"/>')

    def bar_h(self, x, y, w, h, c, r=8):
        """A bar that grows to the right: square at the baseline, rounded at the end."""
        r = min(r, w / 2, h / 2)
        self.p.append(f'<path d="M{x:.1f} {y:.1f}h{w - r:.1f}a{r} {r} 0 0 1 {r} {r}v{h - 2 * r:.1f}a{r} {r} 0 0 1 -{r} {r}h-{w - r:.1f}z" fill="{c}"/>')

    def bar_v(self, x, y0, w, h, c, r=8):
        """A column that grows up from y0."""
        r = min(r, w / 2, h / 2)
        self.p.append(f'<path d="M{x:.1f} {y0:.1f}v-{h - r:.1f}a{r} {r} 0 0 1 {r} -{r}h{w - 2 * r:.1f}a{r} {r} 0 0 1 {r} {r}v{h - r:.1f}z" fill="{c}"/>')

    def path(self, pts, c, sw=4, fill="none", o=1):
        d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        self.p.append(f'<path d="{d}{"z" if fill != "none" else ""}" fill="{fill}" stroke="{c if fill == "none" else "none"}" '
                      f'stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" opacity="{o}"/>')

    def dot(self, x, y, c, r=9):
        self.p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="{self.th["bg"]}" stroke-width="4"/>')

    def key(self, x, y, c, s):
        self.p.append(f'<rect x="{x}" y="{y - 17}" width="20" height="20" rx="4" fill="{c}"/>')
        self.text(x + 30, y, s, 23, fill=self.th["soft"])

    def done(self):
        return "".join(self.p) + "</svg>\n"


def land_added(th):
    s = Svg(th, "The coast Dubai built: new land since 1984",
            f'Land area seaward of the 1984 shoreline, km². {t("coast.share_2003_2010")}% of it arrived between 2003 and 2010.',
            CREDIT)
    x0, x1, y0, y1 = 150, 1290, 800, 240
    lo, hi = -5, 90
    fx = lambda y: x0 + (y - 1984) / (2026 - 1984) * (x1 - x0)
    fy = lambda k: y0 - (k - lo) / (hi - lo) * (y0 - y1)
    s.rect(fx(2002), y1, fx(2010) - fx(2002), y0 - y1, th["band"])
    s.text((fx(2002) + fx(2010)) / 2, y1 + 38, "2003–2010", 23, fill=th["soft"], a="middle")
    for k in (0, 20, 40, 60, 80):
        s.line(x0, fy(k), x1, fy(k), th["grid"], 2 if k else 3)
        s.text(x0 - 18, fy(k) + 8, k, 22, fill=th["soft"], a="end")
    for y in (1984, 1990, 2000, 2010, 2020, 2026):
        s.text(fx(y), y0 + 40, y, 22, fill=th["soft"], a="middle")
    years, land = STORY["years"], STORY["added"]["all"]
    pts = [(fx(y), fy(k)) for y, k in zip(years, land)]
    s.path(pts + [(fx(years[-1]), fy(0)), (fx(years[0]), fy(0))], th["a"], fill=th["a"], o=0.10)
    s.path(pts, th["a"])
    s2 = sorted((int(y), k) for y, k in STORY["added_s2"]["all"].items())
    s.path([(fx(y), fy(k)) for y, k in s2], th["b"])
    i10 = years.index(2010)
    s.dot(fx(2010), fy(land[i10]), th["a"])
    s.text(fx(2010) - 20, fy(land[i10]) - 22, f'{t("coast.added_2010")} km² by 2010', 24, w=600, a="end")
    s.dot(fx(2026), fy(land[-1]), th["a"])
    s.text(fx(2026) + 24, fy(land[-1]) + 2, f'{t("coast.added_landsat")} km²', 30, w=600)
    s.text(fx(2026) + 24, fy(land[-1]) + 34, "Landsat, 30 m pixels", 22, fill=th["soft"])
    s.dot(fx(2026), fy(s2[-1][1]), th["b"])
    s.text(fx(2026) + 24, fy(s2[-1][1]) + 30, f'{t("coast.added_s2")} km²', 30, w=600)
    s.text(fx(2026) + 24, fy(s2[-1][1]) + 62, "Sentinel-2, 10 m pixels", 22, fill=th["soft"])
    s.text(fx(1993), fy(0) - 26, "1984–2002: the shore barely moves", 23, fill=th["soft"], a="middle")
    return s.done()


def palm_sizes(th):
    s = Svg(th, "How big is Palm Jumeirah? Five honest answers",
            "Area in km². The answer depends on who measures, with what, and whether the water inside counts.",
            "Source: Taza (taza.ae), from Sentinel-2 and Landsat; official figures as published by Nakheel and Royal IHC")
    rows = [
        ("Developer's figure", "Nakheel, land area", v("palm.official"), t("palm.official"), "b"),
        ("Dredging contractor's figure", "Royal IHC, new land reclaimed", v("palm.dredger"), t("palm.dredger"), "b"),
        ("Satellite, 10 m pixels", f'Sentinel-2, give or take {t("palm.s2_error")}', v("palm.s2"), t("palm.s2"), "a"),
        ("Satellite, 30 m pixels", "Landsat, coarser, so the edge is fatter", v("palm.landsat"), t("palm.landsat"), "a"),
        ("Whole footprint", "the outline with the water inside the crescent", v("palm.footprint"), t("palm.footprint"), "a"),
    ]
    s.key(80, 222, th["b"], "published by the builders")
    s.key(430, 222, th["a"], "measured from space")
    x0, x1, top, step = 620, 1420, 290, 112
    fx = lambda k: x0 + k / 20 * (x1 - x0)
    for k in (0, 5, 10, 15, 20):
        s.line(fx(k), top - 20, fx(k), top + step * 5 - 30, th["grid"], 2 if k else 3)
        s.text(fx(k), top + step * 5 + 6, k, 22, fill=th["soft"], a="middle")
    for i, (name, who, val, txt, c) in enumerate(rows):
        y = top + i * step
        s.text(x0 - 28, y + 22, name, 26, w=600, a="end")
        s.text(x0 - 28, y + 54, who, 21, fill=th["soft"], a="end")
        s.bar_h(x0, y + 6, fx(val) - x0, 44, th[c])
        s.text(fx(val) + 16, y + 38, txt, 28, w=600)
    return s.done()


def roofs_and_green(th):
    s = Svg(th, "Inland, the bigger change: roofs and green",
            f'Dubai, km². Built-up surface grew {t("built.times")} times from 1990 to 2020; dry-season green grew {t("green.times")} times.',
            "Source: Taza (taza.ae), from Landsat; built-up surface: Global Human Settlement Layer (JRC). * modelled figure")
    y0, y1, hi = 800, 300, 250
    fy = lambda k: y0 - k / hi * (y0 - y1)
    # left: built-up surface
    ax0, ax1 = 150, 760
    s.text(ax0, 240, "Built-up surface", 28, w=600)
    for k in (0, 50, 100, 150, 200, 250):
        s.line(ax0, fy(k), ax1, fy(k), th["grid"], 2 if k else 3)
        s.text(ax0 - 18, fy(k) + 8, k, 22, fill=th["soft"], a="end")
    for i, key in enumerate(("built.1990", "built.2000", "built.2020")):
        cx = ax0 + (i + 0.5) * (ax1 - ax0) / 3
        s.bar_v(cx - 24, y0, 48, y0 - fy(v(key)), th["b"])
        s.text(cx, fy(v(key)) - 16, t(key), 28, w=600, a="middle")
        s.text(cx, y0 + 40, key.split(".")[1] + ("*" if key.endswith("2020") else ""), 22, fill=th["soft"], a="middle")
    # right: green
    bx0, bx1 = 940, 1500
    s.text(bx0, 240, "Green in the dry season", 28, w=600)
    fx = lambda y: bx0 + (y - 1984) / (2026 - 1984) * (bx1 - bx0)
    for k in (0, 50, 100, 150, 200, 250):
        s.line(bx0, fy(k), bx1, fy(k), th["grid"], 2 if k else 3)
        s.text(bx0 - 18, fy(k) + 8, k, 22, fill=th["soft"], a="end")
    for y in (1984, 2000, 2010, 2026):
        s.text(fx(y), y0 + 40, y, 22, fill=th["soft"], a="middle")
    pts = [(fx(y), fy(a + b)) for y, a, b in STORY["green"]]
    s.path(pts + [(fx(2026), fy(0)), (fx(1984), fy(0))], th["a"], fill=th["a"], o=0.10)
    s.path(pts, th["a"])
    s.dot(fx(1988), fy(v("green.early")), th["a"])
    s.text(fx(1988), fy(v("green.early")) - 24, t("green.early"), 28, w=600, a="middle")
    s.text(fx(1988), fy(v("green.early")) - 58, "1987–89 mean", 21, fill=th["soft"], a="middle")
    s.dot(fx(2022), fy(v("green.late")), th["a"])
    s.text(fx(2022) - 22, fy(v("green.late")) - 16, t("green.late"), 28, w=600, a="end")
    s.text(fx(2022) - 22, fy(v("green.late")) - 50, "2021–23 mean", 21, fill=th["soft"], a="end")
    return s.done()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, make in (("land-added", land_added), ("palm-sizes", palm_sizes), ("roofs-and-green", roofs_and_green)):
        for mode, th in THEMES.items():
            p = OUT / f"{name}-{mode}.svg"
            svg = make(th)
            if not p.exists() or p.read_text() != svg:
                p.write_text(svg)
            print("chart", p.relative_to(ROOT), f"{len(svg) // 1024} KB")


if __name__ == "__main__":
    main()
