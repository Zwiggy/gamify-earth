# United Kingdom: how good is the data?
Checked 2026-12-29. The map comes from a world grid: ground strokes per day and 0.25 degree cell (FLASHMAP, from Vaisala's GLD360 network), 2019-2025. `tools/world_check.py` prints the figures below and compares them with a second world network, WGLC (WWLLN).

- **Not cut short.** All 2,557 days are in the file, whose size and checksum were checked when other countries were done from it. Every cell in the country has strokes; the emptiest has 41 in seven years.
- **Coarse.** A source cell is about 28 by 16 km. The map shows blocks of two or three cells and says nothing about single towns or hills.
- **The whole country is covered.** skyecraft92 joined two open regional services, Ireland's in the west and Denmark's in the east, for one season ([second-map](second-map/quality.md)). They said plainly that it is not a complete map. Measured against this grid in the same months, 61 of 101 half-degree squares of land are empty in the joined map and none is empty here. The two services also hear very different shares. So this map is the main one, and theirs is kept as the regional data.
- **The two world networks agree on the pattern:** correlation 0.77 over the 531 cells and 0.82 over the 84 months. Both have the brightest cell by the Wash, and both have little in Northern Ireland and the north of Scotland.
- **They disagree on how much the south-east stands out.** WGLC has 0.46 strokes for each one here in the far west and 0.27 in the east. So the difference between west and east may be smaller than this map shows.
- **There is little lightning, so single storms weigh a lot.** 0.10 ground strokes per km² a year, about fifty times less than Australia. The ten busiest days of seven years hold 25 % of the strokes. A single year's map looks only partly like the seven-year one (correlation 0.33 to 0.69).
- **The dark spots are real cells with few strokes,** not holes: the darkest, in the south-east of Northern Ireland, has 0.013 per km² a year.

**Not checked:** against the UK Met Office's own network, which is sold.

**WGLC for one FLASHMAP stroke, by part of the country:**

| Part | Cells | FLASHMAP per km² a year | WGLC | WGLC for one FLASHMAP |
|---|---|---|---|---|
| 50 to 52 N | 119 | 0.121 | 0.029 | 0.24 |
| 52 to 54 N | 149 | 0.135 | 0.0449 | 0.33 |
| 54 to 57 N | 184 | 0.0684 | 0.0231 | 0.34 |
| 57 to 59 N | 75 | 0.0631 | 0.0262 | 0.41 |
| 59 to 61 N | 4 | 0.0268 | 0.0107 | 0.40 |
| -8 to -6 E | 40 | 0.0422 | 0.0193 | 0.46 |
| -6 to -4 E | 114 | 0.053 | 0.0221 | 0.42 |
| -4 to -2 E | 199 | 0.0954 | 0.0299 | 0.31 |
| -2 to 0 E | 132 | 0.136 | 0.0389 | 0.29 |
| 0 to 2 E | 46 | 0.164 | 0.0445 | 0.27 |

The parts overlap: the same cells first by latitude (N), then by longitude (E); minus means south or west.

FLASHMAP: CC BY 4.0, https://zenodo.org/records/18925362 . WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
