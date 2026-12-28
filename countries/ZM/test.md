# Zambia: what does lightning prefer?
The data is a count per day in cells of about 28 km, so it cannot see a mast. It can see things 30 km wide or more. So the test asks: do Zambia's big lakes, and its biggest cities, get a different amount of lightning from the land around them?

**Method:** for a city, take the cells whose centre is within 25 km of the city centre and compare strokes per km² with the land cells 50 to 150 km away. Ndola and Kitwe, 50 km apart on the Copperbelt, are taken together. For a water, take the cells whose centre is on it and compare with the land cells within 100 km. Each lake is taken whole, also the parts in other countries. 1.00 means no different. Land is any cell whose centre is in Zambia or a neighbouring country (with Burundi and Rwanda) and not on a lake. The range (95 %) comes from resampling the seven years 2,000 times. `test.py` does all of it, on ground strokes 2019-2025, and then the same on WGLC (WWLLN network) as a second opinion.

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Lusaka | 3 | 3.53 | 81 | 4.90 | 0.72 | 0.65-0.79 | 0 of 7 |
| Copperbelt: Ndola and Kitwe | 5 | 10.32 | 99 | 7.40 | 1.39 | 1.25-1.59 | 7 of 7 |
| Livingstone | 1 | 7.30 | 85 | 7.47 | 0.98 | 0.73-1.23 | 3 of 7 |
| Kabwe | 3 | 5.50 | 84 | 5.55 | 0.99 | 0.83-1.15 | 5 of 7 |
| All four cities together | 12 | 7.18 | 282 | 6.59 | 1.09 | 1.04-1.15 | 6 of 7 |
| Lake Bangweulu | 4 | 11.60 | 60 | 8.93 | 1.30 | 1.19-1.41 | 7 of 7 |
| Lake Mweru | 8 | 11.84 | 76 | 12.56 | 0.94 | 0.87-1.02 | 3 of 7 |
| Lake Tanganyika | 42 | 15.05 | 189 | 8.98 | 1.68 | 1.61-1.76 | 7 of 7 |
| Lake Kariba | 6 | 4.43 | 108 | 5.37 | 0.83 | 0.71-0.95 | 1 of 7 |
| Lake Mweru Wantipa | 0 | - | - | - | - | - | - |

**The same in WGLC**, on the same cells and years:

| Place (WGLC) | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Lusaka | 3 | 0.20 | 81 | 0.30 | 0.66 | 0.59-0.72 | 0 of 7 |
| Copperbelt: Ndola and Kitwe | 5 | 0.70 | 99 | 0.54 | 1.29 | 1.11-1.48 | 7 of 7 |
| Livingstone | 1 | 0.43 | 85 | 0.48 | 0.89 | 0.69-1.15 | 2 of 7 |
| Kabwe | 3 | 0.35 | 84 | 0.35 | 0.97 | 0.77-1.20 | 3 of 7 |
| Lake Bangweulu | 4 | 0.81 | 60 | 0.64 | 1.26 | 1.14-1.40 | 7 of 7 |
| Lake Mweru | 8 | 0.99 | 76 | 0.85 | 1.15 | 1.06-1.23 | 6 of 7 |
| Lake Tanganyika | 42 | 1.52 | 189 | 0.69 | 2.19 | 2.11-2.28 | 7 of 7 |
| Lake Kariba | 6 | 0.33 | 108 | 0.33 | 1.00 | 0.83-1.24 | 3 of 7 |

**Lake Mweru Wantipa could not be tested.** Natural Earth calls it Lake Cheshi; its polygon (8.6-8.8 S, 29.6-29.9 E) holds the spot Wikipedia gives for Lake Mweru Wantipa (8.70 S 29.77 E), but it is narrower than a cell and no cell has its centre on it.

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from the land around it with no city or lake there at all. So each test was also run on 1,000 random places in Zambia (points drawn evenly over the country), in both networks:
- for the cities, the same city test. In FLASHMAP the middle one is at 1.00; one in twenty is at 1.27 or more, one in twenty at 0.79 or less. In WGLC: 1.00, 1.34 and 0.72.
- for each lake, a round patch of land as large as the lake, against the land within 100 km of it. For Lake Tanganyika (patches 101 km in radius) one in twenty is at 1.16 or more in FLASHMAP (1.20 in WGLC); for the smaller lakes (31 to 44 km) at 1.19 to 1.22 or more (1.23 to 1.27 in WGLC), and one in twenty at 0.83 or less (0.76 to 0.78 in WGLC).

