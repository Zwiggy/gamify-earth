# Belgium: how good is the data?
Checked 2026-12-29. The map comes from a world grid: ground strokes per day and 0.25 degree cell (FLASHMAP, from Vaisala's GLD360 network), 2019-2025. `tools/world_check.py` prints the figures below and compares them with a second world network, WGLC (WWLLN).

- **Not cut short.** All 2,557 days are in the file, whose size and checksum were checked when other countries were done from it. Every cell in the country has strokes; the emptiest has 796 in seven years.
- **Coarse.** A source cell is about 28 by 18 km. The map shows blocks of two or three cells and says nothing about single towns or hills.
- **The whole country is covered.** skyecraft92's map from Denmark's open service ([second-map](second-map/quality.md)) stops dead at 50 N, because that service gives nothing further south. Its share of this map's strokes also falls on the way there, from 0.14 in the north to 0.04 near 50 N, in the same months. That is the Danish network fading with distance, not the weather, and it is why this map is the main one.
- **The two world networks agree on the pattern:** correlation 0.79 over the 63 cells and 0.69 over the 84 months. Both have the west coast darkest. This map is brightest in the High Fens and the eastern Ardennes, WGLC around Antwerp and in the Ardennes.
- **How many strokes there really are is not settled.** This map has 0.50 ground strokes per km² a year, WGLC 0.18. How many each network misses here is not known.
- **Seven years is short for Belgium.** Years run from 0.25 (2020) to 0.93 (2024) per km². The ten busiest days hold 34 % of all strokes, and one, 13 August 2024, has 7,513. A single year's map looks little like the seven-year one (correlation 0.26 to 0.81). So single bright cells may be single storms.

**Not checked:** against Belgium's own network BELLS, which is not published.

**WGLC for one FLASHMAP stroke, by part of the country:**

| Part | Cells | FLASHMAP per km² a year | WGLC | WGLC for one FLASHMAP |
|---|---|---|---|---|
| 49 to 50 N | 6 | 0.6 | 0.234 | 0.39 |
| 50 to 51 N | 42 | 0.501 | 0.167 | 0.33 |
| 51 to 52 N | 15 | 0.446 | 0.178 | 0.40 |
| 2 to 3 E | 4 | 0.293 | 0.0882 | 0.30 |
| 3 to 4 E | 12 | 0.345 | 0.107 | 0.31 |
| 4 to 5 E | 22 | 0.483 | 0.181 | 0.37 |
| 5 to 6 E | 23 | 0.605 | 0.215 | 0.35 |
| 6 to 7 E | 2 | 0.727 | 0.264 | 0.36 |

The parts overlap: the same cells first by latitude (N), then by longitude (E); minus means south or west.

FLASHMAP: CC BY 4.0, https://zenodo.org/records/18925362 . WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
