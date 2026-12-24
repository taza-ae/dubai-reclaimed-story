# Sources

The story adds no data of its own. It reads files from four public repositories of Taza, each pinned to one commit,
and checks every file by its SHA-256 before use (`sources/LOCK.json`, `python3 scripts/fetch_sources.py`).

| Repository | Commit | What the story takes | Licence |
|---|---|---|---|
| [dubai-coastline](https://github.com/taza-ae/dubai-coastline) | `5578335789` | New land per year for the whole coast and eleven zones (`land_added.csv`), the list of satellite pictures (`scenes.csv`), zone boxes, two shorelines | CC BY 4.0 |
| [dubai-islands](https://github.com/taza-ae/dubai-islands) | `81e9e6ef8b` | Each island's first year, sizes by two satellites, stated size and its source (`data/islands.csv`), piece counts, rise by year | CC BY 4.0 |
| [dubai-from-space](https://github.com/taza-ae/dubai-from-space) | `b7e9a53c02` | Green area per dry season, built-up surface per epoch, threshold test, six true-colour pictures and two green overlays | CC BY 4.0 |
| [taza-demos](https://github.com/taza-ae/taza-demos) | `7317677fff` | The coast grid of the coastline explorer (`demos/coastline/data/coast.bin`, `coast.json`), used only to draw the picture | CC BY 4.0 |

## What those repositories are made from

| Original source | Used for | Terms | Credit |
|---|---|---|---|
| Landsat 5, 7, 8, 9 Collection 2, U.S. Geological Survey | Shoreline of every year, green area, true-colour pictures | Public domain, no restrictions | Landsat imagery courtesy of the U.S. Geological Survey |
| Sentinel-2, Copernicus programme of the European Union | Present shape and size of the islands, from 2017 | Free, full and open access (Regulation (EU) No 1159/2013) | Contains modified Copernicus Sentinel data (2017–2026) |
| Global Human Settlement Layer, GHS-BUILT-S R2023A, European Commission, Joint Research Centre | Built-up surface per epoch | CC BY 4.0 under the Commission's reuse decision 2011/833/EU | GHSL, European Commission, Joint Research Centre |
| Published sizes of the islands (developer and contractor statements) | Shown beside the satellite sizes | Facts quoted with their source in `dubai-islands/data/sources.csv` | As listed there |
| IBM Plex Sans | Typeface of the page | SIL Open Font License 1.1 | Copyright IBM Corp. |

No register data, no personal data, no figures about homes, prices or rents are used anywhere in this repository.

## Pinned files

| File | Commit | Bytes | SHA-256 |
|---|---|---:|---|
| `dubai-coastline/coastline/1984.geojson` | `5578335789` | 51,824 | `bdf5296d11cbc0b4…` |
| `dubai-coastline/coastline/2026.geojson` | `5578335789` | 898,949 | `a9e93a1259989c01…` |
| `dubai-coastline/land_added.csv` | `5578335789` | 26,186 | `e1235831c69eb60c…` |
| `dubai-coastline/scenes.csv` | `5578335789` | 95,548 | `861c3ce60438a157…` |
| `dubai-coastline/zones.geojson` | `5578335789` | 6,792 | `e0aeec5c5f3caf74…` |
| `dubai-from-space/data/built_by_epoch.csv` | `b7e9a53c02` | 699 | `86b56e347094214c…` |
| `dubai-from-space/data/green_by_year.csv` | `b7e9a53c02` | 3,538 | `a7694d354e7b738c…` |
| `dubai-from-space/data/threshold_sensitivity.csv` | `b7e9a53c02` | 1,884 | `d2227713ce4b1252…` |
| `dubai-from-space/docs/green/1984.png` | `b7e9a53c02` | 5,785 | `b7cc9a3ffa531d55…` |
| `dubai-from-space/docs/green/2026.png` | `b7e9a53c02` | 60,675 | `e14518bf2692220b…` |
| `dubai-from-space/docs/years/1984.webp` | `b7e9a53c02` | 41,066 | `3f521a4732a02025…` |
| `dubai-from-space/docs/years/1990.webp` | `b7e9a53c02` | 53,924 | `7805cdb6e5b1667c…` |
| `dubai-from-space/docs/years/2000.webp` | `b7e9a53c02` | 62,390 | `da3418b3743860ba…` |
| `dubai-from-space/docs/years/2010.webp` | `b7e9a53c02` | 106,236 | `8ecf2940ff3202d9…` |
| `dubai-from-space/docs/years/2020.webp` | `b7e9a53c02` | 159,642 | `55d1408d35e0ac8e…` |
| `dubai-from-space/docs/years/2026.webp` | `b7e9a53c02` | 170,046 | `9a9f71ab9461048a…` |
| `dubai-islands/data/counts.csv` | `81e9e6ef8b` | 2,096 | `355131f088066279…` |
| `dubai-islands/data/islands.csv` | `81e9e6ef8b` | 11,276 | `9b2ecfe4147d361a…` |
| `dubai-islands/data/not_measured.csv` | `81e9e6ef8b` | 760 | `93883565b908720d…` |
| `dubai-islands/data/rise.csv` | `81e9e6ef8b` | 32,921 | `ef4755408eec05b5…` |
| `taza-demos/demos/coastline/data/coast.bin` | `7317677fff` | 196,708 | `b2839e1284263623…` |
| `taza-demos/demos/coastline/data/coast.json` | `7317677fff` | 7,366 | `2a4f1438d49e49d5…` |

Which figure comes from which file: [FIGURES.md](FIGURES.md).
