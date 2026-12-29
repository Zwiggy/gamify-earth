# Mauritania: what does lightning prefer?
The data is a count per day in cells of about 28 km (27.8 km north-south, 24.7 to 26.9 km east-west in Mauritania), so it cannot see a mast. It can see things 30 km wide or more. So the test asks four things: does ground lightning follow the step from the Sahara in the north to the Senegal valley in the south, and is that step with latitude and not just somewhere in the country? Is the Atlantic coast different from the land inland and from the sea just offshore? Does the Senegal river valley get a different amount of lightning from the land around it? And does Nouakchott, the capital?

**Method:** `test.py` does all of it, on ground strokes 2019-2025, and then the same on WGLC (WWLLN network), a second network. All splits (bands, distances, regions) were chosen before the results were seen.
- North to south: strokes per km² in bands of one degree of latitude, Mauritanian cells only, and the change per degree from a straight line fitted to the logarithm of the density. Then a control: at 1,000 random places in Mauritania, a circle of 25 km against the same circle moved 100 km north, south, east and west.
- The coast, in bands of latitude (16-18, 18-20, 20-21 N) and as a whole (16-21 N). "Coastal" cells are Mauritanian cells whose centre is at most 30 km from the centre of a sea cell; "inland" cells are Mauritanian cells 60 to 160 km from the sea; "offshore" cells are sea cells at most 30 km from a Mauritanian cell. A sea cell is one whose centre is inside no country. Two comparisons: coastal against inland, and offshore against coastal. **Control, made-up coasts:** the same sets of cells moved east by every whole number of cells that puts all of them on land (and up or down by at most two cells), so that each made-up coast is a line drawn on land at about the same latitude. That gives about 200 made-up coasts per comparison, not 1,000: the land east of the coast at the same latitude has room for only so many.
- **The Senegal river valley is outlined by a simple rule:** the land cells whose centre is within 20 km of the project's border with Senegal, which follows the river from its mouth (16.5 W) to the Mali border near Bakel (12.3 W). That takes in both banks: 34 cells, 20 of them in Mauritania, 25,252 km². They are compared with the land cells 30 to 130 km from them (173, of them 72 in Mauritania). Controls: the same patch moved to 1,000 random places in Mauritania, and to 1,000 random places at the valley's latitude (its middle within half a degree of 16.01 N). It is also tested on July-October, the rains.
- Nouakchott: the land cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away. Controls: the same at 1,000 random places in Mauritania, at 1,000 within half a degree of Nouakchott's latitude, and at 1,000 on the coast (a sea cell centre within 30 km).

Land around may be in a neighbouring country but is never sea. 1.00 means no different. The range (95 %) comes from resampling the seven years 2,000 times; it only covers the difference between years. Natural Earth's lakes (1:10 million) hold no lake in Mauritania, so no lake is tested.

## North to south

| Band | Cells | Strokes per km² a year | Lowest and highest year | Strokes per cell a year (middle cell) | WGLC per km² a year | WGLC strokes per cell a year (middle cell) | WGLC share |
|---|---|---|---|---|---|---|---|
| 14-15 N | 2 | 2.789 | 1.56-4.33 | 2083 | 0.3403 | 254.2 | 0.122 |
| 15-16 N | 72 | 2.689 | 2.01-3.79 | 1980 | 0.3088 | 222.4 | 0.115 |
| 16-17 N | 151 | 1.999 | 1.24-3.29 | 1443 | 0.2199 | 163.6 | 0.110 |
| 17-18 N | 166 | 1.001 | 0.61-1.57 | 714 | 0.1114 | 77.6 | 0.111 |
| 18-19 N | 164 | 0.568 | 0.35-0.93 | 363 | 0.0685 | 50.1 | 0.121 |
| 19-20 N | 165 | 0.421 | 0.14-0.66 | 292 | 0.0516 | 32.1 | 0.122 |
| 20-21 N | 167 | 0.366 | 0.21-0.55 | 211 | 0.0403 | 26.3 | 0.110 |
| 21-22 N | 124 | 0.307 | 0.11-0.63 | 204 | 0.0399 | 28.1 | 0.130 |
| 22-23 N | 109 | 0.207 | 0.08-0.44 | 148 | 0.0300 | 22.1 | 0.145 |
| 23-24 N | 92 | 0.226 | 0.10-0.43 | 156 | 0.0241 | 16.3 | 0.107 |
| 24-25 N | 88 | 0.178 | 0.09-0.34 | 112 | 0.0218 | 14.6 | 0.123 |
| 25-26 N | 102 | 0.145 | 0.04-0.32 | 92 | 0.0158 | 9.6 | 0.109 |
| 26-27 N | 22 | 0.105 | 0.04-0.27 | 68 | 0.0175 | 12.0 | 0.167 |
| 27-28 N | 1 | 0.156 | 0.02-0.54 | 108 | 0.0167 | 11.5 | 0.107 |

