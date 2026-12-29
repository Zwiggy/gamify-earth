# Somaliland: how good is the data?
Checked 2026-12-29. The map comes from a world grid: ground strokes per day and 0.25 degree cell (FLASHMAP, from Vaisala's GLD360 network), 2019-2025. `tools/world_check.py` prints the figures below and compares them with a second world network, WGLC (WWLLN). Nothing here comes from inside the place.

- **Why it has its own entry.** `XS` is this project's own code, because ISO has none (`data/build_borders.py`). The border file, Natural Earth, draws it on its own. Having an entry here says nothing about who should govern a place. Somalia's border leaves the area out, so before this it was in no country's map.
- **Not cut short.** All 2,557 days are in the file, whose size and checksum were checked when other countries were done from it. Every cell has strokes; the emptiest has 1,026 in seven years.
- **Coarse.** A source cell is about 28 by 27 km. The map shows blocks of two or three cells and says nothing about single towns or hills.
- **The two world networks agree on the pattern:** correlation 0.83 over the 227 cells and 0.82 over the 84 months. Both are bright in the far west, near Borama and the Ethiopian border, and both have their darkest cell on the coast east of Berbera (10.6 N 45.4 E).
- **They disagree on one bright spot.** This map's brightest cell is at 10.9 N 47.4 E, in the mountains north of Erigavo. WGLC has more there than around it too, but its three brightest cells are all in the far west.
- **They disagree strongly on the amount.** This map has 1.22 ground strokes per km² a year. WGLC has 0.075, one for every sixteen. WGLC's share is highest in the south (0.12 between 8 and 9 N) and about 0.05 in the north, so WGLC flattens the difference between the two.
- **Two rainy seasons.** Lightning peaks in April and May (41 %) and again in August to October (44 %). December to February have next to nothing.
- **Years differ, and 2022 was poor:** 0.42 per km² against 1.11 to 1.61 in the other years. WGLC has 2022 lowest too.
- **The end of 2025 may be short.** Countries done earlier found this source low over Africa from late October 2025 (`countries/SO/quality.md`). That is after most of the season here.

**Not checked:** against any network in or near the place, because none was found. How many strokes the network misses.

**WGLC for one FLASHMAP stroke, by part:**

| Part | Cells | FLASHMAP per km² a year | WGLC | WGLC for one FLASHMAP |
|---|---|---|---|---|
| 8 to 9 N | 47 | 0.552 | 0.0635 | 0.12 |
| 9 to 10 N | 88 | 1.15 | 0.072 | 0.06 |
| 10 to 11 N | 82 | 1.67 | 0.0871 | 0.05 |
| 11 to 12 N | 10 | 1.3 | 0.0607 | 0.05 |
| 42 to 43 E | 3 | 3.42 | 0.217 | 0.06 |
| 43 to 45 E | 54 | 2.1 | 0.11 | 0.05 |
| 45 to 46 E | 36 | 1.13 | 0.0705 | 0.06 |
| 46 to 48 E | 94 | 0.845 | 0.06 | 0.07 |
| 48 to 49 E | 40 | 0.827 | 0.0575 | 0.07 |

The parts overlap: the same cells first by latitude (N), then by longitude (E).

FLASHMAP: CC BY 4.0, https://zenodo.org/records/18925362 . WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 . Borders: Natural Earth, public domain.
