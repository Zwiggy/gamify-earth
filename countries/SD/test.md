# Sudan: what does lightning prefer?
The data is a count per day in cells of about 28 km (27.8 km north-south, 25.8 to 27.5 km east-west in Sudan), so it cannot see a mast. It can see things 30 km wide or more. Sudan runs from the wet savanna to the desert, so the test asks: how steeply does lightning fall from the south to the north, and is that Sudan's own or the region's? Does the Red Sea coast get a different amount from the land further in? And do the Marrah mountains, the Red Sea hills, two reservoirs and the biggest cities get a different amount from the land around them? `test.py` does all of it, on ground strokes 2019-2025, and then the same on WGLC (WWLLN network) as a second opinion. All splits below were fixed in `test.py` before it was first run.

"Sudan" is the project's outline (see `quality.md`): the 22 N line in the north, so the Hala'ib triangle counts as Egypt, and Abyei inside Sudan.

## 1. From the south to the desert
Strokes per km² a year in bands of one degree of latitude (by cell centre), in Sudan and, as the control, in the land of the countries that share a land border with Sudan, at the same latitudes inside the box read (Libya, Egypt, Eritrea, Ethiopia, South Sudan, the Central African Republic and Chad; Saudi Arabia, across the sea, is not in the control). "West half / east half" splits Sudan's cells in each band at their middle longitude: it shows how much places at the same latitude differ.

| Band | Sudan cells | FLASHMAP Sudan | WGLC Sudan | WGLC share | Neighbours' cells | FLASHMAP neighbours | WGLC neighbours | West half / east half, FLASHMAP | The same, WGLC | Years above the band to the north |
|---|---|---|---|---|---|---|---|---|---|---|
| 8-9 N | 4 | 17.525 | 1.4276 | 0.081 | 324 | 9.968 | 0.7822 | 0.99 | 0.92 | 7 of 7 |
| 9-10 N | 49 | 12.724 | 0.8583 | 0.067 | 279 | 9.326 | 0.7158 | 1.23 | 1.35 | 7 of 7 |
| 10-11 N | 144 | 9.724 | 0.6412 | 0.066 | 184 | 8.103 | 0.5960 | 0.77 | 0.73 | 7 of 7 |
| 11-12 N | 183 | 6.758 | 0.4344 | 0.064 | 142 | 8.180 | 0.5984 | 0.62 | 0.50 | 7 of 7 |
| 12-13 N | 213 | 5.357 | 0.3810 | 0.071 | 113 | 7.510 | 0.5203 | 0.66 | 0.41 | 7 of 7 |
| 13-14 N | 227 | 4.510 | 0.3455 | 0.077 | 101 | 8.309 | 0.4809 | 0.64 | 0.36 | 7 of 7 |
| 14-15 N | 223 | 2.803 | 0.2103 | 0.075 | 105 | 5.254 | 0.2863 | 0.58 | 0.37 | 7 of 7 |
| 15-16 N | 214 | 1.545 | 0.1136 | 0.074 | 106 | 3.085 | 0.1810 | 0.57 | 0.39 | 7 of 7 |
| 16-17 N | 207 | 0.843 | 0.0628 | 0.074 | 104 | 2.185 | 0.1191 | 0.33 | 0.25 | 7 of 7 |
| 17-18 N | 224 | 0.672 | 0.0498 | 0.074 | 82 | 1.305 | 0.0923 | 0.21 | 0.17 | 7 of 7 |
| 18-19 N | 223 | 0.493 | 0.0382 | 0.078 | 68 | 0.307 | 0.0229 | 0.16 | 0.12 | 7 of 7 |
| 19-20 N | 212 | 0.367 | 0.0270 | 0.074 | 68 | 0.195 | 0.0140 | 0.16 | 0.19 | 5 of 7 |
| 20-21 N | 196 | 0.328 | 0.0363 | 0.111 | 84 | 0.141 | 0.0115 | 0.17 | 0.10 | 5 of 7 |
| 21-22 N | 193 | 0.300 | 0.0389 | 0.130 | 84 | 0.101 | 0.0081 | 0.15 | 0.06 | - |

How fast it falls, from a straight line through the logarithms (strokes per km² in one band over the band just south of it):

| Bands | FLASHMAP Sudan | WGLC Sudan | FLASHMAP neighbours | WGLC neighbours |
|---|---|---|---|---|
| 9-20 N | 0.69 | 0.70 | 0.69 | 0.68 |
| 9-14 N | 0.77 | 0.79 | 0.97 | 0.91 |
| 14-20 N | 0.67 | 0.68 | 0.50 | 0.54 |

