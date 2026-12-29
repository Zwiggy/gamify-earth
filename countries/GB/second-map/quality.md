# United Kingdom: quality and coverage of two regional feeds

*This is the second map of the country, kept whole; the main one is [one folder up](../quality.md). Moved here in review with only the paths changed. `tools/make_grid.py` and `tools/draw_map.py` write to `countries/GB`, so run those two steps in a copy of the project and not over the main map.*

Checked 2026-12-28. **This is not a complete UK lightning climatology.** The map combines two independent public archives for the same UTC season, 1 May to 1 October 2025 (153 days). It is an observational demonstration, not a comparison of true lightning density.

## Source and geographical partition

| Archive | Map records | Region used | Ground/cloud |
|---|---:|---|---|
| Met Éireann / UK Met Office ATDnet | 1,209 | West of 5°W | Unknown (ground-biased) |
| DMI triangulated observations | 1,454 | At or east of 5°W | Ground only (type 0 or 1) |
| Combined | 2,663 | 682 populated 0.1° cells | Different source definitions |

The Irish archive footprint is approximately 51–56°N, 11–5°W; DMI returned locations spanning 50.0029–60.9995°N and 4.9961°W–2.9997°E within our request (49–61°N, 9°W–3°E). The longitude split is on a grid-cell boundary. Six Irish exact-boundary observations were discarded to give DMI exclusive ownership of cells east of or at that longitude. We do not try to match cross-network events by time, because their timestamp precision and location uncertainty differ. No grid cell blends both feeds. The dashed line in the map marks the partition.

Western Northern Ireland and limited parts of western Scotland and Wales are represented by ATDnet. DMI adds eastern Scotland, Shetland, Orkney and parts of eastern England. The map is heavily coastal, with conspicuous blank inland regions and gaps west of 5°W outside the Irish footprint. Detection efficiency across Britain is **unknown**; the apparent regional difference may be caused by detector sensitivity/coverage rather than storm climate. Do not infer no lightning from blank cells; do not directly compare values across the seam. The map covers only one season and is not annualised climatology.

## Irish feed

See [quality_irish.md](quality_irish.md) for the full archive audit. 153 local season exports contain 431,101 rows and 60,159 distinct minute/location tuples; 370,942 duplicate rows removed (86%). The combined fetch checks 1 October locally to cover the final UTC hour; this export was empty. All 60,159 tuples fell in the target UTC date range; 60,153 remained after the geographical split.

Seven daily CSVs hit 30,000 exported rows. Two independent map-JSON comparisons matched exactly after summer-time conversion and exact tuple deduplication; five capped days remain unverified. 56 daily exports were empty; a sampled empty date matched the public map but uptime cannot be verified. ATDnet's stated typical accuracy of 1–3 km is not an individual error estimate. No per-event class, current or error is present. Time is converted from Europe/Dublin to UTC, at minute precision. The parser rejects ambiguous clock-change times.

## DMI feed

- **Completeness check:** all eleven 14-day queries followed the API pagination to an empty next page; each nonempty page was well below the requested 50,000 limit (maximum 6,299). No conflicting duplicate IDs. The busiest day, 22 June, was queried separately: all 3,448 distinct IDs matched the original 14-day response exactly. This checks API truncation, not detection efficiency.
- **Counts:** 11,409 distinct regional records (9,432 ground, 1,977 cloud); 1,582 events inside the UK polygon (1,468 ground, 114 cloud). Ground-only grid uses 1,454 records across 529 cells because it clips by cell centre.
- **Quiet days:** 69 UTC dates had observations in the queried region; only 36 had observations within UK polygons. On 33 days, the regional query had records but none inside UK polygons, e.g. 3, 8, 11, 13, 26 and 31 May. This is not an independent uptime record; 84 entirely empty days remain unverified.
- **Type and accuracy:** DMI documents types 0/1 as negative/positive ground and 2 as cloud. Signed peak amplitude is in kA. DMI advertises nominal 0.5–2 km accuracy and approximately 90% ground detection for its network in and around Denmark; do not extrapolate those figures to the UK. No individual positional error or independent UK coverage verification is available. One triangulated event is counted once; the reported stroke multiplicity is not expanded into synthetic events. UTC subsecond times are truncated to seconds to fit the shared schema, but unique feature IDs are used before export.
- **Network changes:** DMI’s sensor list includes sites active from 2000 and 2007; third-party sensors are also involved. Exact contributing sensor configuration and UK detection efficiency in 2025 are not documented, so no inference about changes over time.

## Reproduction

`python3 countries/GB/second-map/fetch.py 2025-05-01 2025-10-01 strokes.csv`, then `python3 tools/make_grid.py GB strokes.csv` and `python3 tools/draw_map.py GB`.

The combined raw-normalised output has 71,562 regional records. Exact point-in-polygon selection yields 2,783 UK observations (1,201 Irish unknown, 1,468 DMI ground, 114 DMI cloud); the 1,000-row time-spread sample includes 430 unknown, 526 ground and 44 cloud records. The grid differs because the project clips by cell centre and excludes cloud events. Full raw responses stay outside Git. Both fetchers cache unchanged responses and use a maximum of three concurrent requests (not simultaneously).

Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/), Met Éireann / UK Met Office, processed. DMI, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), processed; [DMI terms](https://www.dmi.dk/friedata/dokumentation/terms-of-use). Technical sources: [Met Éireann lightning](https://www.met.ie/climate/what-we-measure/lightning), [DMI lightning data](https://www.dmi.dk/friedata/dokumentation/lightning-data), [DMI API](https://www.dmi.dk/friedata/dokumentation/lightning-data-api).
