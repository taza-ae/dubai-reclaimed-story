#!/usr/bin/env python3
"""Turn the packed coast picture of taza-demos into small vector shapes the story can draw at any size.

Input (sources/taza-demos/demos/coastline/data): coast.bin and coast.json, one picture of the Dubai coast in
which every 10 m pixel says what it was in 1984 (sea or land) and the year or two in which it changed. It was
made from the yearly sea masks of dubai-coastline; how is described in METHOD.md.

Output (docs/data/coast.json): the land of 1984 as rings, and for every year the patches that became land
("gain") or sea ("loss") that year. Drawing 1984 and then every year's patches in order gives the coast of any
year. Coordinates are metres east and south of the picture's top-left corner (UTM zone 40N), rounded to 2 m.

The shapes are for looking. Every number in the story comes from the tables, through scripts/figures.py.

    python scripts/coast_vectors.py
"""
import gzip, json, os
import numpy as np
from rasterio import features
from shapely.geometry import shape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "sources", "taza-demos", "demos", "coastline", "data")
OUT = os.path.join(ROOT, "docs", "data", "coast.json")
TOL = 7.0     # metres, Douglas-Peucker; a 10 m pixel staircase becomes a straight edge
MIN_M2 = 2500  # patches under a quarter of a hectare are left out of the drawing
Q = 2          # metres per stored unit


def load():
    m = json.load(open(os.path.join(SRC, "coast.json")))
    t = np.frombuffer(gzip.decompress(open(os.path.join(SRC, "coast.bin"), "rb").read()), "u1")
    t = t.reshape(m["layers"], m["tile"], m["tile"])
    T = m["tile"]
    code = np.zeros((m["rows"] * T, m["cols"] * T), "u1")
    for i, ix in enumerate(m["index"]):
        r, c = divmod(i, m["cols"])
        code[r * T:(r + 1) * T, c * T:(c + 1) * T] = (-1 - ix) if ix < 0 else t[ix]
    code = code[:m["height"], :m["width"]]
    tab = np.array(m["table"]).reshape(-1, 3)
    return m, tab[:, 0][code].astype(bool), tab[:, 1][code], tab[:, 2][code]


def land_in(year, start, y1, y2):
    s = start.copy()
    s ^= (y1 > 0) & (y1 <= year)
    s ^= (y2 > 0) & (y2 <= year)
    return s


def rings(mask, res, min_m2=MIN_M2):
    """Outlines of a mask as flat lists of integers: first point, then steps, in units of Q metres."""
    out = []
    for geom, _ in features.shapes(mask.astype("u1"), mask=mask, connectivity=4):
        g = shape(geom)
        if g.area * res * res < min_m2:
            continue
        g = g.simplify(TOL / res, preserve_topology=True)
        for ring in [g.exterior] + list(g.interiors):
            xy = np.rint(np.asarray(ring.coords)[:-1] * res / Q).astype(int)
            keep = np.ones(len(xy), bool)
            keep[1:] = np.any(xy[1:] != xy[:-1], 1)
            xy = xy[keep]
            if len(xy) < 3:
                continue
            d = np.diff(xy, axis=0)
            out.append([int(xy[0, 0]), int(xy[0, 1])] + d.ravel().tolist())
    return out


def main():
    m, start, y1, y2 = load()
    res = m["res"]
    years = m["years"]
    gain, loss, km2 = {}, {}, {}
    for y in years[1:]:
        hit1, hit2 = y1 == y, y2 == y
        g = (hit1 & ~start) | (hit2 & start)
        l = (hit1 & start) | (hit2 & ~start)
        if g.any():
            gain[y] = rings(g, res)
        if l.any():
            loss[y] = rings(l, res)
    for y in years:
        km2[y] = round(float(land_in(y, start, y1, y2).sum()) * res * res / 1e6, 2)
    doc = {
        "about": "Dubai coast 1984-2026 as shapes for drawing. Source: Taza (https://taza.ae), dubai-reclaimed-story; "
                 "made from dubai-coastline. Numbers: use dubai-coastline's land_added.csv, not these shapes.",
        "crs": "EPSG:32640", "x0": m["x0"], "y0": m["y0"], "unit_m": Q,
        "width_m": m["width"] * res, "height_m": m["height"] * res,
        "years": years, "land_1984": rings(start, res, 10000), "gain": gain, "loss": loss,
        "picture_land_km2": km2, "zones": m["zones"],
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(doc, f, separators=(",", ":"))
    n = sum(len(r) // 2 for r in doc["land_1984"]) + sum(len(r) // 2 for d in (gain, loss) for v in d.values() for r in v)
    print("points", n, "bytes", os.path.getsize(OUT), "gzip", len(gzip.compress(open(OUT, "rb").read(), 9)))


if __name__ == "__main__":
    main()