North of 22 N has 0.083 times the strokes per km² of south of 17 N here, 0.091 in WGLC. Over the Mauritanian cells, the logarithm of the density correlates -0.85 with latitude here and -0.84 in WGLC, and -0.14 and -0.11 with longitude. Fitted as a straight line on the logarithm, the density is multiplied by 0.76 for each degree north here and 0.75 in WGLC; 0.58 and 0.59 from 14 to 20 N, and 0.85 and 0.83 from 20 to 28 N.

**The control, and it decides the reading.** A circle of 25 km moved 100 km, over the circle at the place, at 1,000 random places in Mauritania:

| Moved 100 km | 2.5 % | 5 % | 25 % | 50 % | 75 % | 95 % | 97.5 % | Share above 1 |
|---|---|---|---|---|---|---|---|---|
| North | 0.34 | 0.37 | 0.56 | 0.78 | 1.12 | 1.75 | 2.01 | 0.309 |
| South | 0.53 | 0.60 | 1.01 | 1.34 | 1.83 | 2.82 | 3.05 | 0.756 |
| East | 0.45 | 0.53 | 0.81 | 1.00 | 1.26 | 1.74 | 2.06 | 0.503 |
| West | 0.44 | 0.50 | 0.75 | 0.99 | 1.25 | 1.79 | 2.08 | 0.489 |
| North (WGLC) | 0.32 | 0.38 | 0.57 | 0.77 | 1.15 | 1.82 | 2.09 | 0.333 |
| South (WGLC) | 0.51 | 0.59 | 1.00 | 1.39 | 1.80 | 2.82 | 3.26 | 0.750 |
| East (WGLC) | 0.38 | 0.50 | 0.80 | 1.03 | 1.30 | 2.08 | 2.48 | 0.530 |
| West (WGLC) | 0.39 | 0.45 | 0.71 | 0.94 | 1.23 | 2.13 | 2.56 | 0.430 |

## The coast

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the cells around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| 16-18 N, coastal over inland | 7 | 0.818 | 23 | 0.896 | 0.913 | 0.705-1.271 | 2 of 7 |
| 16-18 N, coastal over inland (WGLC) | 7 | 0.072 | 23 | 0.096 | 0.754 | 0.648-0.861 | 2 of 7 |
| 18-20 N, coastal over inland | 8 | 0.267 | 31 | 0.460 | 0.581 | 0.453-0.692 | 0 of 7 |
| 18-20 N, coastal over inland (WGLC) | 8 | 0.036 | 31 | 0.060 | 0.603 | 0.376-1.003 | 2 of 7 |
| 20-21 N, coastal over inland | 4 | 0.174 | 16 | 0.503 | 0.346 | 0.238-0.497 | 0 of 7 |
| 20-21 N, coastal over inland (WGLC) | 4 | 0.028 | 16 | 0.050 | 0.568 | 0.319-0.861 | 1 of 7 |
| 16-21 N, coastal over inland | 19 | 0.452 | 70 | 0.614 | 0.737 | 0.614-0.858 | 1 of 7 |
| 16-21 N, coastal over inland (WGLC) | 19 | 0.048 | 70 | 0.070 | 0.689 | 0.572-0.860 | 1 of 7 |
| 16-18 N, offshore over coastal | 7 | 0.657 | 7 | 0.818 | 0.804 | 0.661-0.976 | 2 of 7 |
| 16-18 N, offshore over coastal (WGLC) | 7 | 0.087 | 7 | 0.072 | 1.203 | 0.998-1.378 | 6 of 7 |
| 18-20 N, offshore over coastal | 8 | 0.240 | 8 | 0.267 | 0.899 | 0.624-1.223 | 2 of 7 |
| 18-20 N, offshore over coastal (WGLC) | 8 | 0.041 | 8 | 0.036 | 1.123 | 0.626-1.578 | 2 of 7 |
| 20-21 N, offshore over coastal | 4 | 0.099 | 4 | 0.174 | 0.566 | 0.430-0.755 | 1 of 7 |
| 20-21 N, offshore over coastal (WGLC) | 4 | 0.023 | 4 | 0.028 | 0.794 | 0.676-1.149 | 2 of 7 |
| 16-21 N, offshore over coastal | 19 | 0.366 | 19 | 0.452 | 0.808 | 0.661-0.989 | 2 of 7 |
| 16-21 N, offshore over coastal (WGLC) | 19 | 0.054 | 19 | 0.048 | 1.127 | 0.923-1.379 | 4 of 7 |

