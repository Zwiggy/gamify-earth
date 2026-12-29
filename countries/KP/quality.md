# North Korea: how good is the data?
Checked 2026-12-29. The map comes from a world grid: ground strokes per day and 0.25 degree cell (FLASHMAP, from Vaisala's GLD360 network), 2019-2025. `tools/world_check.py` prints the figures below and compares them with a second world network, WGLC (WWLLN). Nothing here comes from inside the country.

- **Not cut short.** All 2,557 days are in the file, whose size and checksum were checked when other countries were done from it. Every cell in the country has strokes; the emptiest has 1,150 in seven years.
- **Coarse.** A source cell is about 28 by 21 km. The map shows blocks of two or three cells and says nothing about single towns or hills.
- **The two world networks agree on the pattern:** correlation 0.87 over the 212 cells and 0.84 over the 84 months. Both have most in the west and least on the north-east coast, and both have their brightest cells at the same spot, about 39.6 N 125.1 to 125.4 E, near Anju.
- **They disagree strongly on the amount.** This map has 1.33 ground strokes per km² a year. WGLC has 0.075, one for every eighteen. Its share is even across the country (0.05 to 0.09), so the pattern is safe, but WGLC hears very little here.
- **One day can hold a lot.** 25 June 2022 has 73,418 strokes, 6 % of the seven years. The ten busiest days hold 23 %. The bright spot near Anju is above the land around it in five of seven years, so it is not one storm, but it was picked because it is bright and has not been tested.
- **Years differ:** 0.62 per km² in 2020 and 1.96 in 2025. August is the peak (38 %), and there is next to nothing from December to March.

**Not checked:** against any network in or near the country. South Korea's sees across the border, but skyecraft92 could not confirm that its data may be reused ([research.md](research.md)). NASA's camera on the space station would be a third and different kind of witness; its files need a login.

**WGLC for one FLASHMAP stroke, by part of the country:**

| Part | Cells | FLASHMAP per km² a year | WGLC | WGLC for one FLASHMAP |
|---|---|---|---|---|
| 37 to 38 N | 4 | 1.71 | 0.151 | 0.09 |
| 38 to 39 N | 45 | 1.54 | 0.0927 | 0.06 |
| 39 to 41 N | 105 | 1.44 | 0.0811 | 0.06 |
| 41 to 42 N | 43 | 0.947 | 0.0466 | 0.05 |
| 42 to 43 N | 15 | 0.864 | 0.0402 | 0.05 |
| 124 to 125 E | 6 | 2.39 | 0.125 | 0.05 |
| 125 to 127 E | 98 | 1.79 | 0.107 | 0.06 |
| 127 to 128 E | 46 | 0.916 | 0.0481 | 0.05 |
| 128 to 130 E | 56 | 0.799 | 0.0413 | 0.05 |
| 130 to 131 E | 6 | 0.6 | 0.0308 | 0.05 |

The parts overlap: the same cells first by latitude (N), then by longitude (E); minus means south or west.

FLASHMAP: CC BY 4.0, https://zenodo.org/records/18925362 . WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
