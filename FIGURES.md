# Every figure in the story

Made by `scripts/figures.py` from the files in `sources/` (pinned copies of the public Taza repositories, see `SOURCES.md`). Do not edit by hand. The page shows the text in the third column; the tests check that the page holds no number that is not in this table.

| Key | Value | Shown as | Source file | Rule |
|---|---:|---:|---|---|
| `coast.first_year` | 1984 | 1984 year | `dubai-coastline/land_added.csv` | first year in the table |
| `coast.last_year` | 2026 | 2026 year | `dubai-coastline/land_added.csv` | last year in the table |
| `coast.years` | 42 | 42 years | `dubai-coastline/land_added.csv` | years with a shoreline (1985 has no clear picture) |
| `coast.added_landsat` | 80.03 | 80 km² | `dubai-coastline/land_added.csv` | zone all, Landsat, 2026, land_added_km2 |
| `coast.added_s2` | 67.97 | 68 km² | `dubai-coastline/land_added.csv` | zone all, Sentinel-2, 2026, land_added_km2 |
| `coast.quiet_low` | -1.78 | −1.8 km² | `dubai-coastline/land_added.csv` | zone all, Landsat, lowest land_added_km2 in 1986-2001 |
| `coast.quiet_high` | 0.42 | 0.4 km² | `dubai-coastline/land_added.csv` | zone all, Landsat, highest land_added_km2 in 1986-2001 |
| `coast.quiet_span` | 1.78 | 2 km² | `dubai-coastline/land_added.csv` | largest distance from zero of the whole-coast Landsat figure in 1986-2001, rounded up to a whole km² in the text |
| `coast.added_2002` | 0.01 | 0.0 km² | `dubai-coastline/land_added.csv` | zone all, Landsat, 2002 |
| `coast.added_2010` | 62.8 | 63 km² | `dubai-coastline/land_added.csv` | zone all, Landsat, 2010 |
| `coast.share_2003_2010` | 78.4581 | 78 % | `dubai-coastline/land_added.csv` | (Landsat 2010 minus Landsat 2002) / Landsat 2026, whole coast |
| `coast.top_year` | 2007 | 2007 year | `dubai-coastline/land_added.csv` | year with the largest rise of the whole-coast Landsat figure over the year before |
| `coast.top_year_added` | 12.51 | 12.5 km² | `dubai-coastline/land_added.csv` | Landsat 2007 minus Landsat 2006, whole coast |
| `coast.half_year` | 2007 | 2007 year | `dubai-coastline/land_added.csv` | first year the whole-coast Landsat figure reached half of its 2026 value |
| `coast.big4` | 51.43 | 51 km² | `dubai-coastline/land_added.csv` | Palm Jebel Ali + Dubai Islands + Palm Jumeirah + The World, Landsat, 2026 |
| `coast.big4_share` | 64.2634 | 64 % | `dubai-coastline/land_added.csv` | the four largest projects / whole coast, Landsat, 2026 |
| `coast.sensor_gap` | 12.06 | 12 km² | `dubai-coastline/land_added.csv` | Landsat minus Sentinel-2, whole coast, 2026 |
| `coast.sensor_gap_low` | 6.17 | 6 km² | `dubai-coastline/land_added.csv` | Landsat minus Sentinel-2, whole coast, smallest gap of the years both have |
| `coast.sensor_gap_high` | 15.62 | 16 km² | `dubai-coastline/land_added.csv` | Landsat minus Sentinel-2, whole coast, largest gap of the years both have |
| `coast.drop_max` | 3.94 | 4 km² | `dubai-coastline/land_added.csv` | largest fall of the whole-coast Landsat figure from one year to the next, rounded to a whole km² in the text |
| `coast.drop_year` | 2011 | 2011 year | `dubai-coastline/land_added.csv` | year of that fall |
| `coast.s2_first` | 2017 | 2017 year | `dubai-coastline/land_added.csv` | first year with a Sentinel-2 figure |
| `coast.switch_drop` | 11.33 | 11 km² | `dubai-coastline/land_added.csv` | Landsat 2016 minus Sentinel-2 2017, whole coast: the false fall of a series that changes satellite |
| `canal.landsat` | -0.55 | −0.6 km² | `dubai-coastline/land_added.csv` | zone creek-extension-and-canal, Landsat, 2026 |
| `canal.s2` | -0.89 | −0.9 km² | `dubai-coastline/land_added.csv` | zone creek-extension-and-canal, Sentinel-2, 2026 |
| `coast.zones` | 11 | eleven zones | `dubai-coastline/zones.geojson` | zones in the file |
| `zone.palm-jebel-ali.landsat` | 17.47 | 17.5 km² | `dubai-coastline/land_added.csv` | zone palm-jebel-ali, Landsat, 2026 |
| `zone.palm-jebel-ali.s2` | 16.67 | 16.7 km² | `dubai-coastline/land_added.csv` | zone palm-jebel-ali, Sentinel-2, 2026 |
| `zone.dubai-islands.landsat` | 15.4 | 15.4 km² | `dubai-coastline/land_added.csv` | zone dubai-islands, Landsat, 2026 |
| `zone.dubai-islands.s2` | 15.21 | 15.2 km² | `dubai-coastline/land_added.csv` | zone dubai-islands, Sentinel-2, 2026 |
| `zone.palm-jumeirah.landsat` | 9.28 | 9.3 km² | `dubai-coastline/land_added.csv` | zone palm-jumeirah, Landsat, 2026 |
| `zone.palm-jumeirah.s2` | 7.76 | 7.8 km² | `dubai-coastline/land_added.csv` | zone palm-jumeirah, Sentinel-2, 2026 |
| `zone.the-world.landsat` | 9.28 | 9.3 km² | `dubai-coastline/land_added.csv` | zone the-world, Landsat, 2026 |
| `zone.the-world.s2` | 6.9 | 6.9 km² | `dubai-coastline/land_added.csv` | zone the-world, Sentinel-2, 2026 |
| `zone.jebel-ali-port.landsat` | 5.26 | 5.3 km² | `dubai-coastline/land_added.csv` | zone jebel-ali-port, Landsat, 2026 |
| `zone.jebel-ali-port.s2` | 4.28 | 4.3 km² | `dubai-coastline/land_added.csv` | zone jebel-ali-port, Sentinel-2, 2026 |
| `zone.port-rashid-maritime-city.landsat` | 3.37 | 3.4 km² | `dubai-coastline/land_added.csv` | zone port-rashid-maritime-city, Landsat, 2026 |
| `zone.port-rashid-maritime-city.s2` | 2.8 | 2.8 km² | `dubai-coastline/land_added.csv` | zone port-rashid-maritime-city, Sentinel-2, 2026 |
| `zone.dubai-harbour.landsat` | 1.71 | 1.7 km² | `dubai-coastline/land_added.csv` | zone dubai-harbour, Landsat, 2026 |
| `zone.dubai-harbour.s2` | 1.06 | 1.1 km² | `dubai-coastline/land_added.csv` | zone dubai-harbour, Sentinel-2, 2026 |
| `zone.jumeirah-bay.landsat` | 1.71 | 1.7 km² | `dubai-coastline/land_added.csv` | zone jumeirah-bay, Landsat, 2026 |
| `zone.jumeirah-bay.s2` | 1.43 | 1.4 km² | `dubai-coastline/land_added.csv` | zone jumeirah-bay, Sentinel-2, 2026 |
| `zone.naia-island.landsat` | 1.07 | 1.1 km² | `dubai-coastline/land_added.csv` | zone naia-island, Landsat, 2026 |
| `zone.naia-island.s2` | 0.8 | 0.8 km² | `dubai-coastline/land_added.csv` | zone naia-island, Sentinel-2, 2026 |
| `zone.bluewaters.landsat` | 0.51 | 0.5 km² | `dubai-coastline/land_added.csv` | zone bluewaters, Landsat, 2026 |
| `zone.bluewaters.s2` | 0.4 | 0.4 km² | `dubai-coastline/land_added.csv` | zone bluewaters, Sentinel-2, 2026 |
| `zone.creek-extension-and-canal.landsat` | -0.55 | −0.6 km² | `dubai-coastline/land_added.csv` | zone creek-extension-and-canal, Landsat, 2026 |
| `zone.creek-extension-and-canal.s2` | -0.89 | −0.9 km² | `dubai-coastline/land_added.csv` | zone creek-extension-and-canal, Sentinel-2, 2026 |
| `scenes.all` | 1209 | 1,209 scenes | `dubai-coastline/scenes.csv` | rows in the table |
| `scenes.used` | 1206 | 1,206 scenes | `dubai-coastline/scenes.csv` | rows not marked skipped |
| `islands.rows` | 16 | 16 areas | `dubai-islands/data/islands.csv` | rows in the table |
| `islands.total_s2` | 60.55 | 61 km² | `dubai-islands/data/islands.csv` | sum of area_km2 (Sentinel-2, 10 m) |
| `palm.official` | 5.6 | 5.6 km² | `dubai-islands/data/islands.csv` | palm-jumeirah, area_official_km2, first figure (Nakheel, 560 hectares) |
| `palm.official_ha` | 560.0 | 560 ha | `dubai-islands/data/islands.csv` | the same in hectares |
| `palm.dredger` | 7.0 | 7 km² | `dubai-islands/data/islands.csv` | palm-jumeirah, area_official_km2, second figure (Royal IHC, maker of the dredging ships, 700 hectares) |
| `palm.s2` | 7.79 | 7.8 km² | `dubai-islands/data/islands.csv` | palm-jumeirah, area_km2 (Sentinel-2, 10 m) |
| `palm.s2_error` | 0.57 | 0.6 km² | `dubai-islands/data/islands.csv` | palm-jumeirah, area_error_km2 (half a pixel along the outline) |
| `palm.landsat` | 9.28 | 9.3 km² | `dubai-islands/data/islands.csv` | palm-jumeirah, area_landsat_km2 (Landsat, 30 m) |
| `palm.sensor_gap` | 1.49 | 1.5 km² | `dubai-islands/data/islands.csv` | palm-jumeirah, area_landsat_km2 minus area_km2 |
| `palm.footprint` | 19.3 | 19 km² | `dubai-islands/data/islands.csv` | palm-jumeirah, footprint_km2 (hull, water inside the crescent included) |
| `palm.over_official_pct` | 39.1071 | 39 % | `dubai-islands/data/islands.csv` | area_km2 / official figure - 1 |
| `palm.first_seen` | 2003 | 2003 year | `dubai-islands/data/islands.csv` | palm-jumeirah, first_year_seen |
| `palm.mostly_there` | 2006 | 2006 year | `dubai-islands/data/islands.csv` | palm-jumeirah, mostly_there_year |
| `palm.start_reported` | 2001 | 2001 year | `dubai-islands/data/islands.csv` | palm-jumeirah, reclamation_start_reported |
| `palm.coast_s2` | 7.76 | 7.8 km² | `dubai-coastline/land_added.csv` | zone palm-jumeirah, Sentinel-2, 2026 (the zone, not the outline) |
| `palm.coast_landsat` | 9.28 | 9.3 km² | `dubai-coastline/land_added.csv` | zone palm-jumeirah, Landsat, 2026 |
| `pja.landsat` | 17.47 | 17.5 km² | `dubai-coastline/land_added.csv` | zone palm-jebel-ali, Landsat, 2026 |
| `pja.s2` | 16.67 | 16.7 km² | `dubai-coastline/land_added.csv` | zone palm-jebel-ali, Sentinel-2, 2026 |
| `pja.official` | 13.4 | 13.4 km² | `dubai-islands/data/islands.csv` | palm-jebel-ali, area_official_km2 (Nakheel, 2023 relaunch) |
| `pja.footprint` | 43.8 | 44 km² | `dubai-islands/data/islands.csv` | palm-jebel-ali, footprint_km2 |
| `pja.first_seen` | 2004 | 2004 year | `dubai-islands/data/islands.csv` | palm-jebel-ali, first_year_seen |
| `pja.added_2010` | 15.26 | 15.3 km² | `dubai-coastline/land_added.csv` | zone palm-jebel-ali, Landsat, 2010 |
| `pja.added_2022` | 16.16 | 16.2 km² | `dubai-coastline/land_added.csv` | zone palm-jebel-ali, Landsat, 2022 |
| `pja.change_2010_2022` | 0.9 | 0.9 km² | `dubai-coastline/land_added.csv` | zone palm-jebel-ali, Landsat 2022 minus Landsat 2010 |
| `pja.times_palm` | 2.1482 | 2.1 times | `dubai-coastline/land_added.csv` | Palm Jebel Ali / Palm Jumeirah, Sentinel-2 zones, 2026 |
| `pja.times_palm_landsat` | 1.8825 | 1.9 times | `dubai-coastline/land_added.csv` | Palm Jebel Ali / Palm Jumeirah, Landsat zones, 2026 |
| `pja.paused` | 2009 | 2009 year | `dubai-islands/data/islands.csv` | palm-jebel-ali, reclamation_end_reported (field: paused) |
| `pja.relaunched` | 2023 | 2023 year | `dubai-islands/data/islands.csv` | palm-jebel-ali, milestone (relaunched) |
| `world.landsat` | 9.28 | 9.3 km² | `dubai-coastline/land_added.csv` | zone the-world, Landsat, 2026 |
| `world.s2` | 6.87 | 6.9 km² | `dubai-islands/data/islands.csv` | the-world, area_km2 (Sentinel-2) |
| `world.s2_error` | 1.12 | 1.1 km² | `dubai-islands/data/islands.csv` | the-world, area_error_km2 |
| `dubai_islands.landsat` | 15.4 | 15.4 km² | `dubai-coastline/land_added.csv` | zone dubai-islands, Landsat, 2026 |
| `dubai_islands.s2` | 15.21 | 15.2 km² | `dubai-coastline/land_added.csv` | zone dubai-islands, Sentinel-2, 2026 |
| `dubai_islands.official` | 18.6 | 18.6 km² | `dubai-islands/data/islands.csv` | dubai-islands, area_official_km2, first figure (Nakheel) |
| `dubai_islands.added_2010` | 14.76 | 14.8 km² | `dubai-coastline/land_added.csv` | zone dubai-islands, Landsat, 2010 |
| `naia.landsat` | 1.07 | 1.1 km² | `dubai-coastline/land_added.csv` | zone naia-island, Landsat, 2026 |
| `naia.s2` | 0.8 | 0.8 km² | `dubai-coastline/land_added.csv` | zone naia-island, Sentinel-2, 2026 |
| `naia.first_seen` | 2026 | 2026 year | `dubai-islands/data/islands.csv` | naia-island, first_year_seen |
| `world.sensor_gap` | 2.38 | 2.4 km² | `dubai-coastline/land_added.csv` | zone the-world, Landsat minus Sentinel-2, 2026 |
| `coast.vs_roofs_1990` | 67.97 | 68 km² | `dubai-coastline/land_added.csv` | whole coast, Sentinel-2; set beside built.1990 in the text |
| `pieces.all` | 200 | 200 pieces | `dubai-islands/data/counts.csv` | 2026, Sentinel-2, every link counts as land, pieces of 1 ha or more |
| `pieces.world` | 181 | 181 pieces | `dubai-islands/data/counts.csv` | the same row, count_in_the_world |
| `green.early` | 29.2 | 29 km² | `dubai-from-space/data/green_by_year.csv` | green_km2_3yr_mean of 1988 (mean of 1987, 1988, 1989) |
| `green.late` | 162.5 | 163 km² | `dubai-from-space/data/green_by_year.csv` | green_km2_3yr_mean of 2022 (mean of 2021, 2022, 2023) |
| `green.times` | 5.5555 | 5.6 times | `dubai-from-space/data/green_by_year.csv` | mean green_km2 of 2021-2023 / mean green_km2 of 1987-1989 |
| `green.share_early` | 0.7667 | 0.8 % | `dubai-from-space/data/green_by_year.csv` | mean green_share_of_land_pct of 1987-1989 |
| `green.share_late` | 4.1967 | 4.2 % | `dubai-from-space/data/green_by_year.csv` | mean green_share_of_land_pct of 2021-2023 |
| `green.peak_year` | 2024 | 2024 year | `dubai-from-space/data/green_by_year.csv` | year with the largest green_km2 |
| `green.peak` | 232.93 | 233 km² | `dubai-from-space/data/green_by_year.csv` | green_km2 in 2024 |
| `green.times_low` | 4.9096 | 4.9 times | `dubai-from-space/data/threshold_sensitivity.csv` | lowest late/early multiple across NDVI thresholds 0.15 to 0.35 |
| `green.times_high` | 5.7493 | 5.7 times | `dubai-from-space/data/threshold_sensitivity.csv` | highest late/early multiple across NDVI thresholds 0.15 to 0.35 |
| `built.1990` | 68.8 | 69 km² | `dubai-from-space/data/built_by_epoch.csv` | built_km2, epoch 1990 (observed) |
| `built.2000` | 117.58 | 118 km² | `dubai-from-space/data/built_by_epoch.csv` | built_km2, epoch 2000 (observed) |
| `built.2020` | 173.76 | 174 km² | `dubai-from-space/data/built_by_epoch.csv` | built_km2, epoch 2020 (interpolated) |
| `built.times` | 2.5256 | 2.5 times | `dubai-from-space/data/built_by_epoch.csv` | built_km2 2020 / 1990 |
| `picture.added` | 70.24 | 70 km² | `taza-demos/demos/coastline/data/coast.bin` | land in the drawing, last year minus first (scripts/coast_vectors.py) |
