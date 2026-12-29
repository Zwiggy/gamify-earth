# Niger: what does lightning prefer?
The data is a count per day in cells of about 28 km (27.8 km north-south, 25.5 to 27.2 km east-west in Niger), so it cannot see a mast. It can see things 30 km wide or more. Niger runs from the Sahara to the Sahel, so the test asks two things: how steeply does lightning fall from the south to the north, and is that Niger's own or the region's? And do the Aïr mountains, Lake Chad and the biggest cities get a different amount of lightning from the land around them? `test.py` does all of it, on ground strokes 2019-2025, and then the same on WGLC (WWLLN network) as a second opinion.

## 1. From the Sahel to the Sahara
Strokes per km² a year in bands of one degree of latitude (by cell centre), in Niger and, as the control, in the neighbours' land at the same latitudes (Mali, Algeria, Libya, Chad, Nigeria, Cameroon, Benin and Burkina Faso, inside the box read). "West half / east half" splits Niger's cells in each band at their middle longitude: it shows how much places at the same latitude differ.

| Band | Niger cells | FLASHMAP Niger | WGLC Niger | WGLC share | Neighbours' cells | FLASHMAP neighbours | WGLC neighbours | West half / east half, FLASHMAP | The same, WGLC | Years above the band to the north |
|---|---|---|---|---|---|---|---|---|---|---|
| 12-13 N | 30 | 4.294 | 0.5752 | 0.134 | 281 | 4.632 | 0.4183 | 0.90 | 1.06 | 4 of 7 |
| 13-14 N | 156 | 3.998 | 0.3608 | 0.090 | 154 | 3.755 | 0.3223 | 0.72 | 1.53 | 7 of 7 |
| 14-15 N | 214 | 3.244 | 0.3123 | 0.096 | 98 | 2.954 | 0.2510 | 0.94 | 1.76 | 7 of 7 |
| 15-16 N | 180 | 2.397 | 0.2323 | 0.097 | 132 | 2.170 | 0.2349 | 2.12 | 3.00 | 7 of 7 |
| 16-17 N | 176 | 1.479 | 0.1384 | 0.094 | 136 | 1.843 | 0.2163 | 3.70 | 4.48 | 7 of 7 |
| 17-18 N | 180 | 1.074 | 0.1070 | 0.100 | 132 | 1.352 | 0.1786 | 7.60 | 9.45 | 7 of 7 |
| 18-19 N | 181 | 0.647 | 0.0681 | 0.105 | 131 | 1.061 | 0.1435 | 7.66 | 9.78 | 7 of 7 |
| 19-20 N | 164 | 0.312 | 0.0315 | 0.101 | 148 | 0.785 | 0.1082 | 3.19 | 3.98 | 7 of 7 |
| 20-21 N | 139 | 0.177 | 0.0177 | 0.100 | 173 | 0.581 | 0.0794 | 1.22 | 1.22 | 7 of 7 |
| 21-22 N | 108 | 0.113 | 0.0113 | 0.099 | 204 | 0.266 | 0.0407 | 0.82 | 0.85 | 7 of 7 |
| 22-23 N | 75 | 0.071 | 0.0070 | 0.098 | 237 | 0.167 | 0.0280 | 1.02 | 0.85 | 7 of 7 |
| 23-24 N | 12 | 0.024 | 0.0026 | 0.109 | 300 | 0.146 | 0.0270 | 1.56 | 1.46 | - |

How fast it falls, from a straight line through the logarithms (strokes per km² in one band over the band just south of it):

| Bands | FLASHMAP Niger | WGLC Niger | FLASHMAP neighbours | WGLC neighbours |
|---|---|---|---|---|
| 12-20 N | 0.69 | 0.68 | 0.78 | 0.84 |
| 12-16 N | 0.82 | 0.75 | 0.78 | 0.82 |
| 16-20 N | 0.60 | 0.61 | 0.76 | 0.79 |

**Reading:**
- **Lightning falls steadily to the north, and both networks agree on how steeply.** From 12 to 20 N each degree north has about 0.69 times the strokes of the degree before (0.68 in WGLC), about the fall the Chad pull request found next door. Niger goes from 4.29 strokes per km² a year at 12-13 N to 0.024 at 23-24 N. The fall is gentler in the Sahel, south of 16 N (0.82 a degree), and steeper from 16 to 20 N (0.60). Every band from 13 to 23 N is above the band to its north in all seven years.
- **The control: in the Sahel the neighbours fall the same way, further north they do not.** At 12-16 N the neighbours' land falls 0.78 a degree in FLASHMAP and 0.82 in WGLC, close to Niger's, and its density is close to Niger's in every band. So the Sahel's gradient belongs to the region, not to Niger's border. From 16 to 20 N, Niger falls faster than its neighbours (0.60 against 0.76 in FLASHMAP, 0.61 against 0.79 in WGLC), and in every band from 16 N northwards Niger is darker than the neighbours' land at the same latitude (1.479 against 1.843 at 16-17 N, 0.024 against 0.146 at 23-24 N). Both networks see this, so it is not one network's view of Niger.
- **At the same latitude, west and east differ hugely in the north.** At 15-20 N the west half of Niger has 2.1 to 7.7 times the strokes of the east half (3.0 to 9.8 in WGLC). The west holds the Aïr and the plains west of it; the east is the Ténéré and the desert towards Chad. So "the north" of Niger is not one place: its dark north-east pulls the fall steeper. The Aïr is tested below.
- **In the Sahel the two networks disagree on west against east.** At 13-15 N the west half is darker than the east half in FLASHMAP (0.72 and 0.94) and brighter in WGLC (1.53 and 1.76). `quality.md` shows WGLC's share of FLASHMAP falling from west to east across Niger; which network is right cannot be told from here.
- **The gradient changes a lot from year to year,** because the desert's counts are tiny. Niger south of 13 N has 25, 59, 166, 140, 52, 14 and 21 times the strokes per km² of Niger north of 20 N, year by year (WGLC: 35, 65, 161, 111, 47, 26, 24). Both networks move together, so this is weather, or at least something both see.

