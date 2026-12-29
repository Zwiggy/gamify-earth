# Mali: what does lightning prefer?
The data is a count per day in cells of about 28 km (27.8 km north-south, 25.2 to 27.3 km east-west in Mali), so it cannot see a mast. It can see things 30 km wide or more. So the test asks three things: does ground lightning follow the step from the Sahara in the north to the wet south, and is that step with latitude and not just somewhere in the country? Does the Inner Niger Delta, the great floodplain of the Niger, get a different amount of lightning from the land around it? And does Bamako, the capital?

**Method:** `test.py` does all of it, on ground strokes 2019-2025, and then the same on WGLC (WWLLN network), a second network.
- North to south: strokes per km² in bands of one degree of latitude, Malian cells only. Then a control: at 1,000 random places in Mali, a circle of 25 km against the same circle moved 100 km north, south, east and west.
- **The Inner Niger Delta is outlined by hand**: a polygon of seven corners, typed in from a general map of the Delta, from south of Ké-Macina to south of Timbuktu (`DELTA` in `test.py`). It is not drawn from flood data, and the real flooded area changes from year to year. Natural Earth's lakes (1:10 million) hold only one lake in it, Lake Débo, about 30 by 35 km, which is too small to test alone. The Delta's cells (58, 43,248 km²) are compared with the land cells 30 to 130 km from them (161, of them 153 in Mali). The Delta floods from about September to December, so it is also tested on June-August and on September-November.
- Bamako: the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away.

Land around may be in a neighbouring country but is never sea. 1.00 means no different. The range (95 %) comes from resampling the seven years 2,000 times; it only covers the difference between years.

## North to south

| Band | Cells | Strokes per km² a year | Lowest and highest year | Strokes per cell a year (middle cell) | WGLC per km² a year | WGLC strokes per cell a year (middle cell) | WGLC share |
|---|---|---|---|---|---|---|---|
| 10-11 N | 26 | 9.852 | 8.30-11.68 | 6552 | 1.8864 | 1232.4 | 0.191 |
| 11-12 N | 54 | 9.387 | 8.02-12.01 | 6780 | 1.5910 | 1091.7 | 0.169 |
| 12-13 N | 106 | 8.175 | 6.44-10.15 | 5775 | 1.0779 | 804.3 | 0.132 |
| 13-14 N | 134 | 6.315 | 4.69-7.89 | 4563 | 0.7871 | 584.4 | 0.125 |
| 14-15 N | 165 | 4.374 | 3.32-5.92 | 3184 | 0.5387 | 396.6 | 0.123 |
| 15-16 N | 184 | 3.167 | 1.92-3.87 | 2291 | 0.3828 | 272.1 | 0.121 |
| 16-17 N | 156 | 2.406 | 1.34-3.21 | 1675 | 0.2937 | 214.8 | 0.122 |
| 17-18 N | 160 | 1.449 | 0.76-2.03 | 1025 | 0.1954 | 142.5 | 0.135 |
| 18-19 N | 161 | 1.044 | 0.61-1.50 | 682 | 0.1517 | 104.7 | 0.145 |
| 19-20 N | 146 | 0.774 | 0.52-1.33 | 484 | 0.1163 | 84.7 | 0.150 |
| 20-21 N | 123 | 0.526 | 0.28-0.97 | 251 | 0.0911 | 53.3 | 0.173 |
| 21-22 N | 108 | 0.365 | 0.16-0.71 | 255 | 0.0628 | 43.3 | 0.172 |
| 22-23 N | 84 | 0.349 | 0.13-0.76 | 226 | 0.0601 | 39.1 | 0.172 |
| 23-24 N | 64 | 0.210 | 0.07-0.47 | 137 | 0.0342 | 22.8 | 0.163 |
| 24-25 N | 39 | 0.194 | 0.09-0.47 | 118 | 0.0302 | 21.5 | 0.156 |

North of 20 N has 0.042 times the strokes per km² of south of 13 N here, 0.047 in WGLC. Over the Malian cells, the logarithm of the density correlates -0.94 with latitude in both networks, and -0.31 with longitude in both.

**The control, and it decides the reading.** A circle of 25 km moved 100 km, over the circle at the place, at 1,000 random places in Mali:

| Moved 100 km | 2.5 % | 5 % | 25 % | 50 % | 75 % | 95 % | 97.5 % | Share above 1 |
|---|---|---|---|---|---|---|---|---|
| North | 0.38 | 0.44 | 0.62 | 0.76 | 0.90 | 1.29 | 1.74 | 0.157 |
| South | 0.54 | 0.68 | 1.06 | 1.29 | 1.59 | 2.20 | 2.46 | 0.797 |
| East | 0.54 | 0.65 | 0.88 | 1.03 | 1.23 | 1.70 | 1.90 | 0.542 |
| West | 0.56 | 0.61 | 0.80 | 0.97 | 1.15 | 1.53 | 1.77 | 0.448 |
| North (WGLC) | 0.39 | 0.45 | 0.62 | 0.74 | 0.90 | 1.32 | 1.58 | 0.165 |
| South (WGLC) | 0.53 | 0.66 | 1.07 | 1.28 | 1.57 | 2.06 | 2.35 | 0.814 |
| East (WGLC) | 0.54 | 0.64 | 0.87 | 1.04 | 1.24 | 1.68 | 1.83 | 0.553 |
| West (WGLC) | 0.54 | 0.58 | 0.80 | 0.95 | 1.12 | 1.42 | 1.57 | 0.419 |

## The Inner Niger Delta (outlined by hand)

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Inner Niger Delta, all months | 58 | 3.772 | 161 | 3.590 | 1.051 | 0.973-1.144 | 3 of 7 |
| June-August (before the flood) | 58 | 2.957 | 161 | 2.740 | 1.079 | 0.970-1.195 | 5 of 7 |
| September-November (the flood) | 58 | 0.686 | 161 | 0.683 | 1.003 | 0.931-1.082 | 2 of 7 |
| WGLC, all months | 58 | 0.482 | 161 | 0.476 | 1.014 | 0.925-1.095 | 3 of 7 |
| WGLC, June-August | 58 | 0.362 | 161 | 0.343 | 1.055 | 0.942-1.169 | 3 of 7 |
| WGLC, September-November | 58 | 0.097 | 161 | 0.097 | 1.000 | 0.911-1.094 | 4 of 7 |

Controls: the Delta's patch of cells moved to 1,000 random places in Mali, and to 1,000 random places at the Delta's latitude (its middle at 14.69-15.69 N):

| The patch moved to | 2.5 % | 50 % | 97.5 % | Random places as far from 1 as the Delta, same side |
|---|---|---|---|---|
| Anywhere in Mali, all months | 0.59 | 0.97 | 1.47 | 318 of 1000 |
| Anywhere, June-August | 0.60 | 1.00 | 1.49 | 302 of 1000 |
| Anywhere, September-November | 0.49 | 0.96 | 1.66 | 430 of 1000 |
| The Delta's latitude, all months | 0.86 | 0.97 | 1.24 | 228 of 1000 |
| The Delta's latitude, June-August | 0.88 | 1.00 | 1.15 | 150 of 1000 |
| The Delta's latitude, September-November | 0.76 | 0.97 | 1.80 | 435 of 1000 |
| The Delta's latitude, WGLC, all months | 0.82 | 0.95 | 1.19 | 214 of 1000 |
| The Delta's latitude, WGLC, June-August | 0.87 | 0.99 | 1.12 | 189 of 1000 |
| The Delta's latitude, WGLC, September-November | 0.72 | 0.92 | 1.63 | 284 of 1000 |

## Bamako

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Bamako | 2 | 6.642 | 86 | 7.856 | 0.845 | 0.782-0.908 | 0 of 7 |
| Bamako (WGLC) | 2 | 0.834 | 86 | 1.007 | 0.828 | 0.720-0.937 | 1 of 7 |

