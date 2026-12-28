# Chad: what does lightning prefer?
The data is a count per day in cells of about 28 km (27.8 km north-south, 25.5 to 27.6 km east-west in Chad), so it cannot see a mast. It can see things 30 km wide or more. Chad runs from the Sahara to the wet savanna, so the test asks two things: how steeply does lightning fall from the south to the north, and is that Chad's own or the region's? And do Lake Chad, the Tibesti and Ennedi mountains and the biggest cities get a different amount of lightning from the land around them? `test.py` does all of it, on ground strokes 2019-2025, and then the same on WGLC (WWLLN network) as a second opinion.

## 1. From the Sahara to the south
Strokes per km² a year in bands of one degree of latitude (by cell centre), in Chad and, as the control, in the neighbours' land at the same latitudes (Libya, Niger, Nigeria, Cameroon, the Central African Republic and Sudan, inside the box read). "West half / east half" splits Chad's cells in each band at their middle longitude: it shows how much places at the same latitude differ.

| Band | Chad cells | FLASHMAP Chad | WGLC Chad | WGLC share | Neighbours' cells | FLASHMAP neighbours | WGLC neighbours | West half / east half, FLASHMAP | The same, WGLC | Years above the band to the north |
|---|---|---|---|---|---|---|---|---|---|---|
| 7-8 N | 12 | 8.113 | 0.7841 | 0.097 | 205 | 14.113 | 1.3012 | 0.95 | 0.91 | 2 of 7 |
| 8-9 N | 61 | 8.172 | 0.6827 | 0.084 | 142 | 12.896 | 1.1154 | 0.73 | 0.68 | 3 of 7 |
| 9-10 N | 105 | 8.182 | 0.6515 | 0.080 | 102 | 10.850 | 0.8575 | 0.57 | 0.57 | 2 of 7 |
| 10-11 N | 105 | 8.623 | 0.6542 | 0.076 | 115 | 7.529 | 0.5080 | 0.66 | 0.68 | 7 of 7 |
| 11-12 N | 124 | 6.592 | 0.4422 | 0.067 | 100 | 5.310 | 0.3269 | 0.67 | 0.69 | 7 of 7 |
| 12-13 N | 120 | 4.840 | 0.2851 | 0.059 | 103 | 4.797 | 0.2301 | 0.83 | 0.78 | 6 of 7 |
| 13-14 N | 135 | 4.046 | 0.2112 | 0.052 | 89 | 4.221 | 0.1852 | 0.84 | 0.80 | 7 of 7 |
| 14-15 N | 143 | 2.784 | 0.1545 | 0.056 | 81 | 2.580 | 0.1300 | 0.92 | 0.95 | 7 of 7 |
| 15-16 N | 145 | 1.588 | 0.0983 | 0.062 | 79 | 1.295 | 0.0829 | 0.83 | 0.90 | 7 of 7 |
| 16-17 N | 142 | 0.853 | 0.0510 | 0.060 | 82 | 0.588 | 0.0445 | 0.47 | 0.60 | 7 of 7 |
| 17-18 N | 136 | 0.556 | 0.0351 | 0.063 | 88 | 0.252 | 0.0194 | 0.64 | 0.77 | 7 of 7 |
| 18-19 N | 135 | 0.278 | 0.0219 | 0.079 | 89 | 0.158 | 0.0120 | 0.81 | 0.92 | 7 of 7 |
| 19-20 N | 128 | 0.229 | 0.0150 | 0.065 | 96 | 0.138 | 0.0113 | 1.31 | 1.11 | 1 of 7 |
| 20-21 N | 100 | 0.294 | 0.0221 | 0.075 | 124 | 0.159 | 0.0152 | 4.53 | 4.61 | 5 of 7 |
| 21-22 N | 75 | 0.224 | 0.0176 | 0.079 | 149 | 0.110 | 0.0095 | 2.61 | 2.03 | 7 of 7 |
| 22-23 N | 47 | 0.065 | 0.0055 | 0.084 | 165 | 0.067 | 0.0064 | 0.82 | 1.00 | 6 of 7 |
| 23-24 N | 8 | 0.026 | 0.0041 | 0.157 | 203 | 0.042 | 0.0054 | 1.64 | 3.10 | - |

How fast it falls, from a straight line through the logarithms (strokes per km² in one band over the band just south of it):

| Bands | FLASHMAP Chad | WGLC Chad | FLASHMAP neighbours | WGLC neighbours |
|---|---|---|---|---|
| 8-20 N | 0.70 | 0.69 | 0.64 | 0.65 |
| 8-14 N | 0.86 | 0.78 | 0.79 | 0.68 |
| 14-20 N | 0.60 | 0.62 | 0.54 | 0.58 |

