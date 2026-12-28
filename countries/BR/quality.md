# Brazil: how good is the data?
Checked 2026-12-28. The map covers the whole country, from a world grid: ground strokes per day and 0.25 degree cell (FLASHMAP, from Vaisala's GLD360 network), 2019-2025. No open Brazilian data could be read to judge it against (see `source.json`), so it is checked against itself and against a second world grid, WGLC (WWLLN network). `check.py` does all of it.

- **Nothing is missing or cut short.** The file is 2,187,188,969 bytes and its MD5 sum matches the one Zenodo lists. All 2,557 days are there. Every day has strokes somewhere in Brazil: 289 on the quietest, 754,641 on the busiest (23 September 2021). The counts are whole numbers and none is negative. No cell inside the country is empty.
- **The amount:** 428 million ground strokes in seven years, 7.2 per km² per year. The middle cell has 7.1; one cell in twenty has under 1.4 and one in twenty over 13.7. The busiest cells are in the south of Pará (8.4 S 52.4 W, 27 per km² per year) and in Tocantins (24).
- **The pattern holds from year to year.** Each single year's map correlates 0.84 to 0.91 with the seven-year map, so the bright and dark regions are not single storms.
- **Years cannot be compared without care.** Strokes per km²: 8.5 in 2019, 7.5, 7.3, 6.4, 7.8, 6.7 and 6.2 in 2025. Over Spain the same file rises through the same years. Whether Brazil's fall is weather or the network cannot be told from here.
- **The second world grid sees the same broad map, at a quarter of the scale.** WGLC has 1.67 strokes per km² per year against 7.21 here, a share of 0.23 (0.18 to 0.30 by year). Over the 11,300 quarter-degree cells the two maps correlate 0.79. The share is not even: 0.30 in the western Amazon, 0.23 in the eastern Amazon and north-east, 0.18 between 10 and 20 S, 0.17 south of 20 S. One of the two networks finds relatively more in the west than the other; which one is right cannot be told from here.
- **The two dark areas are dark in both.** Northern Amapá and Pará (0-4 N, 55-50 W) has 1.35 per km² per year here, the north-east coast (east of 38 W) 1.52; WGLC's share there is 0.23 and 0.21, the same as for the country. So these are not holes in one network.
- **The season:** here October is the biggest month (17 % of the year) and June to July the smallest (under 2 % each). WGLC puts the peak in December. Its share of this grid swings with the calendar month, from 0.13 in September to 0.33 in February, as it did over Spain, Venezuela, the Congo and Germany. The 84 monthly totals of the two correlate 0.74. This grid's season is the one to use; over Spain it fitted the national network's months well (0.92).
- **Coarse.** A source cell is about 28 km. Shared out on this project's grid the map shows blocks of two or three cells. Nothing can be said about single towns, hills or rivers.
- **Seven years.** One day can hold 750,000 strokes.
- **Days are UTC days,** three to five hours ahead of Brazil's clocks. A storm in the late evening falls on the next day.
- **No positions, no times of day, no currents** are used. The file also holds mean peak currents per cell, not used here.
- **Islands:** Fernando de Noronha and Trindade are not in the project's border for Brazil, so they are not on the map.
- `sample.csv` holds 1,000 strokes drawn at random from 2025 out of what `fetch.py` writes for its box, which is a rectangle around Brazil, so some rows are in neighbouring countries or at sea. Each row sits at its cell's centre at the start of its UTC day.

**Not checked:** how many strokes the network misses, and the grid against any Brazilian data. INPE's open map of ground lightning (see `source.json`) would be the first thing to compare with once its catalogue answers.

FLASHMAP: Vrije Universiteit Amsterdam and University of East Anglia, CC BY 4.0, https://zenodo.org/records/18925362 . WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
