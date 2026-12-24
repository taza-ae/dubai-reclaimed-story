# Method

The full method, written for readers, is the page [docs/method/](https://taza-ae.github.io/dubai-reclaimed-story/method/)
(source: `src/method.html`). In short:

1. **Sources are pinned.** `scripts/fetch_sources.py` reads files from four public Taza repositories at fixed commits
   and checks each by SHA-256 ([SOURCES.md](SOURCES.md)).
2. **Figures are computed, not typed.** `scripts/figures.py` works out 106 figures from those files and writes
   `data/figures.json`, `data/figures.csv` and [FIGURES.md](FIGURES.md). The page templates in `src/` hold only
   placeholders such as `{{coast.added_landsat}}`; `scripts/build.py` fills them and stops on an unknown one.
3. **Two satellites, both shown.** Landsat (30 m, since 1984) reads 80 km² of new land for the whole coast in
   2026; Sentinel-2 (10 m, since 2017) reads 68 km². Mixed sand-and-water pixels count as land more often
   when pixels are coarse. Totals are given as a range; comparisons across years use Landsat. The gap was between 6 and 16 km² over the years.
4. **Official and satellite sizes side by side.** Palm Jumeirah: 5.6 km² stated by the developer,
   7 km² by Royal IHC, the maker of the dredging ships, 7.8 ± 0.6 km² on Sentinel-2, 9.3 km² on Landsat, 19 km² with the
   water inside the crescent. They count different things.
5. **The picture.** `scripts/coast_vectors.py` turns the 10 m grid of the coastline explorer into outlines per year
   (7 m tolerance). The picture is for looking: its own total is 70 km²; numbers come from the tables.
6. **Film, stills and chart PNGs** are screenshots of the page's own drawing code (`scripts/render.mjs`), so the film
   and the page cannot show different shapes.

## Limits

- Dry ground seen from above, not plots or ownership. Beaches, breakwater rock and bridges count as land.
- One yearly step is weak evidence. Before 2002 the whole-coast figure stays within 2 km² of its 1984 line; later tide,
  haze and wet sand lower it by up to 4 km² from one year to the next (2011) while the land stays. 1985 has no clear
  picture.
- "First seen" is the first year a patch stays dry; dredging starts earlier, under water.
- Zones are boxes around projects and do not add up to the whole coast.
- The 2020 built-up figure is a model value of the Global Human Settlement Layer, not an observation.