**Reading:**
- **Lightning falls steeply to the north, and both networks agree on how steeply.** From 8 to 20 N each degree north has about 0.70 times the strokes of the degree before (0.69 in WGLC). Chad goes from 8.17 strokes per km² a year at 8-9 N to 0.23 at 19-20 N, about 1,300 km further north. The fall is gentle south of 14 N (0.86 a degree) and steep from 14 to 20 N (0.60), where the Sahel turns into desert. Every band from 10 to 19 N is above the band to its north in six or seven of the seven years.
- **The control: the neighbours fall the same way.** Their land at the same latitudes falls 0.64 a degree in FLASHMAP and 0.65 in WGLC, close to Chad's. So the gradient belongs to the region and its climate, not to Chad's border or to how one network sees Chad. The neighbours fall a little faster because their southern land (the Central African Republic and Cameroon) is brighter than Chad's south: 10.9 to 14.1 strokes per km² a year at 7-10 N, against 8.1 to 8.2 in Chad.
- **Chad's south is flat.** From 7 to 11 N Chad has 8.1 to 8.6 per km² in every band, and the band to the north is brighter in most years. The brightest cells (see `quality.md`) lie in the south-east, and from 8 to 12 N the west half of each band has only 0.57 to 0.73 of the east half's strokes (0.57 to 0.69 in WGLC). So at the same latitude, east and west differ a lot too.
- **Two bumps in the north.** At 20-22 N the fall stops: 20-21 N is brighter than 19-20 N, and the west half of these bands, where the Tibesti mountains are, has 4.53 and 2.61 times the east half's strokes (4.61 and 2.03 in WGLC). At 16-18 N the east half, where the Ennedi plateau is, is brighter (west half 0.47 and 0.64 of the east). Both are tested below.
- **The gradient changes a lot from year to year,** because the desert's counts are tiny. Chad south of 10 N has 42, 46, 179, 155, 59, 10 and 39 times the strokes per km² of Chad north of 20 N, year by year (WGLC: 36, 44, 141, 110, 51, 18, 27). In 2024, a wet year in the north, the ratio drops to 10. Both networks move together, so this is weather, or at least something both see.

## 2. Places against the land around them
**Method:** for a city, take the cells whose centre is within 25 km of the city centre and compare strokes per km² with the land cells 50 to 150 km away. For Lake Chad and the two mountain areas, take the cells whose centre is inside their outline and compare with the land cells within 100 km. 1.00 means no different. Land is any cell whose centre is in Chad or a neighbouring country and not on a lake. The range (95 %) comes from resampling the seven years 2,000 times.

**Two outlines are drawn by hand.** The Tibesti (around Emi Koussi, Bardaï and Pic Toussidé, 19.5-22.6 N, 16.0-19.3 E) and the Ennedi plateau (16.2-18.3 N, 21.6-23.7 E) are rough polygons typed into `test.py` from the map and general knowledge of where the mountains are. No elevation data was used. Lake Chad's outline is Natural Earth's, which holds only the open water of the southern pool (12.9-13.3 N, 14.3-14.8 E); the swamps and islands around it count as land.

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| N'Djamena | 2 | 4.83 | 81 | 4.36 | 1.11 | 0.96-1.30 | 4 of 7 |
| Moundou | 3 | 7.25 | 84 | 7.45 | 0.97 | 0.84-1.07 | 4 of 7 |
| Abéché | 3 | 4.68 | 85 | 4.34 | 1.08 | 0.91-1.21 | 5 of 7 |
| Lake Chad (open water, Natural Earth) | 3 | 2.45 | 55 | 3.99 | 0.61 | 0.53-0.73 | 0 of 7 |
| Tibesti mountains (outlined by hand) | 102 | 0.36 | 167 | 0.17 | 2.13 | 1.97-2.22 | 7 of 7 |
| Ennedi plateau (outlined by hand) | 48 | 1.14 | 120 | 0.77 | 1.47 | 1.22-1.68 | 6 of 7 |

**The same in WGLC**, on the same cells and years:

| Place (WGLC) | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| N'Djamena | 2 | 0.26 | 81 | 0.25 | 1.05 | 0.82-1.38 | 1 of 7 |
| Moundou | 3 | 0.53 | 84 | 0.63 | 0.84 | 0.71-0.92 | 0 of 7 |
| Abéché | 3 | 0.23 | 85 | 0.24 | 0.97 | 0.81-1.16 | 3 of 7 |
| Lake Chad (open water, Natural Earth) | 3 | 0.14 | 55 | 0.21 | 0.68 | 0.54-0.84 | 0 of 7 |
| Tibesti mountains (outlined by hand) | 102 | 0.027 | 167 | 0.012 | 2.32 | 1.97-2.69 | 7 of 7 |
| Ennedi plateau (outlined by hand) | 48 | 0.055 | 120 | 0.043 | 1.28 | 1.13-1.42 | 6 of 7 |