**Reading:**
- **Lightning falls steadily to the north, as over Chad, and both networks agree on how steeply.** From 9 to 20 N each degree north has about 0.69 times the strokes of the degree before (0.70 in WGLC), the same as the 0.70 found over Chad. Sudan goes from 12.7 strokes per km² a year at 9-10 N to 0.37 at 19-20 N. Every band from 8 to 19 N is above the band to its north in all seven years.
- **The control: the neighbours fall the same way over the whole range** (0.69 in FLASHMAP, 0.68 in WGLC). So the gradient belongs to the region and its climate, not to Sudan's border or to how one network sees Sudan. But the shape differs: south of 14 N the neighbours hardly fall (0.97), because the neighbours' land there (Ethiopia, Chad and South Sudan) is brighter than Sudan's (7.5 to 8.3 strokes per km² a year at 11-14 N, against 4.5 to 6.8 in Sudan); north of 14 N they fall faster (0.50), and north of 18 N Sudan is brighter than the neighbours' land at the same latitude, mostly Egypt, Libya and Chad (0.30 to 0.49 against 0.10 to 0.31).
- **At the same latitude the east is brighter than the west, and much more so in the north.** From 11 to 16 N the west half of each band has 0.57 to 0.66 of the east half's strokes (0.36 to 0.50 in WGLC); north of 16 N only 0.15 to 0.33 (0.06 to 0.25 in WGLC). The north-west is open desert; the north-east holds the Red Sea hills and coast. WGLC makes this east-west difference larger than FLASHMAP does (see `quality.md`: WGLC's share is lower in Darfur and higher in the east).
- **The fall flattens in the far north** (19-22 N: 0.37, 0.33 and 0.30 per km² a year, each band above the next in only five of seven years), where the east half is the Red Sea hills.
- **The gradient changes a lot from year to year,** because the desert's counts are tiny. Sudan south of 11 N has 35, 22, 119, 68, 43, 16 and 37 times the strokes per km² of Sudan north of 20 N, year by year; in WGLC 16, 31, 41, 18, 16, 16 and 15. FLASHMAP swings more than WGLC here; in 2024, by far FLASHMAP's brightest year in the north, its ratio is lowest.

## 2. The Red Sea coast against the land further in
**Method:** in each row of cells from 18 to 22 N, the easternmost land cell of Sudan is taken as the coast. The coast strip is Sudan's land cells within 50 km west of it, the inland is Sudan's land cells 50 to 200 km west of it. Both are drawn by this simple rule, not along the real shore. A coast cell can be partly sea, so the strip is also tested with only cells whose four corners are in Sudan. Sea cells are never used.

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Coast strip (Sudan land within 50 km of the sea), FLASHMAP | 32 | 1.29 | 96 | 1.35 | 0.96 | 0.65-1.25 | 4 of 7 |
| Coast strip, cells wholly on land, FLASHMAP | 19 | 1.14 | 96 | 1.35 | 0.85 | 0.61-1.09 | 2 of 7 |
| Coast strip, WGLC | 32 | 0.26 | 96 | 0.12 | 2.19 | 1.20-3.59 | 6 of 7 |
| Coast strip, cells wholly on land, WGLC | 19 | 0.18 | 96 | 0.12 | 1.53 | 0.92-2.28 | 5 of 7 |

**The control, and it is weak.** The same strip and inland band, moved west by 1 to 11 degrees in steps of a quarter degree, row by row: 41 places, which overlap one another a lot. In FLASHMAP they lie between 0.84 and 2.08 (middle 1.20), because the land to the west is darker; 6 of 41 are as low as the coast's 0.96. In WGLC they lie between 0.68 and 2.71 (middle 1.38); 2 of 41 are as high as the coast's 2.19.

**Reading: the two networks disagree.** FLASHMAP finds the coast strip like the land further in (0.96; 0.85 on cells wholly on land), which, against strips elsewhere that are mostly brighter than the land west of them, is if anything on the low side, but not clearly. WGLC finds the coast more than twice as bright (2.19), above 1 in six of seven years, and only 2 of 41 moved strips do as much; on cells wholly on land 1.53. The difference fits what `quality.md` shows: on the Red Sea coast, WGLC sees much more of the cool-season lightning (November to January) relative to the summer than FLASHMAP does. So whether the coast is brighter than the inland depends on the network, and this test cannot say which is right.

## 3. Places against the land around them
**Method:** for a city, take the cells whose centre is within 25 km of the city centre and compare strokes per km² with the land cells 50 to 150 km away. For the mountain areas and reservoirs, take the cells whose centre is inside their outline and compare with the land cells within 100 km. 1.00 means no different. Land is any cell whose centre is in Sudan or another country (Saudi Arabia too) and not on a lake; sea cells are never land. The range (95 %) comes from resampling the seven years 2,000 times.