| Random places | 2.5 % | 5 % | 25 % | 50 % | 75 % | 95 % | 97.5 % | As low as Bamako |
|---|---|---|---|---|---|---|---|---|
| Anywhere in Mali | 0.59 | 0.67 | 0.86 | 0.95 | 1.07 | 1.30 | 1.36 | 233 of 1000 |
| Within half a degree of Bamako's latitude | 0.82 | 0.85 | 0.92 | 0.99 | 1.07 | 1.20 | 1.26 | 51 of 1000 |
| Anywhere in Mali (WGLC) | 0.61 | 0.68 | 0.85 | 0.96 | 1.07 | 1.30 | 1.42 | 203 of 1000 |
| Within half a degree of Bamako's latitude (WGLC) | 0.79 | 0.83 | 0.91 | 0.97 | 1.03 | 1.13 | 1.26 | 53 of 1000 |

**Reading:**
- **Ground lightning falls steadily from the wet south to the Sahara, in both networks.** From 9.85 strokes per km² a year at 10-11 N to 0.19 at 24-25 N here, and from 1.89 to 0.030 in WGLC. North of 20 N gets about a twentieth of what the south gets (0.042 here, 0.047 in WGLC). The control shows the change is with latitude: a circle moved 100 km north has fewer strokes at 843 of 1,000 places (middle 0.76), moved south more at 797 of 1,000 (middle 1.29), while moved east or west it is above 1 at about half the places (0.542 and 0.448; middles 1.03 and 0.97). WGLC gives nearly the same figures.
- **The step is steepest in the middle of the country.** Band by band the density falls by roughly a quarter or more with each degree north from 12 N to 22 N, and much less in the far south (9.85, 9.39 and 8.18 from 10 N to 13 N); north of 21 N the bands are uneven (0.365, 0.349, 0.210, 0.194).
- **WGLC draws the step a little flatter at both ends.** Its share of this grid is 0.121 to 0.125 from 13 N to 17 N, but 0.191 at 10-11 N and 0.156 to 0.173 north of 20 N. Which network is right cannot be told from here; see also `quality.md` on how the north moves over the years.
- **The Inner Niger Delta shows nothing.** It has 1.05 times the land around it here, 1.01 in WGLC, and the range covers 1. Moved to random places at its own latitude, the same patch is as high or higher at 228 of 1,000; anywhere in Mali, at 318 of 1,000. In the flood months it has 1.00 times the land around it in both networks. Before the flood, 1.08 here (5 of 7 years above 1) and 1.06 in WGLC, but 150 and 189 of 1,000 random places at its latitude are as high, so this too is within chance.
- **Bamako is a little darker than the land around it, at the edge of chance.** 0.85 times the land around, below 1 in every year, and 0.83 in WGLC. Against random places anywhere in Mali that is ordinary (233 of 1,000 as low). Against random places at Bamako's latitude it is near the edge: 51 of 1,000 as low here, 53 in WGLC. Both networks agree, so it is not one network's error, but it does not stand out clearly from chance, and it cannot be put on the city (below).

**What could mislead:**
- **The Delta's outline is drawn by hand**, as seven corners from a general map, not from flood data. A different outline, or the area that really flooded in each year, could give a different figure. The Delta's lakes and channels fill only part of its cells.
- **Desert cells hold few strokes.** North of 20 N the middle cell gets 118 to 255 strokes a year here and 21.5 to 53.3 in WGLC, and in each band the lowest and the highest year differ by three and a half to seven times (0.28 to 0.97 at 20-21 N, 0.07 to 0.47 at 23-24 N). The band figures in the north are averages over many cells and hold; single desert cells, and the moved circles in the desert, are noisy. That noise widens the controls; it does not make the step from north to south.
- **Latitude is not the cause.** It stands for the rains that reach further north in some years than in others, and for the desert. The test cannot tell these apart.
- **What else could make Bamako dark:** it lies in the Niger valley under the Manding plateau, so the land around it is partly higher ground; its ring reaches into Guinea to the south-west, and the land around it changes east to west as well as north to south. Only two cells have their centre within 25 km of the city centre, and they also hold countryside and the river. The test does not show that the city does anything.
- **Seven years,** and one network for the map. The Delta and Bamako tests are on all months; Mali's season is June to September (see `quality.md`).

Borders and sea: the project's borders (Natural Earth); a sea cell is one whose centre is inside no country. Bamako's centre (12.65 N, 8.0 W) and the Delta's seven corners: typed in by hand. Lake Débo: Natural Earth lakes, 1:10 million. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
