# Ethiopia: what does lightning prefer?
The data is a count per day in cells of about 28 km (27.8 km north-south, 26.9 to 27.7 km east-west in Ethiopia), so it cannot see a mast. It can see things 30 km wide or more. So the test asks: how far apart are the wet north-west and the dry east, and do Ethiopia's big lakes and Addis Ababa get a different amount of lightning from the land around them?

**Method.** `test.py` does all of it, on ground strokes 2019-2025, and then the same on WGLC (WWLLN network) as a second opinion. 1.00 means no different. The range (95 %) comes from resampling the seven years 2,000 times.
- **Regions, drawn by hand with straight lines** of latitude and longitude, inside Ethiopia only: the north-west (west of 38 E, north of 9 N), the Ogaden (east of 42 E, south of 9 N) and the Afar lowland (east of 40.5 E, north of 10.5 N). They do not follow any border, river or contour.
- **Addis Ababa:** the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away.
- **Waters:** the cells whose centre is on the water, against the land cells within 100 km. Each lake is taken whole, also the parts in other countries. Natural Earth's lakes hold Lake Tana, Lake Abaya, Lake Chamo, Koka Reservoir and Lake Turkana, but not Ziway, Langano, Abijatta, Shala or Hawassa, so those could not be tested. Abaya and Chamo, close neighbours, are taken together.
- **Land** is any cell whose centre is in Ethiopia or a neighbour (with Uganda and Yemen) and not on a lake. The sea is never land. Somaliland has no border of its own in `data/borders.json` and Somalia's border leaves it out, so its cells are not counted as land either; they are never used as the land around anything. None of the tested places is near it.

| Place | Cells | Strokes per km² a year | Cells to compare | Strokes per km² a year | Times | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| The north-west against the Ogaden | 239 | 10.02 | 280 | 0.66 | 15.13 | 12.24-18.11 | 7 of 7 |
| The north-west against the Afar lowland | 239 | 10.02 | 81 | 4.29 | 2.34 | 2.06-2.65 | 7 of 7 |
| Addis Ababa | 4 | 5.01 | 76 | 3.28 | 1.53 | 1.39-1.65 | 7 of 7 |
| Lake Tana | 4 | 8.50 | 56 | 9.86 | 0.86 | 0.79-0.94 | 1 of 7 |
| Lake Abaya and Lake Chamo | 1 | 1.55 | 40 | 2.00 | 0.77 | 0.68-0.84 | 0 of 7 |
| Koka Reservoir | 0 | - | - | - | - | - | - |
| Lake Turkana | 10 | 0.62 | 81 | 0.74 | 0.84 | 0.65-1.08 | 2 of 7 |

**The same in WGLC**, on the same cells and years:

| Place (WGLC) | Cells | Strokes per km² a year | Cells to compare | Strokes per km² a year | Times | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| The north-west against the Ogaden | 239 | 0.76 | 280 | 0.06 | 12.17 | 9.31-16.39 | 7 of 7 |
| The north-west against the Afar lowland | 239 | 0.76 | 81 | 0.32 | 2.40 | 1.92-3.34 | 7 of 7 |
| Addis Ababa | 4 | 0.15 | 76 | 0.17 | 0.85 | 0.77-0.94 | 1 of 7 |
| Lake Tana | 4 | 0.77 | 56 | 0.60 | 1.29 | 1.14-1.42 | 7 of 7 |
| Lake Abaya and Lake Chamo | 1 | 0.10 | 40 | 0.12 | 0.81 | 0.63-1.01 | 2 of 7 |
| Lake Turkana | 10 | 0.06 | 81 | 0.06 | 1.03 | 0.79-1.30 | 3 of 7 |

