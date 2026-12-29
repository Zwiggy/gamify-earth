# Kazakhstan: what does lightning prefer?
The data is a count per day in cells of about 28 km north-south and 16 to 21 km east-west at Kazakhstan's latitudes, so it cannot see a mast. It can see things 30 km wide or more. So the test asks: do the Caspian Sea, the remains of the Aral Sea, Lake Balkhash, Lake Zaysan and Lake Alakol, and the biggest cities, get a different amount of lightning from the land around them?

**Method:** for a water, take the cells whose centre is on it and compare strokes per km² with the land cells within 100 km. Each lake is taken whole, also the parts in other countries. The Caspian is a sea in Natural Earth, not a lake: its cells are those whose centre is in no country and on no lake, and only those within 100 km of a cell in Kazakhstan are taken. The Aral Sea's remains are Natural Earth's North Aral Sea, South Aral Sea, Barsakelmes Lake and a small unnamed lake between them; the North Aral Sea, the part in Kazakhstan, is also taken alone. For a city, take the cells whose centre is within 25 km of the city centre and compare with the land cells 50 to 150 km away. 1.00 means no different. Land is any cell whose centre is in a country and not on a lake, because the land around a border place lies partly in the next country; sea cells are never land. Every area uses the cosine of the latitude. The range (95 %) comes from resampling the seven years 2,000 times. `test.py` does all of it, on ground strokes 2019-2025, and then the same on WGLC (WWLLN network) as a second opinion.

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Caspian Sea, by Kazakhstan | 202 | 0.245 | 300 | 0.307 | 0.80 | 0.70-0.90 | 1 of 7 |
| Lake Balkhash | 36 | 0.281 | 238 | 0.479 | 0.59 | 0.52-0.67 | 0 of 7 |
| Lake Zaysan | 8 | 0.410 | 96 | 0.561 | 0.73 | 0.52-1.03 | 1 of 7 |
| Lake Alakol | 5 | 0.211 | 80 | 0.328 | 0.64 | 0.41-0.88 | 1 of 7 |
| Aral Sea, all remains | 14 | 0.201 | 193 | 0.194 | 1.04 | 0.78-1.42 | 2 of 7 |
| North Aral Sea | 7 | 0.218 | 107 | 0.204 | 1.07 | 0.64-1.75 | 2 of 7 |
| Almaty | 5 | 0.553 | 94 | 0.356 | 1.55 | 1.18-1.90 | 6 of 7 |
| Astana | 4 | 1.131 | 132 | 1.143 | 0.99 | 0.76-1.30 | 2 of 7 |
| Shymkent | 4 | 0.306 | 110 | 0.296 | 1.04 | 0.63-1.37 | 3 of 7 |
| Karaganda | 4 | 1.181 | 129 | 1.142 | 1.03 | 0.85-1.20 | 3 of 7 |
| All four cities together | 17 | 0.753 | 430 | 0.713 | 1.06 | 0.92-1.18 | 4 of 7 |
| Mountain front west of Almaty (43.20 N 76.20 E) | 4 | 0.351 | 99 | 0.344 | 1.02 | 0.83-1.18 | 3 of 7 |
| Mountain front east of Almaty (43.33 N 77.58 E) | 4 | 0.470 | 99 | 0.363 | 1.29 | 1.06-1.50 | 6 of 7 |