## 2. Places against the land around them
**Method:** for a city, take the cells whose centre is within 25 km of the city centre and compare strokes per km² with the land cells 50 to 150 km away. For Lake Chad and the Aïr, take the cells whose centre is inside their outline and compare with the land cells within 100 km. 1.00 means no different. Land is any cell whose centre is in Niger or a neighbouring country and not on a lake. The range (95 %) comes from resampling the seven years 2,000 times.

**One outline is drawn by hand and one area is set by a simple rule.** The Aïr mountains are a rough polygon of nine corners typed into `test.py` from general knowledge of where the massif is, from south of Mont Bagzane to north of Mont Greboun (its cells span 17.0-20.5 N, 7.5-9.75 E). No elevation data was used. Lake Chad's outline is Natural Earth's, which holds only the open water of the southern pool, and **that water lies outside Niger**: the nearest lake cell is 137 km from the nearest Niger cell, and none of the land within 100 km of it is in Niger. Niger's own part of the lake, the northern pool, is not water in Natural Earth. So, for Niger, "Niger's corner by Lake Chad" is also tested: Niger's cells whose centre is within 200 km of the lake's open water, **a simple distance rule, not an outline of anything on the ground** (14 cells, 13.25-14.75 N, 12.5-13.75 E). They hold Niger's part of the old lake bed and the land west of it.

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Niamey | 2 | 3.20 | 82 | 3.20 | 1.00 | 0.86-1.14 | 3 of 7 |
| Zinder | 3 | 5.75 | 82 | 4.64 | 1.24 | 1.06-1.37 | 4 of 7 |
| Maradi | 2 | 4.50 | 84 | 4.48 | 1.00 | 0.84-1.16 | 4 of 7 |
| Lake Chad (open water, Natural Earth; outside Niger) | 3 | 2.45 | 55 | 3.99 | 0.61 | 0.53-0.73 | 0 of 7 |
| Niger's corner by Lake Chad (simple rule) | 14 | 3.03 | 92 | 3.13 | 0.97 | 0.85-1.12 | 3 of 7 |
| Aïr mountains (outlined by hand) | 83 | 1.28 | 157 | 0.85 | 1.50 | 1.24-1.75 | 6 of 7 |

**The same in WGLC**, on the same cells and years:

| Place (WGLC) | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Niamey | 2 | 0.46 | 82 | 0.46 | 1.00 | 0.80-1.20 | 3 of 7 |
| Zinder | 3 | 0.34 | 82 | 0.30 | 1.12 | 1.01-1.32 | 5 of 7 |
| Maradi | 2 | 0.40 | 84 | 0.41 | 0.97 | 0.91-1.08 | 3 of 7 |
| Lake Chad (open water, Natural Earth; outside Niger) | 3 | 0.14 | 55 | 0.21 | 0.68 | 0.54-0.83 | 0 of 7 |
| Niger's corner by Lake Chad (simple rule) | 14 | 0.20 | 92 | 0.18 | 1.10 | 0.87-1.26 | 4 of 7 |
| Aïr mountains (outlined by hand) | 83 | 0.11 | 157 | 0.07 | 1.42 | 1.32-1.53 | 7 of 7 |

In a steep gradient, a ring of land around a place could sit further south or north than the place on average. It does not here: for the cities, the lake and the Aïr the land around has a mean latitude within 0.05 degrees of the place's.

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from the land around it with nothing there at all. Because lightning falls so steeply to the north, each place is compared only with random places at the same latitude: 1,000 points drawn evenly over Niger within 1.5 degrees of latitude of the place's centre. For a city, the same city test; for the lake, the corner and the Aïr, a round patch of land as large as them (27 km in radius for Lake Chad, 58 km for the corner, 139 km for the Aïr) against the land within 100 km. A random place whose cells or land around touch the place tested is drawn again, so the control does not hold the thing itself. For the cities and the lake, one random place in twenty is at or above 1.17 to 1.23 in FLASHMAP and at or below 0.80 to 0.84 (WGLC: 1.17 to 1.24 and 0.79 to 0.84). For the Aïr, the random patches' middle is 0.80, and one in twenty is at or above 1.02 (WGLC: middle 0.85, one in twenty at or above 1.04).

