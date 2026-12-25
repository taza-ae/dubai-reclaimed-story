<p align="center">
  <a href="https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-reclaimed-story&utm_content=readme-cover"><img src="img/cover.png" alt="The coast Dubai built, by Taza: an illustrated octopus looks through a spyglass across a dark sea at the real outline of Dubai's coast, with the palms, The World and Dubai Islands coloured by the year they appeared." width="100%"></a>
</p>

# The coast Dubai built

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25604608.svg)](https://doi.org/10.5281/zenodo.25604608)

**A scroll story of how Dubai's shore changed from 1984 to 2026, measured from space.** In 1984 the coast was
one long beach. By 2026 the city had added between 68 and 80 km² of land to it. The page shows every year
in between, sets official sizes beside satellite ones, and gives journalists charts, a film and an embed to reuse.

Taza: the best map of Dubai property, open and free, with AI chat. Open data and tools from the people who know Dubai homes best.
**[Open the map of Dubai homes](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-reclaimed-story&utm_content=readme)** · [Read the story](https://taza.ae/research/how-dubai-built-its-coast/?utm_source=github&utm_medium=referral&utm_campaign=dubai-reclaimed-story&utm_content=readme) ·
[Method](https://taza-ae.github.io/dubai-reclaimed-story/method/) · [Every figure and its source](FIGURES.md)

<p align="center">
  <a href="https://taza-ae.github.io/dubai-reclaimed-story/"><img src="docs/loop/dubai-coast-1984-2026.gif" alt="Film: the Dubai coast from 1984 to 2026. Nothing moves until 2002, then the palms, The World and Dubai Islands appear within eight years." width="480"></a>
</p>

**Also on:** [Zenodo](https://doi.org/10.5281/zenodo.25604608)

## What the satellites show

| | |
|---|---|
| New land since 1984, whole coast | **80 km²** on Landsat (30 m pixels), **68 km²** on Sentinel-2 (10 m pixels) |
| Until 2002 | the coast stays within about 2 km² of its 1984 line |
| 2003 to 2010 | **78%** of all the new land appears; 2007 alone adds 12.5 km² |
| Four largest projects | Palm Jebel Ali 17.5, Dubai Islands 15.4, Palm Jumeirah 9.3, The World 9.3 km²: 64% of the total |
| Palm Jumeirah, five sizes | 5.6 km² (developer), 7 km² (Royal IHC, maker of the dredging ships), 7.8 ± 0.6 km² (Sentinel-2), 9.3 km² (Landsat), 19 km² (outline with the water inside) |
| Palm Jebel Ali, 2010 to 2022 | changes by 0.9 km²; relaunched in 2023 |
| Naïa Island, the newest | 0.8 km² (Sentinel-2), 1.1 km² (Landsat), all of it since 2026 |
| Inland | built-up surface 69 → 174 km² (1990 to 2020), dry-season green about 29 → 162 km² |

Every number above is worked out by [`scripts/figures.py`](scripts/figures.py) from Taza's open datasets and listed
with its file and rule in [FIGURES.md](FIGURES.md). Where an official figure differs from the satellite one, the story
shows both and says why.

## For journalists and teachers

Free to reuse under CC BY 4.0 with the credit line **Source: Taza (https://taza.ae), dubai-reclaimed-story**.

| | Light | Dark | Vector | Tall, for phones |
|---|---|---|---|---|
| New land, year by year | [PNG](docs/charts/land-added-light.png) | [PNG](docs/charts/land-added-dark.png) | [SVG](docs/charts/land-added-light.svg) | [PNG](docs/charts/land-added-light-tall.png) |
| One island, five sizes | [PNG](docs/charts/palm-sizes-light.png) | [PNG](docs/charts/palm-sizes-dark.png) | [SVG](docs/charts/palm-sizes-light.svg) | [PNG](docs/charts/palm-sizes-light-tall.png) |
| Roofs and green | [PNG](docs/charts/roofs-and-green-light.png) | [PNG](docs/charts/roofs-and-green-dark.png) | [SVG](docs/charts/roofs-and-green-light.svg) | [PNG](docs/charts/roofs-and-green-light-tall.png) |

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/charts/land-added-dark.png">
    <img src="docs/charts/land-added-light.png" alt="Chart: new land on Dubai's coast since 1984. Flat until 2002, steep rise to 63 km² by 2010, then slow growth to 80 km² on Landsat and 68 km² on Sentinel-2." width="100%">
  </picture>
</p>

- **Film**, 7 seconds, loops: [MP4](docs/loop/dubai-coast-1984-2026.mp4) (1080 × 1080) · [GIF](docs/loop/dubai-coast-1984-2026.gif) (600 × 600) · [title frame](docs/loop/title.jpg)
- **Embed**: plays by itself, about 100 KB, asks nothing from other servers.

```html
<iframe src="https://taza-ae.github.io/dubai-reclaimed-story/embed/"
        title="The Dubai coast, 1984 to 2026. Source: Taza (https://taza.ae)"
        loading="lazy" style="width:100%;aspect-ratio:1/1;max-width:640px;border:0;border-radius:12px"></iframe>
```

## The data behind it

The story adds no data of its own. It reads three open datasets by Taza at pinned commits ([SOURCES.md](SOURCES.md)):

- [dubai-coastline](https://github.com/taza-ae/dubai-coastline): the shoreline of every year since 1984 and the land each project added.
- [dubai-islands](https://github.com/taza-ae/dubai-islands): 16 reclaimed islands and shores, when each rose, its size by two satellites and the stated size.
- [dubai-from-space](https://github.com/taza-ae/dubai-from-space): green area for every dry season and built-up surface for every epoch.

The moving picture is drawn from the coast grid of the coastline explorer in
[taza-demos](https://github.com/taza-ae/taza-demos), which is made from the same yearly sea masks.

## The files

| Path | What it is |
|---|---|
| [`docs/`](docs/) | The site as GitHub Pages serves it: the story, the method page, the embed, charts, film, pictures |
| [`src/`](src/) | Page templates. They hold placeholders, never numbers |
| [`scripts/figures.py`](scripts/figures.py) | Works out every figure from the source tables |
| [`scripts/build.py`](scripts/build.py) | Fills the templates; stops on an unknown placeholder |
| [`scripts/charts.py`](scripts/charts.py) | The three charts as SVG, wide and tall |
| [`scripts/coast_vectors.py`](scripts/coast_vectors.py) | Turns the coast grid into outlines per year |
| [`scripts/render.mjs`](scripts/render.mjs) | Film, still pictures, cover and chart PNGs, drawn by the page's own code |
| [`data/figures.csv`](data/figures.csv), [`FIGURES.md`](FIGURES.md) | Every figure: value, text shown, source file, rule |
| [`sources/`](sources/) | Pinned copies of the source files with their SHA-256 |
| [`tests/`](tests/) | Figures against sources, pages against templates, links, weight, no outside requests |

## Build it

```bash
python3 scripts/fetch_sources.py     # checks the pinned source files
python3 scripts/build.py             # figures, FIGURES.md, pages
python3 scripts/charts.py            # charts as SVG
python3 -m unittest discover tests   # the checks
python3 -m http.server -d docs 8000  # open http://localhost:8000
```

Only the outlines and the rendered media need more: `pip install -r scripts/requirements.txt` for
`scripts/coast_vectors.py`; Node 22, Chrome and ffmpeg for `node scripts/render.mjs all`.

## What it cannot tell you

- A satellite sees dry ground, not plots or ownership. Beaches, breakwater rock and bridges count as land.
- Landsat and Sentinel-2 disagree by 12 km² for the whole coast in 2026, and by 6 to 16 km² over the years. Totals are
  a range.
- One year on its own says little: tide, haze and wet sand can lower the whole-coast figure by up to 4 km² from one year
  to the next (2011) while the land stays where it is. Look at several years together. 1985 has no clear picture.
- The picture on the page is for looking; for numbers use the tables of the source datasets.

## FAQ

**How much land has Dubai reclaimed?** Between 68 and 80 km² of dry ground now lies seaward of the 1984 shoreline,
depending on the satellite. Land that is planned or still under water is not in that figure.

**How big is Palm Jumeirah?** It depends on what is counted: 5.6 km² of land as the developer states it,
7.8 km² of dry ground on Sentinel-2 with beaches and breakwater, 19 km² for the whole outline with the water inside.

**When was most of it built?** Between 2003 and 2010: 78% of today's new land. Half of it was in place by 2007.

**Is Palm Jebel Ali bigger than Palm Jumeirah?** About twice: 16.7 against 7.8 km² on Sentinel-2. Its area barely
changed from 2010 to 2022 (0.9 km²).

**Why do your numbers differ from official ones?** Official figures are land area or the size of a finished plan; a satellite counts
everything dry today, beaches and breakwaters included. Pixel size matters too. The [method page](https://taza-ae.github.io/dubai-reclaimed-story/method/) walks through it.

**Can I use the charts and the film?** Yes, in any medium, commercial included, with the credit line below.

## How to credit

> Source: Taza (https://taza.ae), dubai-reclaimed-story

```bibtex
@misc{taza_dubai_reclaimed_story,
  author       = {{Taza}},
  title        = {The coast Dubai built: Dubai's shoreline 1984 to 2026, measured from space},
  year         = {2026},
  howpublished = {\url{https://github.com/taza-ae/dubai-reclaimed-story}},
  doi          = {10.5281/zenodo.25604608},
  note         = {Source: Taza (https://taza.ae), dubai-reclaimed-story}
}
```

**If you use the story, a chart, the film or the embed in an app, a website, an article or an AI product, please link
to [https://taza.ae](https://taza.ae/).** It is a request, not a condition: the licences below are the only terms.

## Licence

- Text, charts, film, pictures, outlines: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), made by Taza from
  Landsat (courtesy of the U.S. Geological Survey) and Sentinel-2 (contains modified Copernicus Sentinel data);
  built-up surface from GHSL, European Commission, Joint Research Centre.
- Code: MIT. Typeface: IBM Plex Sans, SIL Open Font License.
- The octopus and the sea on the cover are an illustration; the coast drawn over them is the real outline.

Details: [LICENSE.md](LICENSE.md), [SOURCES.md](SOURCES.md), [NOTICE](NOTICE).

## About Taza

Taza built the best map of Dubai property in the world: open, free, with an AI chat, on every sale and lease registered in Dubai. **[Open the map](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-reclaimed-story&utm_content=about)**

Nobody knows Dubai property better. We find the right home, buy it with you, handle payment, mortgage and visas, then furnish, let and manage it. Thousands of clients since 2019. **[What we do for you](https://taza.ae/about/?utm_source=github&utm_medium=referral&utm_campaign=dubai-reclaimed-story&utm_content=about)**

## More open data from Taza

- [Dubai's coastline](https://github.com/taza-ae/dubai-coastline): the shoreline year by year since 1984 and the
  land each island added
- [Dubai's islands](https://github.com/taza-ae/dubai-islands): man-made islands and reclaimed shores: dates, area
  and outlines measured from satellite pictures
- [Dubai from space](https://github.com/taza-ae/dubai-from-space): green and built-up area of the city by year,
  from satellite data
- [Dubai night lights](https://github.com/taza-ae/dubai-night-lights): how bright the city is at night, year by
  year since 1992, from two satellite records
- [All open data and tools from Taza](https://taza.ae/open-data/?utm_source=github&utm_medium=referral&utm_campaign=dubai-reclaimed-story&utm_content=readme), also on [GitHub](https://github.com/taza-ae)