| Place | FLASHMAP | Random places as far from 1, same side | WGLC | Random places as far from 1, same side |
|---|---|---|---|---|
| Lusaka | 0.72 | 17 of 1000 | 0.66 | 24 of 1000 |
| Copperbelt: Ndola and Kitwe | 1.39 | 8 of 1000 | 1.29 | 71 of 1000 |
| Livingstone | 0.98 | 422 of 1000 | 0.89 | 256 of 1000 |
| Kabwe | 0.99 | 463 of 1000 | 0.97 | 430 of 1000 |
| All four cities together | 1.09 | 214 of 1000 | 1.05 | 360 of 1000 |
| Lake Bangweulu | 1.30 | 11 of 1000 | 1.26 | 45 of 1000 |
| Lake Mweru | 0.94 | 268 of 1000 | 1.15 | 130 of 1000 |
| Lake Tanganyika | 1.68 | 0 of 1000 | 2.19 | 0 of 1000 |
| Lake Kariba | 0.83 | 48 of 1000 | 1.00 | 479 of 1000 |

**Reading:**
- **Lake Tanganyika gets far more ground lightning than the land around it:** 1.68 times in FLASHMAP and 2.19 in WGLC, above 1 in all seven years in both, and no random patch of land comes close. This is the clearest result.
- **Lake Bangweulu also gets more:** 1.30 in FLASHMAP (11 random patches in 1,000 as high) and 1.26 in WGLC (45 in 1,000). Both networks agree, every year, but it is only four cells.
- **Lake Mweru shows nothing:** 0.94 here and 1.15 in WGLC; the two networks do not even agree on the side, and many random patches do as much.
- **Lake Kariba shows nothing that holds:** 0.83 in FLASHMAP, which 48 random patches in 1,000 match, and exactly 1.00 in WGLC.
- **Lusaka is darker than the land around it** in both networks (0.72 and 0.66; 17 and 24 random places in 1,000 as low). But the darkest part of the country stretches from Lusaka south-west towards Lake Kariba (see `quality.md`), wider than the city. So this does not show that the city does it.
- **The Copperbelt is brighter than the land around it:** 1.39 here (8 random places in 1,000), 1.29 in WGLC (71 in 1,000). So FLASHMAP finds it clearly, WGLC less so. The Copperbelt sits between the dark centre to the south and the brighter north-west and the Congo, so its "land around" is a mix. Not shown as a city effect.
- **Livingstone and Kabwe show nothing.** Both are within 2 % of the land around them in FLASHMAP.
- **Nine places were tested.** At the one-in-twenty line, about one could pass by chance.
- **For reference:** the Congo pull request gave Lake Tanganyika 1.68 and Lake Mweru 0.94 in FLASHMAP. This test gets the same two figures, so the method and the lakes agree with that work.

**What could mislead:**
- **Why there is more lightning over Lake Tanganyika is not shown.** The test cannot say whether the lake, the deep rift valley or the mountains around it make the difference. WGLC finds a stronger contrast than FLASHMAP; which one is nearer the truth cannot be told from here.
- **Lake Bangweulu is a lake inside a large swamp.** Natural Earth's polygon is the open water; the swamps around count as land.
- **Lake Kariba and Lake Mweru lie on borders,** and their "land around" is partly in Zimbabwe and the Congo.
- **Two to five cells per city.** A city centre can sit near a cell's edge, and the cells also hold countryside. The Copperbelt row uses two centres, the control only one.
- **The lake controls are round patches of land in Zambia.** Lake Tanganyika is long and narrow and lies mostly outside Zambia.
- **The end of 2025 seems to be missing strokes in FLASHMAP** (see `quality.md`); if it lowers every place by the same share, the ratios do not change, but that was not checked.
- **Seven years,** and one network for the map.

Lakes and reservoirs: Natural Earth, public domain, https://www.naturalearthdata.com . City centres: typed in by hand, to a hundredth of a degree. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