| Place | FLASHMAP | Random places as far from 1, same side | WGLC | Random places as far from 1, same side |
|---|---|---|---|---|
| Niamey | 1.00 | 512 of 1000 | 1.00 | 461 of 1000 |
| Zinder | 1.24 | 24 of 1000 | 1.12 | 180 of 1000 |
| Maradi | 1.00 | 465 of 1000 | 0.97 | 438 of 1000 |
| Lake Chad (open water; outside Niger) | 0.61 | 0 of 1000 | 0.68 | 0 of 1000 |
| Niger's corner by Lake Chad (simple rule) | 0.97 | 430 of 1000 | 1.10 | 101 of 1000 |
| Aïr mountains (outlined by hand) | 1.50 | 0 of 1000 | 1.42 | 0 of 1000 |

**The Aïr against each side of the land around it.** At the Aïr's latitude, Niger's west is several times brighter than its east (part 1), so the land around was split at the Aïr's middle longitude (8.69 E):

| | Aïr, per km² a year | Land around to the west | Times | Years above 1 | Land around to the east | Times | Years above 1 |
|---|---|---|---|---|---|---|---|
| FLASHMAP | 1.281 | 1.399 (81 cells) | 0.92 | 2 of 7 | 0.274 (76 cells) | 4.68 | 7 of 7 |
| WGLC | 0.106 | 0.124 (81 cells) | 0.85 | 1 of 7 | 0.021 (76 cells) | 4.93 | 7 of 7 |

Of the Aïr's 1,000 random patches, 197 lie west of the Aïr and 803 east of it, in the Ténéré; their centres fall on only 25 different longitudes (to a quarter degree).

**Reading:**
- **The Aïr is brighter than the land around it as a whole (1.50, WGLC 1.42), but not brighter than the land to its west.** Against the plains west of it the Aïr has 0.92 times the strokes (0.85 in WGLC, below 1 in five or six of seven years); against the desert east of it, 4.68 times (4.93). So the Aïr sits at the eastern edge of a brighter west, on a step from west to east, and is about as bright as the land on the bright side. What shows is the step, not the mountains standing out from the desert around them, as the Tibesti did in Chad. **The control is weak here:** the random patches at the Aïr's latitude are mostly in the dark east and overlap one another a lot, so "0 of 1,000" says only that the Aïr is brighter than the Ténéré, which the split shows directly. The counts are small too (the emptiest cell in the outline has 655 strokes in seven years), but the step holds in every year in both networks.
- **Lake Chad's open water gets less lightning than the land around it,** 0.61 in FLASHMAP and 0.68 in WGLC, below 1 in every year, and no random patch in Niger at its latitude is as low. These are the same three cells and the same ratios as in the Chad pull request. **But the water and all the land within 100 km of it are outside Niger,** so this says nothing about Niger itself.
- **Niger's corner by the lake shows nothing:** 0.97 in FLASHMAP (430 random patches in 1,000 as low) and 1.10 in WGLC (101 as high). The two networks do not even agree on its side. Whatever darkens the open water does not show 137 km and more away, in Niger's part of the old lake bed.
- **Niamey and Maradi show nothing:** 1.00 in both networks for Niamey (512 and 461 random places in 1,000 as far), 1.00 and 0.97 for Maradi.
- **Zinder is brighter than the land around it in FLASHMAP (1.24, 24 random places in 1,000 as high), but WGLC does not confirm it** (1.12, 180 in 1,000), and it is above 1 in only four of seven years in FLASHMAP. Zinder lies in the area of Niger's busiest cells in this grid, which is also where WGLC's share of this grid is lowest (`quality.md`). So the bright spot around Zinder is partly a matter of which network one asks; this is not a result.
- **Six places were tested.** At the one-in-twenty line, about one could pass by chance. In Niger itself, only the Aïr passes in both networks, and that is a west-east step, not a peak.

**What could mislead:**
- **The Aïr's outline is drawn by hand.** A tighter outline, or one that left out the plains at its foot, would give another figure. Why the west of Niger's north is brighter than its east is not shown either; the Aïr, the plains west of it and anything else in the same area cannot be told apart, and the test cannot say the mountains do anything.
- **The corner by Lake Chad is a simple distance rule.** It is not the outline of the old lake bed, which is not in Natural Earth's lakes; a real outline could give another figure.
- **Lake Chad is mostly not open water.** Natural Earth keeps only the southern pool. That the water itself makes the difference is not shown; something else in the same three cells could.
- **The two networks disagree on west against east in the Sahel** (see `quality.md`), so tests that compare a place with land to its west and east, like Zinder's, depend on which network is right.
- **The desert's figures rest on few storms** (see `quality.md`): a single wet year, such as 2024, makes the north several times brighter than in a dry year.
- **The end of 2025 seems to be missing strokes in FLASHMAP over Africa,** but in Niger those weeks are dry in every year (see `quality.md`), so it cannot change these figures.
- **Seven years,** and one network for the map.

Lakes: Natural Earth, public domain, https://www.naturalearthdata.com . City centres and the Aïr outline: typed in by hand, to a hundredth or a tenth of a degree. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
