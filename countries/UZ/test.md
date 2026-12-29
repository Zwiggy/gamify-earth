# Uzbekistan: what does lightning prefer?
The data is a count per day in cells of about 28 km north-south and 19 to 22 km east-west at Uzbekistan's latitudes, so it cannot see a mast. It can see things 30 km wide or more. So the test asks: do the remains of the Aral Sea and its dry floor, Aydar Ko'l, Sarygamysh lake, the Shardara reservoir, the Fergana valley and the biggest cities get a different amount of lightning from the land around them? And the east of the country against the west, which the two networks see differently (`quality.md`).

**Method:** for a water, take the cells whose centre is on it and compare strokes per km² with the land cells within 100 km. Each lake is taken whole, also the parts in other countries. The Aral Sea's remains are Natural Earth's South Aral Sea, North Aral Sea, Barsakelmes Lake and two small unnamed lakes by them; the South Aral Sea, the part that touches Uzbekistan, is also taken alone. The Aralkum, the dry floor of the old sea (Natural Earth's playa of that name, its cells not on water), gets the same test: it is not water, so it asks whether the basin, not the water, stands out. The Fergana valley is the cells of Uzbekistan east of 70.75 E, against the land within 100 km outside it, mostly the mountains of Kyrgyzstan and Tajikistan. For a city, take the cells whose centre is within 25 km of the city centre and compare with the land cells 50 to 150 km away. The brightest spot on the map, in the Kurama and Chatkal ranges east of Tashkent (no big city), gets the same test. 1.00 means no different. Land is any cell whose centre is in a country and not on a lake, because the land around a border place lies partly in the next country; sea cells are never land. Every area uses the cosine of the latitude. The range (95 %) comes from resampling the seven years 2,000 times. `test.py` does all of it, on ground strokes 2019-2025, and then the same on WGLC (WWLLN network) as a second opinion.

Few strokes fall here (0.17 per km² a year, half of them on 57 days; `quality.md`), so a few storms decide each figure and the ranges are wide.

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Aydar Ko'l | 3 | 0.080 | 67 | 0.134 | 0.59 | 0.48-0.79 | 1 of 7 |
| Sarygamysh lake | 7 | 0.130 | 80 | 0.195 | 0.67 | 0.46-1.06 | 2 of 7 |
| Shardara reservoir | 2 | 0.109 | 53 | 0.130 | 0.84 | 0.53-1.33 | 2 of 7 |
| Aral Sea, all remains | 15 | 0.194 | 203 | 0.190 | 1.02 | 0.78-1.37 | 2 of 7 |
| South Aral Sea | 7 | 0.186 | 107 | 0.185 | 1.00 | 0.77-1.16 | 3 of 7 |
| Aralkum, the dry sea floor | 7 | 0.139 | 90 | 0.138 | 1.00 | 0.65-1.36 | 3 of 7 |
| Fergana valley, Uzbek part | 29 | 0.212 | 147 | 0.503 | 0.42 | 0.37-0.47 | 0 of 7 |
| Tashkent | 4 | 0.139 | 106 | 0.303 | 0.46 | 0.29-0.64 | 0 of 7 |
| Samarkand | 2 | 0.256 | 107 | 0.247 | 1.03 | 0.73-1.30 | 4 of 7 |
| Namangan | 4 | 0.220 | 102 | 0.543 | 0.41 | 0.28-0.52 | 0 of 7 |
| Andijan | 4 | 0.134 | 103 | 0.565 | 0.24 | 0.15-0.33 | 0 of 7 |
| Bukhara | 4 | 0.186 | 101 | 0.141 | 1.32 | 1.03-1.66 | 4 of 7 |
| Nukus | 4 | 0.181 | 109 | 0.171 | 1.06 | 0.74-1.67 | 3 of 7 |
| All six cities together | 22 | 0.180 | 512 | 0.289 | 0.62 | 0.50-0.73 | 0 of 7 |
| Bright spot, Kurama and Chatkal ranges (41.25 N 70.35 E) | 4 | 0.903 | 104 | 0.321 | 2.81 | 2.44-3.27 | 7 of 7 |

**The same in WGLC**, on the same cells and years:

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Aydar Ko'l | 3 | 0.016 | 67 | 0.030 | 0.55 | 0.38-0.81 | 1 of 7 |
| Sarygamysh lake | 7 | 0.041 | 80 | 0.056 | 0.73 | 0.36-1.11 | 2 of 7 |
| Shardara reservoir | 2 | 0.030 | 53 | 0.025 | 1.19 | 0.41-2.83 | 2 of 7 |
| Aral Sea, all remains | 15 | 0.046 | 203 | 0.049 | 0.94 | 0.59-1.44 | 2 of 7 |
| South Aral Sea | 7 | 0.054 | 107 | 0.052 | 1.04 | 0.67-1.41 | 5 of 7 |
| Aralkum, the dry sea floor | 7 | 0.025 | 90 | 0.034 | 0.72 | 0.55-0.98 | 1 of 7 |
| Fergana valley, Uzbek part | 29 | 0.019 | 147 | 0.055 | 0.35 | 0.29-0.41 | 0 of 7 |
| Tashkent | 4 | 0.029 | 106 | 0.049 | 0.59 | 0.23-1.12 | 1 of 7 |
| Samarkand | 2 | 0.062 | 107 | 0.054 | 1.15 | 0.68-1.87 | 2 of 7 |
| Namangan | 4 | 0.018 | 102 | 0.056 | 0.33 | 0.26-0.41 | 0 of 7 |
| Andijan | 4 | 0.008 | 103 | 0.050 | 0.16 | 0.11-0.22 | 0 of 7 |
| Bukhara | 4 | 0.043 | 101 | 0.038 | 1.13 | 0.72-1.70 | 4 of 7 |
| Nukus | 4 | 0.077 | 109 | 0.045 | 1.70 | 0.65-3.81 | 4 of 7 |
| All six cities together | 22 | 0.037 | 512 | 0.047 | 0.80 | 0.57-1.13 | 2 of 7 |
| Bright spot, Kurama and Chatkal ranges | 4 | 0.137 | 104 | 0.043 | 3.17 | 2.48-3.96 | 7 of 7 |

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from the land around it with no city or lake there at all. So:
- the city test was run on 1,000 random places in Uzbekistan (points drawn evenly over the country). The middle one is at 0.92; one in twenty is at 1.61 or more and one in twenty at 0.46 or less (WGLC: 0.90, 1.80, 0.37). Places differ a lot from their surroundings here, because a few storms decide each figure;
- each water, the Aralkum and the Fergana valley were tested on 1,000 random round patches of land in Uzbekistan with the same area (radius 73 km for the Fergana valley, 51 km for the Aral remains, 36 km for Sarygamysh, 35 km for the South Aral Sea and the Aralkum, 24 km for Aydar Ko'l, 19 km for Shardara). For these, one in twenty is at about 0.49 to 0.64 or less and one in twenty at about 1.38 to 1.53 or more in this grid (see `test.py`'s output).

| Place | This grid | Random places as far from 1, same side | WGLC | Random places as far from 1, same side |
|---|---|---|---|---|
| Aydar Ko'l | 0.59 | 77 of 1000 | 0.55 | 118 of 1000 |
| Sarygamysh lake | 0.67 | 121 of 1000 | 0.73 | 262 of 1000 |
| Shardara reservoir | 0.84 | 385 of 1000 | 1.19 | 248 of 1000 |
| Aral Sea, all remains | 1.02 | 395 of 1000 | 0.94 | 467 of 1000 |
| South Aral Sea | 1.00 | 398 of 1000 | 1.04 | 360 of 1000 |
| Aralkum, the dry sea floor | 1.00 | 389 of 1000 | 0.72 | 281 of 1000 |
| Fergana valley, Uzbek part | 0.42 | 1 of 1000 | 0.35 | 1 of 1000 |
| Tashkent | 0.46 | 52 of 1000 | 0.59 | 182 of 1000 |
| Samarkand | 1.03 | 360 of 1000 | 1.15 | 285 of 1000 |
| Namangan | 0.41 | 36 of 1000 | 0.33 | 31 of 1000 |
| Andijan | 0.24 | 3 of 1000 | 0.16 | 1 of 1000 |
| Bukhara | 1.32 | 120 of 1000 | 1.13 | 306 of 1000 |
| Nukus | 1.06 | 339 of 1000 | 1.70 | 66 of 1000 |
| All six cities together | 0.62 | 151 of 1000 | 0.80 | 378 of 1000 |
| Bright spot, Kurama and Chatkal ranges | 2.81 | 0 of 1000 | 3.17 | 0 of 1000 |

**East against west**, inside Uzbekistan. No control can be drawn for a comparison that spans the country, so only the year range is given. "Times" is the first set over the desert west of 65 E (493 cells: 0.141 strokes per km² a year here, 0.039 in WGLC).

| Comparison | Cells | This grid, per km² a year | Times the west | Range | WGLC, per km² a year | Times the west | Range |
|---|---|---|---|---|---|---|---|
| Mountains and Fergana valley (69 E and east) | 56 | 0.315 | 2.23 | 1.80-2.85 | 0.043 | 1.09 | 0.89-1.47 |
| Only the Fergana valley (70.75 E and east) | 29 | 0.212 | 1.50 | 1.19-1.93 | 0.019 | 0.49 | 0.34-0.77 |

**Reading:**
- **The Fergana valley gets much less lightning than the mountains around it**, in both networks: 0.42 here and 0.35 in WGLC, below 1 in all seven years in both, and only 1 of 1,000 random patches goes as low in either. This is the clearest result. Andijan (0.24 and 0.16) and Namangan (0.41 and 0.33), both in the valley, show the same thing; it is the valley, not the cities.
- **The brightest spot, in the Kurama and Chatkal ranges east of Tashkent, stands out in both networks**: 2.81 times the land around here and 3.17 in WGLC, every year, and no random place does as much. The map's bright spot is not a fault of one network.
- **Tashkent is darker than the land around it** (0.46 here, 0.59 in WGLC), but 52 and 182 of 1,000 random places do as much, and its "land around" holds that bright spot 80 to 110 km to the east. Weak, and not the city's doing.
- **Samarkand, Bukhara and Nukus show nothing**: Bukhara 1.32 here but 1.13 in WGLC and 120 of 1,000 random places as high; Nukus 1.70 in WGLC but 1.06 here.
- **Aydar Ko'l and Sarygamysh lake point to less lightning** (0.59 and 0.67 here, 0.55 and 0.73 in WGLC), but they hold three and seven cells, and 8 to 26 % of random patches go as low. Weak, not shown. **The Shardara reservoir shows nothing** (0.84 and 1.19, two cells).
- **The Aral Sea's remains show nothing** (1.02 and 0.94; the South Aral Sea alone 1.00 and 1.04), and **nor does its dry floor, the Aralkum** (1.00 here; 0.72 in WGLC, which 281 of 1,000 random patches match). Water or no water, the old sea is about as bright as the land around it.
- **East against west, the two networks disagree.** Here the mountains and the Fergana valley have 2.23 times the strokes per km² of the western desert, every year; in WGLC 1.09, and the range takes in 1. For the Fergana valley alone they point opposite ways: 1.50 here, 0.49 in WGLC. So a statement like "the east gets more lightning than the west" cannot be made from these data. What both agree on is the contrast inside the east: the valley floor is dark and the ranges around it are bright.

**What could explain it besides the water or the city:**
- **The Fergana valley is a deep basin ringed by high ranges.** Its "land around" is almost all mountain, in Kyrgyzstan and Tajikistan. Mountains often get more storms than the valley floor; the random patches in Uzbekistan, mostly flat desert, do not copy that setting, so the control is easy to beat here. The irrigated valley floor, its cities, or the networks' handling of the slope could all play a part; the test cannot tell them apart.
- **The bright spot lies on high ground** between Tashkent and the Fergana valley (the Angren plateau and the ranges around it). It is the high ground, not a town, that is likelier; the test cannot show the cause.
- **The networks disagree on the east-west slope** (`quality.md`). Each test above compares a place with land within 150 km, so that slope changes those figures little; and the results that stand out (the valley, the bright spot) agree in both networks. The east-west comparison is exactly where they do not.
- **Aydar Ko'l and Sarygamysh lie in desert basins,** lower than the land around; a lower count could come from the basin. Aydar Ko'l is long and narrow, so its three cells hold shore as well as water.
- **The Aral Sea's remains are shallow, salty and shrinking,** with dry sea floor in the "land around". Natural Earth's outline may not match the shore of 2019-2025, so some "water" cells may have been dry.
- **One cell in the box, at 42.625 N 71.125 E, lies between two countries' borders** and counts as neither land nor water. It is far from every place tested.
- **Seven years, few storms**, and two networks that agree only in part on which years were busy (`quality.md`).

Lakes and the Aralkum: Natural Earth, public domain, https://www.naturalearthdata.com . City centres and the bright-spot place: typed in by hand, to a hundredth of a degree.
