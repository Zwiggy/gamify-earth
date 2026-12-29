# Australia: how good is the data?
Checked 2026-12-29. The map comes from a world grid: ground strokes per day and 0.25 degree cell (FLASHMAP, from Vaisala's GLD360 network), 2019-2025. `tools/world_check.py` prints the figures below and compares them with a second world network, WGLC (WWLLN).

- **Not cut short.** All 2,557 days are in the file, whose size and checksum were checked when other countries were done from it. Every cell in the country has strokes; the emptiest, in southern Tasmania, has 228 in seven years.
- **Coarse.** A source cell is about 28 by 25 km. The map shows blocks of two or three cells and says nothing about single towns or hills.
- **Three maps agree.** Over the 11,123 cells this map and WGLC correlate 0.98, and 0.96 over the 84 months. skyecraft92's map ([second-map](second-map/quality.md)), from WGLC's 2019 release and the years 2010-2018, correlates 0.97 with this one on half-degree squares. So the pattern does not depend on one network or one set of years.
- **The brightest place is the Kimberley coast,** about 15.5 S 125 E, with 55 ground strokes per km² a year. The same three cells are the brightest in WGLC. The darkest is southern Tasmania.
- **The south may be shown a little too bright, or WGLC's south too dark.** WGLC has 0.21 strokes for each one here in the far north and 0.12 in the south.
- **How many strokes there really are is not settled.** 4.8 per km² a year here, 0.84 in WGLC. The 2019 release of WGLC has 1.22 times the strokes of the 2026 release for the same years and the same pattern (correlation 0.999), so even one network's total depends on how it was corrected.
- **Years cannot be compared.** Strokes per km² rise from 4.0 in 2020 to 5.7 in 2025, and in WGLC from 0.7 to 1.1. Part of that may be networks finding more.
- **Single storms do not make this map.** The ten busiest days hold 4 % of the strokes, and every single year looks like the whole (correlation 0.89 to 0.92).
- **Norfolk Island, Macquarie Island and the smallest islets** have no cell of their own.

**Not checked:** against the Bureau of Meteorology's data, whose reuse is limited.

**WGLC for one FLASHMAP stroke, by part of the country:**

| Part | Cells | FLASHMAP per km² a year | WGLC | WGLC for one FLASHMAP |
|---|---|---|---|---|
| -44 to -37 N | 321 | 0.63 | 0.0733 | 0.12 |
| -37 to -30 N | 2665 | 1.81 | 0.214 | 0.12 |
| -30 to -24 N | 3742 | 2.83 | 0.386 | 0.14 |
| -24 to -17 N | 3396 | 5.95 | 1.08 | 0.18 |
| -17 to -10 N | 999 | 15.5 | 3.26 | 0.21 |
| 113 to 121 E | 1450 | 3.2 | 0.41 | 0.13 |
| 121 to 129 E | 2191 | 6.61 | 1.21 | 0.18 |
| 129 to 138 E | 2833 | 5.74 | 1.13 | 0.20 |
| 138 to 146 E | 2920 | 3.36 | 0.619 | 0.18 |
| 146 to 154 E | 1729 | 4.4 | 0.578 | 0.13 |

The parts overlap: the same cells first by latitude (N), then by longitude (E); minus means south or west.

FLASHMAP: CC BY 4.0, https://zenodo.org/records/18925362 . WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