Made-up coasts on land (the same cells moved east, at about the same latitude):

| Comparison | Made-up coasts | 2.5 % | 50 % | 97.5 % | Made-up coasts as far from 1 as the real one, same side |
|---|---|---|---|---|---|
| 16-18 N, coastal over inland | 203 | 0.73 | 1.05 | 1.61 | 42 |
| 16-18 N, coastal over inland (WGLC) | 203 | 0.69 | 1.05 | 1.60 | 12 |
| 18-20 N, coastal over inland | 202 | 0.64 | 1.04 | 1.45 | 1 |
| 18-20 N, coastal over inland (WGLC) | 202 | 0.61 | 1.03 | 1.47 | 4 |
| 20-21 N, coastal over inland | 203 | 0.53 | 0.99 | 2.06 | 0 |
| 20-21 N, coastal over inland (WGLC) | 203 | 0.54 | 0.96 | 2.05 | 8 |
| 16-21 N, coastal over inland | 202 | 0.80 | 1.11 | 1.49 | 2 |
| 16-21 N, coastal over inland (WGLC) | 202 | 0.80 | 1.07 | 1.52 | 0 |
| 16-18 N, offshore over coastal | 206 | 0.86 | 0.99 | 1.22 | 0 |
| 16-18 N, offshore over coastal (WGLC) | 206 | 0.80 | 0.98 | 1.26 | 9 (as high) |
| 18-20 N, offshore over coastal | 203 | 0.79 | 1.00 | 1.25 | 35 |
| 18-20 N, offshore over coastal (WGLC) | 203 | 0.74 | 1.00 | 1.38 | 49 (as high) |
| 20-21 N, offshore over coastal | 206 | 0.68 | 1.00 | 1.33 | 0 |
| 20-21 N, offshore over coastal (WGLC) | 206 | 0.65 | 0.98 | 1.49 | 27 |
| 16-21 N, offshore over coastal | 202 | 0.87 | 0.99 | 1.13 | 0 |
| 16-21 N, offshore over coastal (WGLC) | 202 | 0.82 | 0.99 | 1.22 | 17 (as high) |

## The Senegal river valley (outlined by a simple rule)

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Senegal valley, all months | 34 | 1.551 | 173 | 2.203 | 0.704 | 0.658-0.758 | 0 of 7 |
| Senegal valley, July-October | 34 | 1.446 | 173 | 1.936 | 0.747 | 0.693-0.810 | 0 of 7 |
| Senegal valley, all months (WGLC) | 34 | 0.208 | 173 | 0.278 | 0.747 | 0.659-0.854 | 0 of 7 |
| Senegal valley, July-October (WGLC) | 34 | 0.188 | 173 | 0.244 | 0.769 | 0.672-0.884 | 1 of 7 |

