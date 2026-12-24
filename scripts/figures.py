#!/usr/bin/env python3
"""Every number the story shows, worked out again from the source tables.

    python scripts/figures.py     # writes data/figures.json, data/figures.csv, FIGURES.md, docs/data/story.json

Each figure has a key, a value, the text shown on the page, the source file and the rule that gives it.
The page (src/*.html) holds only keys such as {{coast.added_landsat}}; scripts/build.py puts the text in.
Standard library only, so the tests can run it anywhere.
"""
import csv, json, os
from decimal import Decimal, ROUND_HALF_UP

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "sources")
FIG = {}


def rows(path):
    with open(os.path.join(SRC, path), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def put(key, value, text, source, how, unit="km²"):
    assert key not in FIG, key
    FIG[key] = {"value": value, "text": text, "unit": unit, "source": source, "how": how}


def n(x, d=1):
    """Number as text: fixed decimals, halves rounded up, a real minus sign, a comma in thousands."""
    q = Decimal(str(round(abs(x), 6))).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    return ("−" if x < 0 and q != 0 else "") + f"{q:,}"


def main():
    # ---------------------------------------------------------------- coast: dubai-coastline/land_added.csv
    C = "dubai-coastline/land_added.csv"
    land = rows(C)
    added = {(r["zone"], int(r["year"]), r["source"]): float(r["land_added_km2"]) for r in land}
    years = sorted({int(r["year"]) for r in land})
    L = lambda zone, year: added[(zone, year, "Landsat")]
    S = lambda zone, year: added[(zone, year, "Sentinel-2")]
    last = years[-1]

    put("coast.first_year", years[0], str(years[0]), C, "first year in the table", "year")
    put("coast.last_year", last, str(last), C, "last year in the table", "year")
    put("coast.years", len(years), str(len(years)), C, "years with a shoreline (1985 has no clear picture)", "years")
    put("coast.added_landsat", L("all", last), n(L("all", last), 0), C, f"zone all, Landsat, {last}, land_added_km2")
    put("coast.added_s2", S("all", last), n(S("all", last), 0), C, f"zone all, Sentinel-2, {last}, land_added_km2")
    quiet = [L("all", y) for y in years if 1986 <= y <= 2001]
    put("coast.quiet_low", min(quiet), n(min(quiet)), C, "zone all, Landsat, lowest land_added_km2 in 1986-2001")
    put("coast.quiet_high", max(quiet), n(max(quiet)), C, "zone all, Landsat, highest land_added_km2 in 1986-2001")
    put("coast.quiet_span", max(abs(min(quiet)), abs(max(quiet))), n(max(abs(min(quiet)), abs(max(quiet))), 0), C,
        "largest distance from zero of the whole-coast Landsat figure in 1986-2001, rounded up to a whole km² in the text")
    put("coast.added_2002", L("all", 2002), n(L("all", 2002)), C, "zone all, Landsat, 2002")
    put("coast.added_2010", L("all", 2010), n(L("all", 2010), 0), C, "zone all, Landsat, 2010")
    share = (L("all", 2010) - L("all", 2002)) / L("all", last) * 100
    put("coast.share_2003_2010", share, n(share, 0), C,
        f"(Landsat 2010 minus Landsat 2002) / Landsat {last}, whole coast", "%")
    steps = {y: L("all", y) - L("all", years[i - 1]) for i, y in enumerate(years) if i}
    top = max(steps, key=steps.get)
    put("coast.top_year", top, str(top), C, "year with the largest rise of the whole-coast Landsat figure over the year before", "year")
    put("coast.top_year_added", steps[top], n(steps[top]), C, f"Landsat {top} minus Landsat {top - 1}, whole coast")
    half = next(y for y in years if L("all", y) >= L("all", last) / 2)
    put("coast.half_year", half, str(half), C, f"first year the whole-coast Landsat figure reached half of its {last} value", "year")
    big4 = ["palm-jebel-ali", "dubai-islands", "palm-jumeirah", "the-world"]
    s4 = sum(L(z, last) for z in big4)
    put("coast.big4", s4, n(s4, 0), C, f"Palm Jebel Ali + Dubai Islands + Palm Jumeirah + The World, Landsat, {last}")
    put("coast.big4_share", s4 / L("all", last) * 100, n(s4 / L("all", last) * 100, 0), C,
        f"the four largest projects / whole coast, Landsat, {last}", "%")
    put("coast.sensor_gap", L("all", last) - S("all", last), n(L("all", last) - S("all", last), 0), C,
        f"Landsat minus Sentinel-2, whole coast, {last}")
    gaps = [L("all", y) - S("all", y) for y in years if ("all", y, "Sentinel-2") in added]
    put("coast.sensor_gap_low", min(gaps), n(min(gaps), 0), C, "Landsat minus Sentinel-2, whole coast, smallest gap of the years both have")
    put("coast.sensor_gap_high", max(gaps), n(max(gaps), 0), C, "Landsat minus Sentinel-2, whole coast, largest gap of the years both have")
    fall = min(steps, key=steps.get)
    put("coast.drop_max", -steps[fall], n(-steps[fall], 0), C,
        "largest fall of the whole-coast Landsat figure from one year to the next, rounded to a whole km² in the text")
    put("coast.drop_year", fall, str(fall), C, "year of that fall", "year")
    s_first = min(y for y in years if ("all", y, "Sentinel-2") in added)
    put("coast.s2_first", s_first, str(s_first), C, "first year with a Sentinel-2 figure", "year")
    switch = L("all", s_first - 1) - S("all", s_first)
    put("coast.switch_drop", switch, n(switch, 0), C,
        f"Landsat {s_first - 1} minus Sentinel-2 {s_first}, whole coast: the false fall of a series that changes satellite")
    put("canal.landsat", L("creek-extension-and-canal", last), n(L("creek-extension-and-canal", last)), C,
        f"zone creek-extension-and-canal, Landsat, {last}")
    put("canal.s2", S("creek-extension-and-canal", last), n(S("creek-extension-and-canal", last)), C,
        f"zone creek-extension-and-canal, Sentinel-2, {last}")

    with open(os.path.join(SRC, "dubai-coastline/zones.geojson"), encoding="utf-8") as fh:
        zone_file = json.load(fh)
    names = {r["properties"]["zone"]: r["properties"]["name"]
             for r in zone_file["features"]}
    zones = sorted(names, key=lambda z: -L(z, last))
    words = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen".split()
    put("coast.zones", len(zones), words[len(zones)], "dubai-coastline/zones.geojson", "zones in the file", "zones")
    for z in zones:
        put(f"zone.{z}.landsat", L(z, last), n(L(z, last)), C, f"zone {z}, Landsat, {last}")
        put(f"zone.{z}.s2", S(z, last), n(S(z, last)), C, f"zone {z}, Sentinel-2, {last}")

    SC = "dubai-coastline/scenes.csv"
    scenes = rows(SC)
    used = [r for r in scenes if "skipped" not in (r.get("note") or "")]
    put("scenes.all", len(scenes), n(len(scenes), 0), SC, "rows in the table", "scenes")
    put("scenes.used", len(used), n(len(used), 0), SC, "rows not marked skipped", "scenes")

    # ---------------------------------------------------------------- islands: dubai-islands/data
    I = "dubai-islands/data/islands.csv"
    isl = {r["id"]: r for r in rows(I)}
    f = lambda i, col: float(isl[i][col])
    off = lambda i, k=0: float(isl[i]["area_official_km2"].split(";")[k])
    put("islands.rows", len(isl), str(len(isl)), I, "rows in the table", "areas")
    tot = sum(float(r["area_km2"]) for r in isl.values())
    put("islands.total_s2", tot, n(tot, 0), I, "sum of area_km2 (Sentinel-2, 10 m)")

    pj = "palm-jumeirah"
    put("palm.official", off(pj), n(off(pj)), I, "palm-jumeirah, area_official_km2, first figure (Nakheel, 560 hectares)")
    put("palm.official_ha", off(pj) * 100, n(off(pj) * 100, 0), I, "the same in hectares", "ha")
    put("palm.dredger", off(pj, 1), n(off(pj, 1), 0), I, "palm-jumeirah, area_official_km2, second figure (Royal IHC, maker of the dredging ships, 700 hectares)")
    put("palm.s2", f(pj, "area_km2"), n(f(pj, "area_km2")), I, "palm-jumeirah, area_km2 (Sentinel-2, 10 m)")
    put("palm.s2_error", f(pj, "area_error_km2"), n(f(pj, "area_error_km2")), I, "palm-jumeirah, area_error_km2 (half a pixel along the outline)")
    put("palm.landsat", f(pj, "area_landsat_km2"), n(f(pj, "area_landsat_km2")), I, "palm-jumeirah, area_landsat_km2 (Landsat, 30 m)")
    put("palm.sensor_gap", f(pj, "area_landsat_km2") - f(pj, "area_km2"), n(f(pj, "area_landsat_km2") - f(pj, "area_km2")), I,
        "palm-jumeirah, area_landsat_km2 minus area_km2")
    put("palm.footprint", f(pj, "footprint_km2"), n(f(pj, "footprint_km2"), 0), I, "palm-jumeirah, footprint_km2 (hull, water inside the crescent included)")
    put("palm.over_official_pct", (f(pj, "area_km2") / off(pj) - 1) * 100, n((f(pj, "area_km2") / off(pj) - 1) * 100, 0), I,
        "area_km2 / official figure - 1", "%")
    put("palm.first_seen", int(isl[pj]["first_year_seen"]), isl[pj]["first_year_seen"], I, "palm-jumeirah, first_year_seen", "year")
    put("palm.mostly_there", int(isl[pj]["mostly_there_year"]), isl[pj]["mostly_there_year"], I, "palm-jumeirah, mostly_there_year", "year")
    put("palm.start_reported", int(isl[pj]["reclamation_start_reported"]), isl[pj]["reclamation_start_reported"], I,
        "palm-jumeirah, reclamation_start_reported", "year")
    put("palm.coast_s2", S(pj, last), n(S(pj, last)), C, f"zone palm-jumeirah, Sentinel-2, {last} (the zone, not the outline)")
    put("palm.coast_landsat", L(pj, last), n(L(pj, last)), C, f"zone palm-jumeirah, Landsat, {last}")

    pa = "palm-jebel-ali"
    put("pja.landsat", L(pa, last), n(L(pa, last)), C, f"zone palm-jebel-ali, Landsat, {last}")
    put("pja.s2", S(pa, last), n(S(pa, last)), C, f"zone palm-jebel-ali, Sentinel-2, {last}")
    put("pja.official", off(pa), n(off(pa)), I, "palm-jebel-ali, area_official_km2 (Nakheel, 2023 relaunch)")
    put("pja.footprint", f(pa, "footprint_km2"), n(f(pa, "footprint_km2"), 0), I, "palm-jebel-ali, footprint_km2")
    put("pja.first_seen", int(isl[pa]["first_year_seen"]), isl[pa]["first_year_seen"], I, "palm-jebel-ali, first_year_seen", "year")
    put("pja.added_2010", L(pa, 2010), n(L(pa, 2010)), C, "zone palm-jebel-ali, Landsat, 2010")
    put("pja.added_2022", L(pa, 2022), n(L(pa, 2022)), C, "zone palm-jebel-ali, Landsat, 2022")
    put("pja.change_2010_2022", L(pa, 2022) - L(pa, 2010), n(L(pa, 2022) - L(pa, 2010)), C,
        "zone palm-jebel-ali, Landsat 2022 minus Landsat 2010")
    put("pja.times_palm", S(pa, last) / S(pj, last), n(S(pa, last) / S(pj, last)), C,
        f"Palm Jebel Ali / Palm Jumeirah, Sentinel-2 zones, {last}", "times")
    put("pja.times_palm_landsat", L(pa, last) / L(pj, last), n(L(pa, last) / L(pj, last)), C,
        f"Palm Jebel Ali / Palm Jumeirah, Landsat zones, {last}", "times")
    put("pja.paused", int(isl[pa]["reclamation_end_reported"]), isl[pa]["reclamation_end_reported"], I,
        "palm-jebel-ali, reclamation_end_reported (field: paused)", "year")
    put("pja.relaunched", int(isl[pa]["milestone"].split(": ")[1][:4]), isl[pa]["milestone"].split(": ")[1][:4], I,
        "palm-jebel-ali, milestone (relaunched)", "year")

    tw, di = "the-world", "dubai-islands"
    put("world.landsat", L(tw, last), n(L(tw, last)), C, f"zone the-world, Landsat, {last}")
    put("world.s2", f(tw, "area_km2"), n(f(tw, "area_km2")), I, "the-world, area_km2 (Sentinel-2)")
    put("world.s2_error", f(tw, "area_error_km2"), n(f(tw, "area_error_km2")), I, "the-world, area_error_km2")
    put("dubai_islands.landsat", L(di, last), n(L(di, last)), C, f"zone dubai-islands, Landsat, {last}")
    put("dubai_islands.s2", S(di, last), n(S(di, last)), C, f"zone dubai-islands, Sentinel-2, {last}")
    put("dubai_islands.official", off(di), n(off(di)), I, "dubai-islands, area_official_km2, first figure (Nakheel)")
    put("dubai_islands.added_2010", L(di, 2010), n(L(di, 2010)), C, "zone dubai-islands, Landsat, 2010")

    ni = "naia-island"
    put("naia.landsat", L(ni, last), n(L(ni, last)), C, f"zone naia-island, Landsat, {last}")
    put("naia.s2", S(ni, last), n(S(ni, last)), C, f"zone naia-island, Sentinel-2, {last}")
    put("naia.first_seen", int(isl[ni]["first_year_seen"]), isl[ni]["first_year_seen"], I, "naia-island, first_year_seen", "year")

    K = "dubai-islands/data/counts.csv"
    cnt = [r for r in rows(K) if r["year"] == str(last) and r["source"] == "Sentinel-2"
           and r["definition"].endswith("every link counts as land") and r["min_size_ha"] == "1"][0]
    put("world.sensor_gap", L(tw, last) - S(tw, last), n(L(tw, last) - S(tw, last)), C, f"zone the-world, Landsat minus Sentinel-2, {last}")
    put("coast.vs_roofs_1990", S("all", last), n(S("all", last), 0), C, "whole coast, Sentinel-2; set beside built.1990 in the text")
    put("pieces.all", int(cnt["count"]), cnt["count"], K, f"{last}, Sentinel-2, every link counts as land, pieces of 1 ha or more", "pieces")
    put("pieces.world", int(cnt["count_in_the_world"]), cnt["count_in_the_world"], K, "the same row, count_in_the_world", "pieces")

    # ---------------------------------------------------------------- inland: dubai-from-space/data
    G = "dubai-from-space/data/green_by_year.csv"
    green = {int(r["year"]): r for r in rows(G)}
    mean = lambda ys, col="green_km2": sum(float(green[y][col]) for y in ys) / len(ys)
    early, late = (1987, 1988, 1989), (2021, 2022, 2023)
    m3 = lambda y: float(green[y]["green_km2_3yr_mean"])
    put("green.early", m3(1988), n(m3(1988), 0), G, "green_km2_3yr_mean of 1988 (mean of 1987, 1988, 1989)")
    put("green.late", m3(2022), n(m3(2022), 0), G, "green_km2_3yr_mean of 2022 (mean of 2021, 2022, 2023)")
    put("green.times", mean(late) / mean(early), n(mean(late) / mean(early)), G,
        "mean green_km2 of 2021-2023 / mean green_km2 of 1987-1989", "times")
    put("green.share_early", mean(early, "green_share_of_land_pct"), n(mean(early, "green_share_of_land_pct")), G,
        "mean green_share_of_land_pct of 1987-1989", "%")
    put("green.share_late", mean(late, "green_share_of_land_pct"), n(mean(late, "green_share_of_land_pct")), G,
        "mean green_share_of_land_pct of 2021-2023", "%")
    peak = max(green, key=lambda y: float(green[y]["green_km2"]))
    put("green.peak_year", peak, str(peak), G, "year with the largest green_km2", "year")
    put("green.peak", float(green[peak]["green_km2"]), n(float(green[peak]["green_km2"]), 0), G, f"green_km2 in {peak}")
    T = "dubai-from-space/data/threshold_sensitivity.csv"
    th = {int(r["year"]): r for r in rows(T)}
    mult = [sum(float(th[y][c]) for y in late) / sum(float(th[y][c]) for y in early)
            for c in th[1987] if c.startswith("ndvi_gt_") and 0.15 <= float(c[8:12]) <= 0.35]
    put("green.times_low", min(mult), n(min(mult)), T, "lowest late/early multiple across NDVI thresholds 0.15 to 0.35", "times")
    put("green.times_high", max(mult), n(max(mult)), T, "highest late/early multiple across NDVI thresholds 0.15 to 0.35", "times")

    Bf = "dubai-from-space/data/built_by_epoch.csv"
    built = {int(r["epoch"]): r for r in rows(Bf)}
    b = lambda e: float(built[e]["built_km2"])
    for e in (1990, 2000, 2020):
        put(f"built.{e}", b(e), n(b(e), 0), Bf, f"built_km2, epoch {e} ({built[e]['kind']})")
    put("built.times", b(2020) / b(1990), n(b(2020) / b(1990)), Bf, "built_km2 2020 / 1990", "times")

    # ---------------------------------------------------------------- write
    # ---------------------------------------------------------------- the drawing (made by scripts/coast_vectors.py)
    cj = os.path.join(ROOT, "docs", "data", "coast.json")
    if os.path.exists(cj):
        with open(cj, encoding="utf-8") as fh:
            pl = json.load(fh)["picture_land_km2"]
        ys = sorted(pl, key=int)
        put("picture.added", pl[ys[-1]] - pl[ys[0]], n(pl[ys[-1]] - pl[ys[0]], 0),
            "taza-demos/demos/coastline/data/coast.bin", "land in the drawing, last year minus first (scripts/coast_vectors.py)")

    out = os.path.join(ROOT, "data")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "figures.json"), "w", encoding="utf-8") as fh:
        json.dump(FIG, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    with open(os.path.join(out, "figures.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["key", "value", "shown_as", "unit", "source_file", "rule"])
        for k, v in FIG.items():
            w.writerow([k, round(v["value"], 4), v["text"], v["unit"], v["source"], v["how"]])
    with open(os.path.join(ROOT, "FIGURES.md"), "w", encoding="utf-8") as fh:
        fh.write("# Every figure in the story\n\n"
                 "Made by `scripts/figures.py` from the files in `sources/` (pinned copies of the public Taza repositories, "
                 "see `SOURCES.md`). Do not edit by hand. The page shows the text in the third column; the tests check that "
                 "the page holds no number that is not in this table.\n\n"
                 "| Key | Value | Shown as | Source file | Rule |\n|---|---:|---:|---|---|\n")
        for k, v in FIG.items():
            fh.write(f"| `{k}` | {round(v['value'], 4)} | {v['text']} {v['unit']} | `{v['source']}` | {v['how']} |\n")

    # data the page draws: yearly series and the table of the largest pieces
    story = {
        "years": years,
        "added": {z: [L(z, y) for y in years] for z in ["all"] + zones},
        "added_s2": {z: {y: S(z, y) for y in years if (z, y, "Sentinel-2") in added} for z in ["all"] + zones},
        "zone_names": names,
        "green": [[y, float(r["green_in_city_km2"]), float(r["green_outside_city_km2"])] for y, r in sorted(green.items())],
        "built": [[e, b(e), built[e]["kind"]] for e in sorted(built)],
    }
    os.makedirs(os.path.join(ROOT, "docs", "data"), exist_ok=True)
    with open(os.path.join(ROOT, "docs", "data", "story.json"), "w", encoding="utf-8") as fh:
        json.dump(story, fh, separators=(",", ":"))
    print(len(FIG), "figures")
    return FIG


if __name__ == "__main__":
    main()
