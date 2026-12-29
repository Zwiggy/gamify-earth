# Belgium — data quality and coverage

*This is the second map of the country, kept whole; the main one is [one folder up](../quality.md). Moved here in review with only the paths changed. `tools/make_grid.py` and `tools/draw_map.py` write to `countries/BE`, so run those two steps in a copy of the project and not over the main map.*

**Partial coverage: the DMI observation archive returns no records below 50°N.** Southern Belgium is unobserved, not lightning-free. The map title explicitly records the cutoff.

## Source and retrieval

The [Belgian Lightning Location System (BELLS) catalogue](https://data.europa.eu/data/datasets/rmi_dataset_lightning?locale=en) describes in-country ground strokes and cloud pulses from 1998. Its distribution points to the [RMI open data portal](https://opendata.meteo.be/) rather than a confirmed public bulk file/API. The repository clue also records the absence of a publicly available archive. We did not contact RMI or attempt to access restricted data. BELLS is better suited for national climatology if downloadable in future. DMI is an independent regional fallback.

Fetched or reused all 306 days in 1 May–30 September 2024 and 2025. Used a Belgium-covering extent 2.3–6.6° E, 49.3–51.7° N, split into west (longitude below 3°), south (longitude at least 3°, latitude below 50.6°), and northeast (longitude at least 3°, latitude at least 50.6°). The northeast query is intentionally the exact larger Netherlands query, allowing 44 cached pages to be reused without requesting them again. The west and south tiles are complementary. Applied half-open tile ownership and a regional bounding filter, then used project polygons. Two concurrent requests per process, four at most across both seasons.

All 66 tile-period queries (22 date windows × 3) reached an empty terminal page; 129 pages in total, including 66 terminal pages and 63 nonempty pages. Of these, 44 came from the Netherlands cache and 85 were new requests. Maximum page length 4,001 against limit 50,000; every numberReturned agreed with the payload; no duplicate ID among selected regional observations. No evidence of a download cap or lost pagination. This checks retrieval, not detection completeness.

| Season | Regional observations | Belgian observations | Belgian ground | Belgian cloud | Belgian active days | Belgian quiet days |
|---|---:|---:|---:|---:|---:|---:|
| 2024 | 5,890 | 2,685 | 2,582 | 103 | 51 | 102 |
| 2025 | 3,624 | 1,666 | 1,599 | 67 | 44 | 109 |
| Total | 9,514 | 4,351 | 4,181 | 170 | 95 | 211 |

Monthly Belgian counts (May through September): 536 / 209 / 457 / 859 / 624 in 2024 and 217 / 434 / 613 / 55 / 347 in 2025. Every month returned detections. Peak Belgian days: 1 August 2024 (452) and 2 July 2025 (331). Longest Belgian zero-detection intervals: 14 days starting 28 May 2024 and 14 days starting 14 August 2025. Regional longest gaps were 9 and 13 days. Since no independent uptime/coverage record was available, zero-detection dates are not confirmed quiet weather.

Of 4,181 Belgian ground observations, 4,069 are counted in 360 grid cells after the shared grid tool's centre-in-polygon filter. The 112 lost at the cell-boundary filter are not missing downloads. Sample: 1,000 time-spread actual observations of both classes. We count one observation per source ID, not expanding the reported stroke multiplicity.

## Map assessment

The picture has a remarkably straight blank southern boundary at 50°N. Investigated against the raw coordinates: the larger Belgian-region sample contains 564 observations in 50.0–50.1°N, but **zero below 50°N**, despite the requested southern extent of 49.3°N. Minimum regional latitude in 2024 was 50.0002°N; in 2025, 50.0003°N. Belgium minimum latitudes were 50.0009 and 50.0007°N. Thus the cutoff is present in the source observations, not introduced by our tile partitions or the grid. The exact provider reason is unverified. The map is an exploratory northern/central Belgium map, not representative of the entire country. Above 50°N detections are distributed widely; patchiness reflects both weather and possible coverage differences. Dark cells are no recorded detections, never proof of zero lightning.

[DMI's network documentation](https://www.dmi.dk/friedata/dokumentation/lightning-data) describes nominal 500–2,000 m positioning accuracy, not individually measured uncertainty or validated accuracy in Belgium. Leave error_km blank. Contributing sensor IDs: 1,2,3,4,5,6,20,21,60,61,62,63,64,65,66 in 2024; same except 5 in 2025. No evidence for the cause, timing or effect of that difference. The network's nominal detection efficiency in Denmark does not transfer to Belgium. No independent calibration is available. Standard map density divides by the two sampled seasons rather than full calendar years.

## Reproduce

From repository root. Reuse the same DMI_CACHE as the Netherlands if available; otherwise these queries will also fetch the northeast tile. Cache and raw CSV stay outside the repository.

```sh
export DMI_CACHE=/tmp/dmi-cache
python3 countries/BE/second-map/fetch.py 2024-05-01 2024-10-01 /tmp/be2024.csv
python3 countries/BE/second-map/fetch.py 2025-05-01 2025-10-01 /tmp/be2025.csv
python3 countries/BE/second-map/prepare.py /tmp/be-belgian.csv /tmp/be2024.csv /tmp/be2025.csv
python3 countries/BE/second-map/audit.py "$DMI_CACHE" /tmp/be2024.csv /tmp/be2025.csv /tmp/be-belgian.csv
python3 tools/make_grid.py BE /tmp/be-belgian.csv
python3 tools/draw_map.py BE
```

Data access and checks: 2026-12-28. DMI [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), processed; [terms](https://www.dmi.dk/friedata/dokumentation/terms-of-use).
