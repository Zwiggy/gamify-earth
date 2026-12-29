# Netherlands — quality and coverage

**Coverage is regional, not a validated national climatology.** DMI's network is designed for Denmark and surrounding areas, but it records observations over the European Netherlands. Caribbean Netherlands is outside the bounding box. The Netherlands' own KNMI/Vaisala dataset is closed; see source.json.

## Retrieval and completeness

Fetched all UTC dates 1 May through 30 September in both 2024 and 2025 (306 days) using 22 non-overlapping date windows of at most 14 days, with bounding box 3°–7.5° E, 50.6°–53.9° N. Followed the API's next links to an empty page every time: 44 successful responses, including 22 terminal empty pages, largest non-empty page 4,001 of the requested 50,000. All reported feature counts agreed with the payload, no repeated IDs (27,383 distinct IDs), and no window was truncated. This tests retrieval completeness, not lightning detection completeness.

| Season | Regional observations | Dutch observations | Dutch ground | Dutch cloud | Dutch active days | Dutch quiet days |
|---|---:|---:|---:|---:|---:|---:|
| 2024 | 18,181 | 6,239 | 4,801 | 1,438 | 67 | 86 |
| 2025 | 9,202 | 2,450 | 1,887 | 563 | 50 | 103 |
| Total | 27,383 | 8,689 | 6,688 | 2,001 | 117 | 189 |

Dutch observations are point-in-polygon results using the repository's simplified Natural Earth boundaries. On 9 July 2024 the Dutch count peaked at 746, and on 13 September 2025 at 342. Monthly counts (May to September) were 2,748 / 170 / 1,312 / 908 / 1,101 in 2024, and 228 / 351 / 882 / 211 / 778 in 2025. Every month has detections. The longest Dutch zero-detection intervals were 10 days from 13 September 2024 and 25 days from 3 May 2025; the larger box had shorter gaps (5 and 13 days respectively). These could reflect weather, detection range or changes in the network; there is no independent completeness/uptime record. Do not interpret zeros as verified absence.

Of 6,688 Dutch ground observations, 6,394 remain in 486 cells after the shared grid tool's centre-in-polygon coastal/border filter. The 294 excluded observations are not missing downloads. The sample is 1,000 actual time-ordered observations spanning both seasons, including both event classes. No counts are expanded by the multiplicity field.

## Accuracy, hardware and map

[DMI documentation](https://www.dmi.dk/friedata/dokumentation/lightning-data) describes triangulation and a typical 500–2,000 m position accuracy. This is a network-level description, not a per-observation uncertainty or a validated figure for the Netherlands; CSV error_km is therefore blank. DMI indicates nominal ground detection efficiency for its own network, not for this remote area. Raw third-party sensor readings are not distributed. The observation records show 3–14 contributing sensors; ID 5 appears in 2024 but not 2025, with other IDs present in both years. The reason, exact change date, and impact on Dutch detection efficiency cannot be established. The raw archive can change after data reprocessing.

Visually inspected map.png: spatially distributed detections across the European mainland and a few islands, a general east/north concentration, sparse southwestern/coastal cells and patchiness. No obvious rectangular fetch cutoff inside mainland borders, but a coverage gradient is plausible. Blank cells are no recorded data, not necessarily no lightning. The standard legend divides by the number of sampled seasons (two), not complete calendar years. Each counted ground observation can represent one or more reported strokes; do not interpret the map as absolute ground strike density or a hazard assessment.

## Reproduce

From repo root, keep raw output and cache outside tracked files:

```sh
export DMI_CACHE=/tmp/nl-dmi-cache
python3 countries/NL/fetch.py 2024-05-01 2024-10-01 /tmp/nl2024.csv
python3 countries/NL/fetch.py 2025-05-01 2025-10-01 /tmp/nl2025.csv
python3 countries/NL/prepare.py /tmp/nl-dutch.csv /tmp/nl2024.csv /tmp/nl2025.csv
python3 tools/make_grid.py NL /tmp/nl-dutch.csv
python3 tools/draw_map.py NL
```

Source access and checks performed 2026-12-28. Data: Danish Meteorological Institute, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), processed; [terms](https://www.dmi.dk/friedata/dokumentation/terms-of-use).

## Added in review: checked against two world networks

- **The download repeats exactly.** Both seasons were fetched again on 2026-12-29 and gave the same 6,394 strokes and the same `grid.csv`, byte for byte.
- **The pattern holds against a world grid.** On half-degree squares of land, this map and FLASHMAP (Vaisala's GLD360 network) correlate 0.94 for the same ten months. This map has about 0.18 strokes for each one there, and between 0.15 and 0.19 in every part of the country, a little less towards the east. So there is no sign of the Danish network fading across the Netherlands, as it does further south in Belgium.
- **Two seasons are few.** Over seven years the two world networks agree with each other (correlation 0.87 over the cells), but single years look quite different from the whole (0.17 to 0.67). A bright cell on this map may be one storm. More seasons from the same service would help.

Figures from `tools/world_check.py` with the files in `world/`.