**Koka Reservoir could not be tested:** it is narrower than a cell and no cell has its centre on it.

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from the land around it with no city or lake there at all. So each test was also run on 1,000 random cases, in both networks:
- **Addis Ababa:** the same city test on 1,000 random places in Ethiopia (points drawn evenly over the country). In FLASHMAP the middle one is at 0.96; one in twenty is at 1.51 or more, one in twenty at 0.60 or less. In WGLC: 0.92, 1.58 and 0.57.
- **Each lake: its own shape moved** so that its middle cell lands on a random point in Ethiopia, kept only where every moved cell is on land and on no lake, against the land within 100 km of the moved shape (21, 5 and 74 draws were thrown away for Tana, Abaya-Chamo and Turkana). For Lake Tana one in twenty is at 1.39 or more in FLASHMAP (1.42 in WGLC) and one in twenty at 0.65 or less (0.61). For Abaya-Chamo (one cell): 1.38 and 0.63 (1.52 and 0.60). For Lake Turkana: 1.29 and 0.73 (1.34 and 0.72).
- **Each pair of regions:** 1,000 pairs of random patches of land in Ethiopia with the same areas as the two regions (181,104 km² against 214,747 km² for the Ogaden, against 61,206 km² for the Afar lowland). A patch is the cells of Ethiopia nearest to a random point, so it is round inside the country and cut off at its border. **This control is weak:** the patches are so large that two of them can land in the wet west and the dry east by chance, so it shows only how much any two big parts of Ethiopia can differ. For the Ogaden pair one in twenty is at 8.52 or more in FLASHMAP (8.36 in WGLC); for the Afar pair at 10.87 or more (9.53).

| Place | FLASHMAP | Random cases as far from 1, same side | WGLC | Random cases as far from 1, same side |
|---|---|---|---|---|
| The north-west against the Ogaden | 15.13 | 3 of 1000 | 12.17 | 11 of 1000 |
| The north-west against the Afar lowland | 2.34 | 278 of 1000 | 2.40 | 265 of 1000 |
| Addis Ababa | 1.53 | 43 of 1000 | 0.85 | 390 of 1000 |
| Lake Tana | 0.86 | 323 of 1000 | 1.29 | 112 of 1000 |
| Lake Abaya and Lake Chamo | 0.77 | 201 of 1000 | 0.81 | 314 of 1000 |
| Lake Turkana | 0.84 | 189 of 1000 | 1.03 | 375 of 1000 |

**Reading:**
- **The north-west gets about fifteen times as much ground lightning per km² as the Ogaden:** 15.13 in FLASHMAP and 12.17 in WGLC, in every year, and only 3 (FLASHMAP) and 11 (WGLC) of 1,000 random pairs of patches as far apart. This is the clearest result, and both networks agree. But the regions were drawn by hand to catch the wet west and the dry east, and the control is weak, so this measures how large the contrast is more than it proves anything.
- **The Afar lowland is not dark.** It gets 4.29 strokes per km² a year, more than the country as a whole (3.86, see `quality.md`), and the north-west only 2.34 times as much; WGLC agrees (2.40). About a quarter of random pairs are as far apart. The box drawn by hand may take in more than the lowland itself.
- **Addis Ababa: the two networks disagree.** FLASHMAP puts 1.53 times as much on the city as on the land around it (43 random places in 1,000 as high, above 1 in all seven years); WGLC puts 0.85 there (390 in 1,000 as low). `quality.md` shows that WGLC finds fewer strokes, relative to FLASHMAP, in a band down the middle of the country, where Addis Ababa is. So this does not show that the city gets more lightning.
- **Lake Tana shows nothing that holds.** FLASHMAP finds a little less over the lake than around it (0.86), WGLC more (1.29). The two networks do not agree on the side, and many moved shapes do as much. The land within 100 km of the lake includes the busiest cells in the country to its west and north-west (`quality.md`).
- **Lake Abaya and Lake Chamo show nothing:** 0.77 and 0.81, matched by 201 and 314 moved shapes in 1,000. It is one cell.
- **Lake Turkana shows nothing:** 0.84 and 1.03.
- **Six things were tested.** At the one-in-twenty line, one test in twenty could pass by chance.

**What could mislead:**
- **The regions were drawn by hand,** with straight lines, not from rainfall, height or any border. Moving the lines would change the figures.
- **No elevation data was used,** so nothing here says whether height has anything to do with any of this.
- **Addis Ababa is four cells,** and its land 50 to 150 km away mixes very different country on each side.
- **Why WGLC and FLASHMAP disagree over Addis Ababa and Lake Tana** cannot be told from here.
- **The lake controls move the lake's own shape** to places in Ethiopia; Lake Turkana lies almost all in Kenya in country much darker than most of Ethiopia (0.74 strokes per km² a year around it), so its control, moved into Ethiopia, is weak.
- **The end of 2025 seems short of strokes in FLASHMAP** (see `quality.md`), but it holds 0.3 % of the seven years and should not change these ratios much; that was not checked.
- **Seven years,** and one network for the map.

Lakes and reservoirs: Natural Earth, public domain, https://www.naturalearthdata.com . City centre: typed in by hand, to a hundredth of a degree. Regions: drawn by hand with straight lines. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
