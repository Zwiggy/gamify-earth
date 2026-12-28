# Madagascar: how good is the data?
Checked 2026-12-28. The map covers the whole country, from a world grid: ground strokes per day and 0.25 degree cell (FLASHMAP, from Vaisala's GLD360 network), 2019-2025. No open lightning data from Madagascar could be found to judge it against (see `source.json`), so it is checked against itself and against a second world grid, WGLC (WWLLN network). `check.py` does all of it.

- **Nothing is missing or cut short.** The file is 2,187,188,969 bytes and its MD5 sum matches the one Zenodo lists. All 2,557 days are there. The counts are whole numbers and none is negative. No cell inside the country is empty: 813 cells of 0.25 degrees, 591,785 km².
- **Quiet days are in the dry season, not holes.** 832 days have no stroke anywhere in Madagascar: 2 in April, 110 in May, 165 in June, 198 in July, 181 in August, 148 in September, 28 in October, and none from November to March. The busiest day had 184,702 strokes (4 February 2021).
- **The amount:** 36 million ground strokes in seven years, 8.75 per km² per year. The middle cell has 7.1; one cell in twenty has under 1.9 and one in twenty over 19.3. The five busiest cells are all in the west, around 18 S 44.5 E; the top one, at 18.4 S 44.6 E, has 32.7 per km² per year.
- **The pattern holds from year to year.** Each single year's map correlates 0.87 to 0.93 with the seven-year map, except 2025 at 0.73. So the bright and dark regions are not single storms.
- **Years cannot be compared without care.** Strokes per km²: 11.0 in 2019, 6.9, 11.8, 9.3, 7.4, 7.2 and 7.8 in 2025. WGLC rises steadily over the same years, from 0.40 to 0.98. At least one of the two networks changed over time; which one cannot be told from here.
- **The second world grid sees the same map, at a small fraction of the scale.** WGLC has 0.61 strokes per km² per year against 8.75 here, a share of 0.07. Over Brazil the same check gave 0.23, so WWLLN finds far less here, relative to this grid, than there. By year the share grows from 0.04 in 2019 to 0.13 in 2025. Even so, over the 813 cells the two maps correlate 0.96 (0.86 to 0.94 by year).
- **The regions agree too.** The west (north of 22.5 S, west of 46.5 E) has 12.6 per km² per year here, the central highlands (46.5 to 48.3 E) 9.7, the east coast and north-east (east of 48.3 E) 5.4, the dry south (south of 22.5 S) 5.1. WGLC's share is 0.06 to 0.08 in all four, so neither network has a region the other misses.
- **The season:** November to March holds about nine tenths of the strokes. January is the biggest month (21 % of the year), then December (20 %) and February (19 %); June to August have almost none. WGLC has the same season, with January and February at 23 % each. The 84 monthly totals of the two correlate 0.79.
- **The coast is dark on the map.** A strip along the east and south coasts is much darker than the land behind it. Part of this is that a coast cell can be partly sea; `test.md` shows it is there in cells wholly on land too, and in WGLC.
- **Coarse.** A source cell is about 28 km. Shared out on this project's grid the map shows blocks of two or three cells. Nothing can be said about single towns, hills or rivers.
- **Seven years.** One day can hold 185,000 strokes, and one cell on one day 17,247.
- **Days are UTC days,** three hours behind Madagascar's clocks. A storm between midnight and 3 am local time falls on the day before.
- **No positions, no times of day, no currents** are used. The file also holds mean peak currents per cell, not used here.
- **Islands:** Nosy Be and Nosy Boraha are in the project's border and on the map. Smaller islands are not in that border.
- `sample.csv` holds 1,000 strokes drawn at random from 2025 out of what `fetch.py` writes for its box, which is a rectangle around Madagascar, so some rows are at sea or outside the country. Each row sits at its cell's centre at the start of its UTC day.

**Not checked:** how many strokes the network misses, and the grid against any data from Madagascar. Météo Madagascar is to get a lightning detection system through the Indian Ocean Commission (see `source.json`); its data would be the first thing to compare with, if it is ever opened.

FLASHMAP: Vrije Universiteit Amsterdam and University of East Anglia, CC BY 4.0, https://zenodo.org/records/18925362 . WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