| The patch moved to | 2.5 % | 50 % | 97.5 % | Random places as low as the valley |
|---|---|---|---|---|
| Anywhere in Mauritania, all months (676 different positions) | 0.64 | 0.92 | 1.16 | 87 of 1000 |
| Anywhere, July-October | 0.62 | 0.92 | 1.21 | 149 of 1000 |
| Anywhere, WGLC, all months | 0.65 | 0.90 | 1.17 | 112 of 1000 |
| Anywhere, WGLC, July-October | 0.61 | 0.89 | 1.20 | 202 of 1000 |
| The valley's latitude, 15.51-16.51 N, all months (161 different positions) | 0.80 | 0.94 | 1.08 | 0 of 1000 |
| The valley's latitude, July-October | 0.85 | 1.00 | 1.14 | 0 of 1000 |
| The valley's latitude, WGLC, all months | 0.84 | 0.92 | 1.00 | 0 of 1000 |
| The valley's latitude, WGLC, July-October | 0.87 | 0.96 | 1.06 | 0 of 1000 |

## Nouakchott

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Nouakchott | 1 | 0.227 | 52 | 0.596 | 0.381 | 0.267-0.484 | 0 of 7 |
| Nouakchott (WGLC) | 1 | 0.029 | 52 | 0.068 | 0.435 | 0.228-0.786 | 2 of 7 |

| Random places | 2.5 % | 5 % | 25 % | 50 % | 75 % | 95 % | 97.5 % | As low as Nouakchott |
|---|---|---|---|---|---|---|---|---|
| Anywhere in Mauritania | 0.53 | 0.57 | 0.76 | 0.91 | 1.08 | 1.50 | 1.64 | 1 of 1000 |
| Within half a degree of Nouakchott's latitude | 0.48 | 0.54 | 0.71 | 0.80 | 0.96 | 1.21 | 1.31 | 0 of 1000 |
| On the coast | 0.38 | 0.41 | 0.55 | 0.65 | 0.80 | 0.99 | 1.08 | 24 of 1000 |
| Anywhere in Mauritania (WGLC) | 0.45 | 0.53 | 0.74 | 0.92 | 1.11 | 1.49 | 1.64 | 23 of 1000 |
| Within half a degree of Nouakchott's latitude (WGLC) | 0.46 | 0.54 | 0.73 | 0.85 | 0.97 | 1.22 | 1.32 | 22 of 1000 |
| On the coast (WGLC) | 0.45 | 0.48 | 0.59 | 0.69 | 0.79 | 0.99 | 1.03 | 18 of 1000 |

**Reading:**
- **Ground lightning falls steadily from the Senegal valley to the far north, in both networks.** From 2.69 strokes per km² a year at 15-16 N to 0.10 to 0.16 north of 26 N here, and from 0.309 to 0.017 in WGLC. Over the whole country the density is multiplied by about 0.76 for each degree north (0.75 in WGLC), close to the 0.70 per degree that Mali, Niger and Chad found. The fall is steeper in the south (0.58 per degree from 14 to 20 N) than in the north (0.85 per degree from 20 to 28 N). The control shows the change is with latitude: a circle moved 100 km north has fewer strokes at 691 of 1,000 places (middle 0.78), moved south more at 756 of 1,000 (middle 1.34), while moved east or west it is above 1 at about half the places (0.503 and 0.489; middles 1.00 and 0.99). WGLC gives nearly the same figures. The spread is wide because desert circles hold few strokes.
- **The coast is darker than the land inland, in both networks, and more so further north.** Over the whole coast, 16-21 N, the coastal cells have 0.74 times the strokes per km² of the cells 60-160 km inland (0.69 in WGLC); only 2 of 202 made-up coasts on land are as low here, none in WGLC. By band: at 16-18 N it shows nothing (0.91 here, 42 of 203 made-up coasts as low; 0.75 in WGLC, 12 of 203); at 18-20 N, 0.58 (1 of 202) and 0.60 in WGLC (4 of 202); at 20-21 N, 0.35 (none of 203) and 0.57 in WGLC (8 of 203). The bands hold only 4 to 8 coastal cells, so each band alone is weak; the whole coast is the firmer figure.
- **Over the sea just offshore, the two networks disagree.** Here the offshore cells have 0.81 times the coastal land (no made-up coast is as low); in WGLC they have 1.13 times (17 of 202 made-up coasts as high, so within chance). At 16-18 N it is 0.80 here and 1.20 in WGLC; at 20-21 N, 0.57 here and 0.79 in WGLC. So this grid sees less over the sea than over the coast, WGLC about the same or more. Either the sea really gets less lightning and WGLC sees the sea relatively better, or this grid sees the sea relatively worse; it cannot be told from here. Either way, a land-sea step in this grid's map at the coast may be partly the network.
- **The Senegal river valley is darker than the land around it, in both networks, and no place at its latitude is as dark.** 0.70 times the land around here, 0.75 in WGLC, below 1 in every year in both networks, and about the same in the rains (0.75 here and 0.77 in WGLC, below 1 in six of seven years). Moved to random places at its own latitude (161 different positions), the same patch is never as low, in either network; moved anywhere in Mauritania, 87 of 1,000 are as low here and 112 in WGLC, because anywhere includes the coast and the steep fall in the north. This is the clearest result of the test, but what it shows cannot be put on the river (below).
- **Nouakchott is darker than the land around it, but so is most of the coast.** Its one cell has 0.38 times the land 50-150 km around it here and 0.44 in WGLC. Against random places anywhere or at its latitude that is rare (0 to 1 of 1,000 here, 22 to 23 in WGLC). Against random places on the coast, which are dark too (middle 0.65 here, 0.69 in WGLC), it is at the edge: 24 of 1,000 as low here, 18 in WGLC. So most of the darkness belongs to the coast; what is left is at the edge of chance and rests on one cell.

