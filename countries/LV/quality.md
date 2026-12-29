# Latvia: how good is the data?

Checked 2026-12-28. Data: Finnish Meteorological Institute (FMI), [CC BY 4.0](https://en.ilmatieteenlaitos.fi/open-data-licence), processed. Five complete May–September seasons, 2022–2026; retrieval was in 5-day UTC windows.

## Counts and positions

All 155 requested windows completed. The box (including adjacent territory and water) returned 1,922,140 event records. Counts inside the Natural Earth Latvia polygon (point-in-polygon, not cell-centre grid membership):

| Season | Ground | Cloud | Ground median error km | 90th percentile km | Ground error ≤0.5 km |
|---|---:|---:|---:|---:|---:|
| 2022 | 42,656 | 115,203 | 0.5 | 3.9 | 24,488 |
| 2023 | 120,359 | 245,927 | 0.5 | 4.4 | 63,224 |
| 2024 | 56,275 | 181,557 | 0.5 | 4.4 | 31,849 |
| 2025 | 46,293 | 90,178 | 0.4 | 1.2 | 32,266 |
| 2026 | 28,498 | 87,737 | 0.4 | 1.3 | 19,318 |
| **Total** | **294,081** | **720,602** | | | **171,145** |

No unknown kind or missing ground error in these point-in-polygon data. FMI delivers whole-second times, signed peak current, a cloud flag, multiplicity and estimated error ellipse. The CSV preserves one row per reported event; it does not expand the multiplicity or infer exact strike points. Eleven identical normalized rows occurred in the box; retained because events within the same second may coincide and there is no unique stroke ID in this export.

The shared grid instead retains 0.1° cells whose centres lie inside Latvia (948 non-empty cells, 293,008 ground events). Therefore border cells can include some neighbouring events and exclude some Latvian ones; the two totals are not expected to match. The map is visibly brighter in parts of central/eastern Latvia, with no obvious rectangular cut-off or blank stripe. This is a count map, not evidence of a physical cause or a complete strike inventory.

## Thirteen summers in the map
Added in review. The five summers above were fetched again and gave the same map (one stroke of 293,008 differs). With only five, single storms show as bright blobs, so the map now covers May to September 2014-2026: 757,043 ground strokes in 948 cells.

| Season | Ground strokes inside Latvia | Cloud share | Middle error km | 90 % within km |
|---|---:|---:|---:|---:|
| 2014 | 69,079 | 48 % | 0.9 | 5.1 |
| 2015 | 20,825 | 50 % | 0.5 | 3.4 |
| 2016 | 49,762 | 51 % | 0.5 | 3.0 |
| 2017 | 49,566 | 54 % | 0.7 | 3.2 |
| 2018 | 60,828 | 55 % | 0.7 | 3.3 |
| 2019 | 76,281 | 55 % | 0.6 | 3.5 |
| 2020 | 68,560 | 63 % | 0.7 | 4.5 |
| 2021 | 70,800 | 65 % | 0.5 | 3.8 |

- **Why 2014.** That is where Lithuania's map starts: three Lithuanian sensors joined the network that March. Estonia found the same step in accuracy.
- **The whole country is seen about equally well.** Against WGLC, a worldwide network, FMI has 2.6 to 4.4 ground strokes for each of theirs in every one-degree box of Latvia (2014-2025), a little lower in the far east. In Belarus and Poland the same figure falls to almost nothing with distance, so there FMI alone would draw a map of its own reach.
- **The cloud share grew** from about half to three quarters. That is the network changing, not the weather, so do not compare one year with another.

## Busy and quiet days

Three busiest days in all five box seasons were re-queried in six-hour pieces (not the same five-day request). These counts include cloud and ground so they test the size of the actual response:

| UTC day | Original | Six-hour query sum | Difference |
|---|---:|---:|---:|
| 2023-08-18 | 157,991 | 157,979 | -12 |
| 2023-08-30 | 114,890 | 114,879 | -11 |
| 2023-08-07 | 78,030 | 78,030 | 0 |

23 of 350,911 records differ (0.0066%); no evidence of a substantial response cap on these days. The small discrepancies could reflect retrieval precision or revisions; cause not established. This is not proof that every storm is fully detected.

For each season we selected the midpoint of its first five consecutive zero-record days in the Latvia box and queried a disjoint Finland box. The counts on those days were 93 (2022-05-23), 0 (2023-05-05), 0 (2024-05-03), 2 (2025-05-13), 0 (2026-05-09). In two cases the wider network was recording events; the other three remain unverified, not assumed to be outages or genuine quiet periods. No independent historical national event archive was available.

## Geographic and time consistency

Median ground-event error in northern (≥57.2°N) vs southern (<56.5°N) Latvia was respectively 0.4/0.5 km in 2022, 0.5/0.7 in 2023, 0.5/0.6 in 2024, 0.4/0.5 in 2025 and 0.4/0.5 in 2026. This is consistent with positioning quality varying by geometry and storm mix; not a calibrated detection-efficiency estimate. The stated major error ellipse is not a guaranteed radial error bound. The 2023 high total is heavily concentrated in August. Winter not fetched; the map's per-year scale is a May–September seasonal contribution, not an all-year estimate.

The Nordic network has undergone changes in sensors, sensitivity and central processing in earlier years (see FMI research report below). The exact dates of any 2022–2026 changes affecting Latvia were not independently established. The 90th-percentile error drops markedly in 2025; weather mix and network/processing changes cannot be disentangled here. Do not compare annual totals as a climate trend without further calibration.

## Source and licence caveats

FMI's open WFS service explicitly uses CC BY 4.0. The national Latvian portal publishes a [rolling 24-hour, 5 km hourly grid](https://dati.gov.lv/dati/lv/dataset/telpiskie-hidrometeorologiskie-noverojumi) under CC0; it cannot replace a historic event archive. [Latvian public broadcasting](https://www.lsm.lv/raksts/dzive--stils/vide-un-dzivnieki/09.04.2025-cik-uzticamas-ir-kartes-kas-rada-zibenosanu.a594653/) reports that LVĢMC does not itself offer the underlying Nordic program's data openly; this contribution uses the expressly open FMI feed only, not an LVĢMC archive. Maintainer should review that distinction.

- FMI WFS: https://en.ilmatieteenlaitos.fi/open-data-manual-fmi-wfs-services
- Open licence: https://creativecommons.org/licenses/by/4.0/
- Parameter units: https://github.com/pnuu/fmiopendata#download-and-parse-latest-lightning-data
- Historical network development: https://finalreports.fi/wp-content/uploads/2023/11/MMEA-WP3-Thunderstorm-Climatology-and-Lightning-Location-Applications-in-Northern-Europe.pdf
- Reproduce: fetch each season (start May 1, end October 1), run `analyse.py` and `check.py` on the raw CSVs, then the shared grid and map tools. Raw data and XML cache should remain outside Git.