**Two outlines are drawn by hand.** The Marrah mountains (Jebel Marra in Darfur, around Deriba crater, 12.5-14.0 N, 23.9-24.8 E) and the Red Sea hills (the range inland of the coast from the Eritrean border to the 22 N line, 17.7-22.0 N, 35.8-37.3 E) are rough polygons typed into `test.py` from the map and general knowledge of where the mountains are. No elevation data was used. The reservoirs are Natural Earth's outlines. **Jebel Aulia (on the White Nile south of Khartoum) and the Merowe reservoir are not in Natural Earth's lakes, so they could not be tested; the Nile itself cannot be tested either, as no river outline was used.** Khashm el Girba is too narrow: no cell has its centre on it. Lake Nasser's cells with their centre on the water are all north of 22 N, in Egypt (the Sudanese part, Lake Nubia, has none), so that row is about Egypt.

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Khartoum (with Omdurman) | 2 | 1.08 | 85 | 1.28 | 0.84 | 0.69-1.02 | 1 of 7 |
| Nyala | 2 | 4.21 | 85 | 4.34 | 0.97 | 0.72-1.25 | 3 of 7 |
| El Obeid | 3 | 3.02 | 85 | 3.94 | 0.77 | 0.63-0.91 | 2 of 7 |
| Port Sudan | 1 | 0.92 | 49 | 1.73 | 0.53 | 0.25-0.87 | 2 of 7 |
| Kassala | 2 | 2.69 | 84 | 4.28 | 0.63 | 0.55-0.70 | 0 of 7 |
| Marrah mountains (outlined by hand) | 16 | 3.79 | 84 | 4.16 | 0.91 | 0.85-0.98 | 2 of 7 |
| Red Sea hills (outlined by hand) | 65 | 1.63 | 123 | 1.19 | 1.38 | 1.15-1.61 | 6 of 7 |
| Roseires Reservoir | 1 | 6.16 | 44 | 8.50 | 0.72 | 0.61-0.85 | 1 of 7 |
| Lake Nasser (cells in Egypt) | 4 | 0.035 | 88 | 0.082 | 0.43 | 0.16-0.86 | 1 of 7 |

**The same in WGLC**, on the same cells and years:

| Place (WGLC) | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Khartoum (with Omdurman) | 2 | 0.091 | 85 | 0.102 | 0.89 | 0.70-1.06 | 3 of 7 |
| Nyala | 2 | 0.23 | 85 | 0.23 | 1.00 | 0.70-1.33 | 3 of 7 |
| El Obeid | 3 | 0.21 | 85 | 0.23 | 0.92 | 0.74-1.17 | 2 of 7 |
| Port Sudan | 1 | 0.22 | 49 | 0.17 | 1.30 | 0.39-2.27 | 3 of 7 |
| Kassala | 2 | 0.21 | 84 | 0.34 | 0.61 | 0.54-0.73 | 0 of 7 |
| Marrah mountains (outlined by hand) | 16 | 0.13 | 84 | 0.17 | 0.77 | 0.68-0.85 | 0 of 7 |
| Red Sea hills (outlined by hand) | 65 | 0.15 | 123 | 0.14 | 1.08 | 0.82-1.47 | 3 of 7 |
| Roseires Reservoir | 1 | 0.68 | 44 | 0.82 | 0.83 | 0.69-0.94 | 1 of 7 |
| Lake Nasser (cells in Egypt) | 4 | 0.006 | 88 | 0.005 | 1.07 | 0.20-2.78 | 2 of 7 |

In a steep gradient, a ring of land around a place could sit further south or north than the place on average. For the cities, Marrah and Roseires the land around has a mean latitude within 0.1 degrees of the place's. For the Red Sea hills it lies 0.31 degrees further south (19.57 against 19.88 N), which, with lightning falling to the north, would if anything make the hills look darker, not brighter. For Lake Nasser it lies 0.43 degrees further south.

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from the land around it with nothing there at all. Because lightning falls so steeply to the north, each place is compared only with random places at the same latitude: 1,000 points drawn evenly over Sudan within 1.5 degrees of latitude of the place's centre. For a city, the same city test; for the mountain areas, a round patch of land as large as them (62 km in radius for Marrah, 123 km for the Red Sea hills) against the land within 100 km; for a reservoir, its own shape moved there, if every moved cell is on land. A random place whose cells or land around touch the place tested is drawn again. In FLASHMAP one random city in twenty is at or above 1.18 to 1.35, and at or below 0.54 to 0.73 (WGLC: 1.25 to 1.83 and 0.40 to 0.72); the spread is widest near Port Sudan, where the land is desert with few strokes.