**What could mislead:**
- **The valley is outlined by a simple rule** (20 km from the border line, on both banks), not from the river or its floodplain. Its land around reaches 130 km north into the drier Mauritanian side and 130 km south into the wetter Senegalese side; with the steep step from north to south (0.58 per degree here) an even ring around a strip is brighter than the strip, and the control at the valley's latitude takes that into account only as far as the land around the moved patches has the same shape as the valley's, which was not checked. The valley's west end reaches the coast at the river mouth, and the coast is dark. So the valley's darkness could be the river and its irrigated floodplain, or the shape of the step from north to south, or the coast at its west end; the test cannot tell these apart.
- **The coast:** coastal cells are cells whose centre is on land but within 30 km of the sea, so they also hold some sea; where one network sees the sea worse, the coast looks darker in it. That does not explain WGLC, which sees the sea as bright as the coast and the coast still darker than the inland. At 20-21 N the inland cells include the brighter patch around Akjoujt (see `quality.md`), so that band's figure is partly that patch. The cool Atlantic and the sea breeze could make the coast darker; the test does not show the cause.
- **Made-up coasts** are about 200 per comparison, not 1,000, and they overlap each other, so they are fewer independent checks than the number says.
- **Nouakchott is one cell** of about 28 km, holding the city, dunes and some sea. Its land around lies only to the east, north and south, inland, where the land is brighter. The test does not show that the city does anything.
- **Desert cells hold few strokes.** North of 22 N the middle cell gets 68 to 156 strokes a year here and 9.6 to 22.1 in WGLC, and the lowest and the highest year differ by roughly four to eight times (0.08 to 0.44 at 22-23 N, 0.04 to 0.32 at 25-26 N). Band figures are averages over many cells and hold; single desert cells, and the moved circles in the desert, are noisy. That noise widens the controls; it does not make the step from north to south.
- **Latitude is not the cause.** It stands for how far north the monsoon rains reach in each year, and for the desert. The test cannot tell these apart.
- **The networks disagree on single years** (see `quality.md`), so tests over seven years are safer than any single year. The range in the tables covers the difference between years, not between networks.
- **Seven years,** and one network for the map.

Borders and sea: the project's borders (Natural Earth); a sea cell is one whose centre is inside no country. Western Sahara is a separate country in those borders and counts as land around, not as Mauritania. Nouakchott's centre (18.08 N, 15.98 W): typed in by hand. The Senegal river: the project's border with Senegal. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
