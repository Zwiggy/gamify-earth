# Bolivia: how good is the data?
Checked 2026-12-28. The map covers the whole country, from a world grid: ground strokes per day and 0.25 degree cell (FLASHMAP, from Vaisala's GLD360 network), 2019-2025. No open Bolivian data could be found to judge it against (see `source.json`), so it is checked against itself and against a second world grid, WGLC (WWLLN network). `check.py` does all of it.

- **Nothing is missing or cut short.** The file is 2,187,188,969 bytes and its MD5 sum matches the one Zenodo lists. All 2,557 days are there. The counts are whole numbers and none is negative. No cell inside the country is empty over the seven years.
- **Quiet days look real, not like gaps.** On 266 days there was no ground stroke anywhere in Bolivia. The winter is quiet in both grids: June and July hold only 0.8 % and 0.7 % of the year's strokes here, and 0.7 % and 0.6 % in WGLC. No day is missing from the file, so these are days with a count of nought. The busiest day had 439,156 strokes (27 October 2022), most of them in the Amazon lowlands; the most in one cell on one day was 14,586.
- **The amount:** 59.5 million ground strokes in seven years, 7.8 per km² per year, over 1,475 quarter-degree cells (1,090,211 km²). The middle cell has 6.5; one cell in twenty has under 3.7 and one in twenty over 15.7.
- **One bright spot stands out.** The five busiest cells are together on the slope where the Andes meet the lowlands, north-east of Cochabamba (the Chapare): 16.9 to 17.4 S, 64.9 to 65.6 W, with 39.9 to 63.1 strokes per km² per year. WGLC puts the same five cells at the top of its own map (19.5 to 24.6).
- **The dark spots are in WGLC too.** The eight darkest cells here (1.6 to 2.2 per km² per year) are in the high Andes: by Cochabamba (17.4 S 65.9 and 66.1 W), south of the Chapare (17.9 to 18.1 S, 64.6 to 64.9 W), in the mountains east of Lake Titicaca (15.6 S 68.9 W, 15.9 S 68.4 W) and at 20.1 S 68.1 W, by the salt flats in the south-west. All eight are also among the darkest 2 % of cells in WGLC. Ranked cell by cell, the two maps correlate 0.87.
- **The map has no straight edges, empty stripes or holes** that would point to a fault. The dark areas are the ones WGLC also finds.
- **The pattern holds from year to year,** except in 2022. Each single year's map correlates 0.88 to 0.91 with the seven-year map, but 2022 only 0.74. The three busiest days of the seven years were all in 2022 (10 January, 27 October, 21 November), most of their strokes in the lowlands.
- **Years differ.** Strokes per km²: 7.6 in 2019, 8.1, 7.7, 8.8, 7.3, 9.1 and 6.0 in 2025. 2025 is the darkest year in this grid. Whether that is weather or the network cannot be told from here.

## Against the second network
- **WGLC sees the same map, at about three tenths of the scale.** WGLC has 2.33 strokes per km² per year against 7.79 here. Over the 1,475 cells the two maps correlate 0.93 (0.89 to 0.93 by year). The 84 monthly totals correlate 0.87.
- **WGLC's share drifts up a little over the years, not steadily:** 0.26 in 2019, then 0.28, 0.30, 0.34, 0.32, 0.28 and 0.33 in 2025. So the drop in 2025 is smaller in WGLC than here.
- **The two networks disagree most about the time of year.** WGLC's share of this grid is 0.36 in January and 0.42 in February, but 0.15 in September and 0.12 in October. In October this grid has 11.7 % of its year's strokes, WGLC only 4.9 %. This happens in every year: the share in September and October is 0.11 to 0.17, in December to February of the same year 0.29 to 0.42. It happens in every region too (October: 0.12 to 0.15 in all five). So each year WGLC's share in September and October is between a quarter and a half of its share in December to February: early in the storm season this grid finds many more ground strokes, compared with the rest of the year, than WGLC does. Which network is nearer the truth cannot be told from here.
- **By region,** cut by two lines typed in by hand in `check.py` (no height data was used, so the regions are rough):

| Region | Cells | FLASHMAP, per km² a year | WGLC | Share | Share by year | Maps correlate |
|---|---|---|---|---|---|---|
| Altiplano (the high plain) | 232 | 8.05 | 2.33 | 0.29 | 0.24-0.34 | 0.94 |
| Eastern Andes (includes the Chapare bright spot) | 316 | 11.91 | 3.63 | 0.31 | 0.26-0.39 | 0.94 |
| Amazon lowlands, north of 16.5 S | 592 | 6.51 | 2.05 | 0.31 | 0.27-0.36 | 0.88 |
| Middle lowlands, 16.5 S to 19 S | 238 | 6.12 | 1.73 | 0.28 | 0.20-0.38 | 0.91 |
| Chaco, south of 19 S | 97 | 5.85 | 1.36 | 0.23 | 0.19-0.30 | 0.87 |

- **The mountains are not seen worse than the lowlands.** The Altiplano and the eastern Andes have about the same share as the Amazon lowlands (0.29 and 0.31 against 0.31), and the two maps fit best there (0.94).
- **The Chaco is the one region with a lower share,** 0.23, and it is the lowest of the five in six of the seven years (not in 2021). The five cells where WGLC is lowest compared with this grid, for this country, are four in the south-east (20.4 to 21.9 S, 62.9 to 63.4 W, share 0.17 to 0.18) and one in the east (16.4 S 61.9 W, 0.18). The five where it is highest (0.48 to 0.54) are by the Chapare and Cochabamba. So either WGLC sees the south-east a little worse, or this grid sees it a little better. Which, cannot be told from here.
- **No region drifts on its own.** The share goes up and down from year to year in every region, but no region moves steadily away from the others.

## Limits
- **Coarse.** A source cell is about 28 km. Shared out on this project's grid the map shows blocks of two or three cells. Nothing can be said about single towns, hills or rivers.
- **Seven years.** One day can hold 440,000 strokes, so one season can change a cell's total.
- **Days are UTC days,** four hours ahead of Bolivia's clocks. A storm in the late evening falls on the next day.
- **No positions, no times of day, no currents** are used. The file also holds mean peak currents per cell, not used here.
- `sample.csv` holds 1,000 strokes drawn at random from 2025 out of what `fetch.py` writes for its box, which is a rectangle around Bolivia, so some rows are in Peru, Brazil, Paraguay, Argentina or Chile. Each row sits at its cell's centre at the start of its UTC day.

**Not checked:** how many strokes either network misses, and the grid against any Bolivian data. No Bolivian lightning data was found (see `source.json`).

FLASHMAP: Vrije Universiteit Amsterdam and University of East Anglia, CC BY 4.0, https://zenodo.org/records/18925362 . WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