| Place | FLASHMAP | Random places as far from 1, same side | WGLC | Random places as far from 1, same side |
|---|---|---|---|---|
| Khartoum (with Omdurman) | 0.84 | 406 of 1000 | 0.89 | 488 of 1000 |
| Nyala | 0.97 | 540 of 1000 | 1.00 | 395 of 1000 |
| El Obeid | 0.77 | 90 of 1000 | 0.92 | 393 of 1000 |
| Port Sudan | 0.53 | 46 of 1000 | 1.30 | 178 of 1000 |
| Kassala | 0.63 | 52 of 1000 | 0.61 | 78 of 1000 |
| Marrah mountains (outlined by hand) | 0.91 | 350 of 1000 | 0.77 | 44 of 1000 |
| Red Sea hills (outlined by hand) | 1.38 | 4 of 1000 | 1.08 | 183 of 1000 |
| Roseires Reservoir | 0.72 | 4 of 1000 | 0.83 | 166 of 1000 |
| Lake Nasser (cells in Egypt) | 0.43 | 0 of 1000 | 1.07 | 288 of 1000 |

**Reading:**
- **Khartoum shows nothing.** It is at 0.84 (0.89 in WGLC), and four in ten random places at the same latitude are as low. Nyala and El Obeid show nothing either; El Obeid's 0.77 is matched by 90 random places in 1,000, and WGLC puts it at 0.92.
- **The Marrah mountains show nothing in FLASHMAP** (0.91, 350 random patches in 1,000 as low), unlike the Tibesti over Chad, which got twice the land around them in both networks. WGLC puts Marrah lower (0.77, 44 in 1,000, below 1 in every year). This is the area where WGLC's share of FLASHMAP is lowest in the whole country (see `quality.md`), so the networks disagree about the place itself, not just about the test. Neither shows the mountains as brighter.
- **Kassala is darker than the land around it in both networks and every year** (0.63 and 0.61, 0 of 7 years above 1), but 52 and 78 random places in 1,000 are as low: just short of one in twenty in both. Not shown.
- **The Red Sea hills are brighter in FLASHMAP** (1.38, only 4 random patches in 1,000 as high, above 1 in six of seven years), **but not in WGLC** (1.08, 183 in 1,000). Not shown, because the networks disagree.
- **Roseires Reservoir is darker in FLASHMAP** (0.72, 4 random shapes in 1,000 as low) and lower in WGLC too (0.83, 166 in 1,000); below 1 in six of seven years in both. But it is one cell, and only FLASHMAP passes the control.
- **Lake Nasser (in Egypt) is darker in FLASHMAP (0.43) and not in WGLC (1.07).** Of its four cells the emptiest holds 31 strokes in seven years and the middle one 194, and WGLC has about a sixth as many: this is a handful of storms, and the networks disagree. Not shown.
- **Port Sudan is low in FLASHMAP (0.53, 46 in 1,000) and high in WGLC (1.30).** It sits on the coast, has a single cell and is compared with land that is mostly the Red Sea hills; it follows the coast disagreement of section 2, not the city.
- **Ten things were tested here, nine places and the coast.** At the one-in-twenty line about one could pass by chance in each network. Nothing passes in both networks.

**What could mislead:**
- **The desert's figures rest on few storms** (see `quality.md`): north of 20 N, 31 % of the strokes fell in one year (2024), and a cell there can hold about a hundred strokes in seven years. Ratios in the north, Lake Nasser and the coast above all, are rough.
- **The two networks see parts of Sudan differently:** WGLC's share of FLASHMAP is lowest around Marrah and highest on the Red Sea coast, and the two disagree about the coast's cool season. Where a place lies in one of those areas, the networks can disagree about it for that reason alone, and this test cannot say which is right.
- **The outlines of the Marrah mountains and the Red Sea hills are drawn by hand,** roughly, without elevation data, and the coast strip by a simple rule. Tighter or looser outlines would give other figures. Why a place gets more or less is not shown: height, wind off the sea or the land, the shape of the outline or something else in the same cells could explain it.
- **The coast control is weak:** 41 strips that overlap a lot, not 1,000 independent places.
- **Khartoum lies where the Blue and White Niles meet,** and its two cells hold river, city and farmland together. The test cannot tell them apart. Jebel Aulia, just south, is not in the lake outlines.
- **Kassala lies by the Eritrean border and near hills;** its land around reaches into Eritrea. A city, the hills or the border region could explain its low figure.
- **The end of 2025 may be missing strokes in FLASHMAP over Africa,** but in Sudan those weeks are nearly dry (see `quality.md`), so it cannot change these figures much. On the coast it may matter a little more.
- **Seven years,** and one network for the map.

Lakes: Natural Earth, public domain, https://www.naturalearthdata.com . City centres and the two mountain outlines: typed in by hand, to a hundredth or a tenth of a degree. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