**The same in WGLC**, on the same cells and years:

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Caspian Sea, by Kazakhstan | 202 | 0.085 | 300 | 0.091 | 0.94 | 0.83-1.09 | 3 of 7 |
| Lake Balkhash | 36 | 0.036 | 238 | 0.054 | 0.67 | 0.55-0.80 | 0 of 7 |
| Lake Zaysan | 8 | 0.036 | 96 | 0.044 | 0.81 | 0.48-1.19 | 3 of 7 |
| Lake Alakol | 5 | 0.021 | 80 | 0.030 | 0.72 | 0.30-1.24 | 1 of 7 |
| Aral Sea, all remains | 14 | 0.048 | 193 | 0.050 | 0.96 | 0.61-1.50 | 2 of 7 |
| North Aral Sea | 7 | 0.043 | 107 | 0.049 | 0.87 | 0.44-1.77 | 2 of 7 |
| Almaty | 5 | 0.044 | 94 | 0.027 | 1.61 | 1.11-2.22 | 6 of 7 |
| Astana | 4 | 0.158 | 132 | 0.176 | 0.90 | 0.63-1.19 | 2 of 7 |
| Shymkent | 4 | 0.058 | 110 | 0.046 | 1.27 | 0.72-1.91 | 4 of 7 |
| Karaganda | 4 | 0.156 | 129 | 0.154 | 1.01 | 0.72-1.28 | 3 of 7 |
| Mountain front west of Almaty | 4 | 0.024 | 99 | 0.027 | 0.86 | 0.54-1.26 | 2 of 7 |
| Mountain front east of Almaty | 4 | 0.049 | 99 | 0.026 | 1.89 | 1.48-2.26 | 6 of 7 |

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from the land around it with no city or lake there at all. So:
- the city test was run on 1,000 random places in Kazakhstan (points drawn evenly over the country). The middle one is at 0.96; one in twenty is at 1.35 or more and one in twenty at 0.66 or less (WGLC: 0.95, 1.49, 0.58);
- each water test was run on 1,000 random round patches of land in Kazakhstan with the area of the water (radius 188 km for the Caspian strip, 78 km for Balkhash, 49 km for the Aral remains, 36 km for Zaysan, 34 km for the North Aral Sea, 29 km for Alakol). For these, one in twenty is at about 0.70 to 0.76 or less and one in twenty at about 1.14 to 1.28 or more in this grid (see `test.py`'s output).

| Place | This grid | Random places as far from 1, same side | WGLC | Random places as far from 1, same side |
|---|---|---|---|---|
| Caspian Sea, by Kazakhstan | 0.80 | 103 of 1000 | 0.94 | 440 of 1000 |
| Lake Balkhash | 0.59 | 1 of 1000 | 0.67 | 35 of 1000 |
| Lake Zaysan | 0.73 | 52 of 1000 | 0.81 | 215 of 1000 |
| Lake Alakol | 0.64 | 20 of 1000 | 0.72 | 117 of 1000 |
| Aral Sea, all remains | 1.04 | 326 of 1000 | 0.96 | 474 of 1000 |
| North Aral Sea | 1.07 | 289 of 1000 | 0.87 | 303 of 1000 |
| Almaty | 1.55 | 22 of 1000 | 1.61 | 28 of 1000 |
| Astana | 0.99 | 548 of 1000 | 0.90 | 422 of 1000 |
| Shymkent | 1.04 | 367 of 1000 | 1.27 | 144 of 1000 |
| Karaganda | 1.03 | 370 of 1000 | 1.01 | 411 of 1000 |
| All four cities together | 1.06 | 322 of 1000 | 0.98 | 539 of 1000 |
| Mountain front west of Almaty | 1.02 | 396 of 1000 | 0.86 | 355 of 1000 |
| Mountain front east of Almaty | 1.29 | 80 of 1000 | 1.89 | 12 of 1000 |

**Reading:**
- **Lake Balkhash gets less lightning than the land around it**, in both networks: 0.59 here and 0.67 in WGLC, below 1 in all seven years in both, and only 1 and 35 of 1,000 random patches of land go as low. This is the one clear result for a water.
- **Lake Alakol and Lake Zaysan point the same way** (0.64 and 0.73 here, 0.72 and 0.81 in WGLC), but they hold only five and eight cells. Alakol is as low as 2 % of random patches here, 12 % in WGLC; Zaysan 5 % and 22 %. Weak, not shown.
- **The Caspian strip shows nothing that the control does not also show.** It is at 0.80 here, but one random patch in ten is as low, and WGLC has 0.94.
- **The Aral Sea's remains show nothing**: 1.04 and 0.96, the North Aral Sea alone 1.07 and 0.87, all within the spread of random patches.
- **Almaty is brighter than the land around it** in both networks: 1.55 here and 1.61 in WGLC, above 1 in six of the seven years, and only 22 and 28 of 1,000 random places do as much. But this cannot be put on the city: a place on the same mountain front about 55 km east of Almaty, with no big city, is at 1.29 here and 1.89 in WGLC. A place about 55 km west shows nothing (1.02 and 0.86). So the bright spot belongs, at least partly, to the mountain front, not to Almaty.
- **Astana, Shymkent and Karaganda show nothing,** and nor do the four cities together (1.06 and 0.98).

**What could explain it besides the water or the city:**
- **Lakes in Kazakhstan lie in basins.** Balkhash, Alakol and Zaysan are the lowest ground around them, and the land within 100 km includes higher, often wetter ground (the Kazakh uplands north of Balkhash, the Dzungarian Alatau by Alakol, the Altai and Tarbagatai around Zaysan). A lower count over the water could come from the basin, not from the water. The control patches are spread over the country, so they do not copy that setting.
- **Lake Balkhash is long and narrow.** Its 36 cells hold shore as well as water, so the real contrast over the water could be larger.
- **Almaty sits between the high Zailiysky Alatau to the south and the dry Ili valley to the north.** Its "land around" (50 to 150 km) holds both, and the Ili valley is one of the darkest patches on the map (see `quality.md`). Mountains, not the city, are the likelier cause; the test cannot tell them apart.
- **The two networks disagree on the east-west slope across the country** (`quality.md`). Every test here compares a place with land within 150 km, so a slope over 40 degrees of longitude changes the figures little; and the results that stand out agree in both networks.
- **The Caspian strip runs from the shallow north, by the Volga and Ural deltas, to the dry Mangyshlak coast.** It mixes very different shores in one figure.
- **One cell in the box, at 42.625 N 71.125 E, lies between two countries' borders** and counts as neither land nor water. It is far from every place tested.
- **Seven years,** and two networks that disagree on which years were busy (`quality.md`).

Lakes: Natural Earth, public domain, https://www.naturalearthdata.com . City centres and the two mountain-front places: typed in by hand, to a hundredth of a degree.