In a steep gradient, a ring of land around a place could sit further south or north than the place on average. It does not here: for every place the land around has a mean latitude within 0.05 degrees of the place's.

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from the land around it with nothing there at all. Because lightning falls so steeply to the north, each place is compared only with random places at the same latitude: 1,000 points drawn evenly over Chad within 1.5 degrees of latitude of the place's centre. For a city, the same city test; for the lake and the mountain areas, a round patch of land as large as them (27 km in radius for Lake Chad, 153 km for the Tibesti, 106 km for Ennedi) against the land within 100 km. A random place whose cells or land around touch the place tested is drawn again, so the control does not hold the thing itself. In FLASHMAP one random place in twenty is at or above 1.14 to 1.22 for the cities and Lake Chad, and at or below 0.82 to 0.84 (WGLC: 1.15 to 1.26 and 0.76 to 0.81). For the Tibesti, one in twenty is at or above 1.31 (WGLC 1.43); for Ennedi 1.07 (WGLC 1.13).

| Place | FLASHMAP | Random places as far from 1, same side | WGLC | Random places as far from 1, same side |
|---|---|---|---|---|
| N'Djamena | 1.11 | 121 of 1000 | 1.05 | 250 of 1000 |
| Moundou | 0.97 | 475 of 1000 | 0.84 | 143 of 1000 |
| Abéché | 1.08 | 269 of 1000 | 0.97 | 476 of 1000 |
| Lake Chad (open water) | 0.61 | 1 of 1000 | 0.68 | 1 of 1000 |
| Tibesti mountains (outlined by hand) | 2.13 | 0 of 1000 | 2.32 | 0 of 1000 |
| Ennedi plateau (outlined by hand) | 1.47 | 0 of 1000 | 1.28 | 11 of 1000 |

**Reading:**
- **The Tibesti get about twice the ground lightning of the desert around them:** 2.13 times in FLASHMAP and 2.32 in WGLC, above 1 in all seven years in both, and no random patch at the same latitude does as much. The counts are tiny (0.36 strokes per km² a year; the emptiest cell in the outline has 159 strokes in seven years, and north of 20 N 44 % of the strokes fell in one year, see `quality.md`). But the result holds in every year, so it does not rest on one storm.
- **Ennedi gets more too:** 1.47 in FLASHMAP (no random patch as high) and 1.28 in WGLC (11 in 1,000), above 1 in six of seven years in both.
- **Lake Chad's open water gets less lightning than the land around it:** 0.61 in FLASHMAP and 0.68 in WGLC, below 1 in every year in both, and only one random patch in 1,000 is as low. But it is three cells.
- **The cities show nothing.** N'Djamena is at 1.11 (121 random places in 1,000 as high) and 1.05 in WGLC; Moundou is at 0.97 and Abéché at 1.08 in FLASHMAP (475 and 269 random places in 1,000 as far), and the two networks do not agree on Abéché's side. Moundou's 0.84 in WGLC is matched by 143 random places in 1,000.
- **Six places were tested.** At the one-in-twenty line, about one could pass by chance; the three that pass do so in both networks and nearly every year.

**What could mislead:**
- **Why the mountains get more is not shown.** High ground that starts storms is one explanation; but the Tibesti's outline is drawn by hand, the mountain area may also catch moist air that the flat desert does not, and the test cannot tell the mountains from anything else in the same place. A tighter or looser outline would give another figure.
- **The mountain controls are few, overlapping patches.** Chad at 19.5-22.5 N is not much wider than the Tibesti, so patches of 153 km radius that do not touch the Tibesti can only lie in the east of that band, and they overlap one another a lot. The 1,000 random patches are therefore far from 1,000 independent places. The same is true, less so, for Ennedi.
- **Lake Chad is mostly not open water.** Natural Earth keeps only the southern pool. The lake today is largely swamp and islands, which count as land here, and the land within 100 km also reaches into Cameroon, Nigeria and Niger. That the water itself makes the difference is not shown; something else in the same three cells could.
- **N'Djamena lies on the border,** and its cells also hold Kousséri in Cameroon. The test sees the pair, and much countryside.
- **The desert's figures rest on few storms** (see `quality.md`): a single wet year, such as 2024, makes the north several times brighter than in a dry year.
- **The end of 2025 seems to be missing strokes in FLASHMAP over Africa,** but in Chad those weeks are nearly dry (see `quality.md`), so it cannot change these figures much.
- **Seven years,** and one network for the map.

Lakes: Natural Earth, public domain, https://www.naturalearthdata.com . City centres and the two mountain outlines: typed in by hand, to a hundredth or a tenth of a degree. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
