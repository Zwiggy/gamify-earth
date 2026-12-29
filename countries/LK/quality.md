# Sri Lanka: how good is the data?
Checked 2026-12-28. The map covers the whole country, from a world grid: ground strokes per day and 0.25 degree cell (FLASHMAP, from Vaisala's GLD360 network), 2019-2025. No open lightning data from Sri Lanka could be found to judge it against (see `source.json`), so it is checked against itself and against a second world grid, WGLC (WWLLN network). `check.py` does all of it; the figures below are what it prints.

**Sri Lanka is small for this grid.** A cell is about 28 by 28 km, and only 86 cells have their centre inside the country (65,855 km²). So every figure below rests on few cells: a region is 4 to 34 cells, a town 2. One cell can move a regional figure, and nothing smaller than a cell can be seen.

- **Nothing is missing or cut short.** The file is 2,187,188,969 bytes and its MD5 sum matches the one Zenodo lists. All 2,557 days are there. The counts are whole numbers and none is negative. No cell inside the country is empty over the seven years.
- **The whole country is on the map.** The box (79.5 to 82 E, 5.75 to 10 N) holds all three rings of the project's border: the main island, Mannar Island and the islands west of Jaffna. The two small islands have no cell centre inside them, so `grid.py` keeps the 0.1 degree cells whose centre is inside the border and also every cell the border line passes through, as for Papua New Guinea: 609 cells with strokes, 541 by their centre and 68 more on the line, with 5.8 million strokes. The border cells also hold some sea. The figures below use the 86 quarter-degree cells whose centre is inside, so the two small islands are left out of them, but not out of the map.
- **Quiet days fall in the quiet months, not as holes.** 471 days have no ground stroke anywhere in Sri Lanka: 81 in January, 82 in February, 46 in March, 9 in April, 16 in May, 38 in June, 67 in July, 41 in August, 24 in September, 24 in October, 12 in November, 31 in December (over seven years). The longest run without a stroke is 19 days. No day is missing from the file.
- **The busiest day is in both networks.** 1 June 2024 had 60,035 strokes and the next day 35,673; the days before had 2,686 and 3,988. June 2024 has 1.52 strokes per km² here against 0.19 to 0.52 in other Junes, and 0.157 in WGLC against 0.013 to 0.032. So it is a real storm, not a fault of one network. The most in one cell on one day, in the box, was 13,390.
- **The amount:** 5.5 million ground strokes in seven years, 11.9 per km² per year. The middle cell has 10.3; one cell in twenty has under 4.7 and one in twenty over 22.5. The busiest cells are a column at 80.1 E from 6.4 to 7.1 N, just inland of the west coast (23.7 to 41.3 per km² per year; the top one at 6.9 N 80.1 E), and one on the coast at 6.9 N 79.9 E (22.7).
- **The dark places are dark in both networks.** The darkest cells are three in the hills (6.9 N 80.6 E, 7.1 N 80.9 E, 6.9 N 80.9 E: 3.37 to 3.84 per km² per year), one on the east coast (7.1 N 81.9 E, 3.41, partly sea) and one in the north (9.6 N 80.4 E, 4.74). WGLC has 0.26 to 0.52 in the same cells, against 1.15 for the whole country. The four cells of the hill patch (6.75 to 7.25 N, 80.5 to 81 E) have 3.95 here and 0.31 in WGLC, a share of 0.078, a little below the country's. So the dark hills are not a hole in one network.
- **The pattern mostly holds from year to year.** Each single year's map correlates 0.87 to 0.95 with the seven-year map, except 2022 (0.69) and 2025 (0.63). With 86 cells, one stormy season can move the bright spots.
- **Years differ.** Strokes per km²: 14.4 in 2019, 11.7, 10.7, 10.5, 12.0, 10.7 and 13.4 in 2025. WGLC: 1.20, 0.88, 0.97, 1.05, 1.33, 1.24 and 1.35.
- **The second world grid sees the same map, at about a tenth of the scale.** WGLC has 1.15 strokes per km² per year against 11.9 here. Over the 86 cells the two maps correlate 0.93 (0.78 to 0.94 by year, lowest in 2025). The 84 monthly totals correlate 0.88.
- **WGLC's share drifts upward.** By year it is 0.08, 0.08, 0.09, 0.10, 0.11, 0.12 and 0.10: WGLC finds half as much again, relative to this grid, in 2024 as in 2019. The drift is in every region below, so it is a change in one of the two networks over time, not in one place. Which one cannot be told from here, so years should be compared with care.
- **The regions agree, with one slant.** By cell centre:

  | Region | Cells | Here, per km² a year | WGLC | Share |
  |---|---|---|---|---|
  | The north, north of 8.75 N | 11 | 10.58 | 0.79 | 0.075 |
  | The north-central and east dry zone, 7.5 to 8.75 N | 34 | 9.63 | 0.90 | 0.094 |
  | The wet south-west, south of 7.5 N and west of 80.5 E | 14 | 22.51 | 2.47 | 0.110 |
  | The hills and the south below them, south of 7.5 N, 80.5 to 81 E | 12 | 8.04 | 0.80 | 0.099 |
  | The south-east and east, south of 7.5 N and east of 81 E | 15 | 11.19 | 1.01 | 0.090 |
  | The coast: cells next to a cell centred outside the border | 31 | 10.72 | 1.22 | 0.114 |
  | The rest, further inland | 55 | 12.57 | 1.11 | 0.088 |

  Both put the wet south-west far above the rest. But WGLC finds relatively more on the coast (share 0.114) than inland (0.088), in every year, and relatively less in the north (0.075). So this grid makes the coast look darker against the inland than WGLC does; `test.md` shows the two networks disagree there. Which one is right cannot be told from here.
- **The season has two peaks, in both networks, and they fall between the monsoons.** April is the biggest month here (30 % of the year, 3.57 strokes per km²) and in WGLC (24.5 %). The second peak is October and November: 12.2 % and 10.9 % here, 12.2 % and 16.1 % in WGLC. May (13.1 %, 10.1 %) and March (10.3 %, 10.5 %) are next. The south-west monsoon months, June to September, hold 3.9 % to 4.8 % each here, and January and February 1.3 % and 2.2 %. Share of the year by month:

  | | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|
  | FLASHMAP | 1.3 % | 2.2 % | 10.3 % | 30.0 % | 13.1 % | 4.2 % | 3.9 % | 4.4 % | 4.8 % | 12.2 % | 10.9 % | 2.5 % |
  | WGLC | 3.0 % | 3.3 % | 10.5 % | 24.5 % | 10.1 % | 3.6 % | 2.6 % | 4.8 % | 3.6 % | 12.2 % | 16.1 % | 5.8 % |

  April is the biggest month in every year here, and in WGLC in every year but 2020 (November). March to May and October to November together hold 0.65 to 0.85 of each year here, 0.61 to 0.82 in WGLC. WGLC's share of this grid moves with the calendar month, from 0.06 in July to 0.23 in January: WGLC finds relatively more in the north-east monsoon months.
- **The end of 2025: a weak sign at most.** Doing Zambia from the same file showed far fewer strokes over Africa and Europe from about 21 October 2025. Over Sri Lanka, November 2025 is ordinary (1.02 strokes per km²; earlier Novembers 0.49 to 2.66), and so is December 2025 (0.28; earlier 0.20 to 0.51). WGLC has its highest November of the seven years in 2025 (0.282; earlier 0.082 to 0.273), and its share of this grid in the two months together is the highest (0.274; earlier 0.114 to 0.229). That could mean this grid is a little short at the end of 2025, or that WGLC's upward drift goes on. The two months hold 1.6 % of the seven-year total, so the map would hardly change either way.
- **Coarse.** Shared out on this project's 0.1 degree grid the map shows blocks of two or three cells. Nothing can be said about single towns, hills or rivers.
- **Seven years.** One day can hold 60,000 strokes, and one cell on one day 13,390.
- **Days are UTC days,** five and a half hours behind Sri Lanka's clocks. A UTC day starts at 5.30 in the morning local time, so a storm after midnight and before 5.30 is counted on the day before.
- **No positions, no times of day, no currents** are used. The file also holds mean peak currents per cell, not used here.
- `sample.csv` holds 1,000 strokes drawn at random from 2025 out of what `fetch.py` writes for its box, which is a rectangle around Sri Lanka, so some rows are at sea. Each row sits at its cell's centre at the start of its UTC day.

**Not checked:** how many strokes the network misses, and the grid against any data from Sri Lanka. The Department of Meteorology shows the last 24 hours of located strokes on its site, but keeps no open archive and does not allow automated collection (see `source.json`); its data would be the first thing to compare with, if it is ever opened.

FLASHMAP: Vrije Universiteit Amsterdam and University of East Anglia, CC BY 4.0, https://zenodo.org/records/18925362 . WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
