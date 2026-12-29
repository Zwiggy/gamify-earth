# Ecuador: what does lightning prefer?
The data is a count per day in cells of about 28 km (at Ecuador's latitudes 28 km both ways), so it cannot see a mast. It can see things 30 km wide or more. So the test asks three things: does the coast get a different amount of lightning from the land further in (Peru, next door, found its coast almost empty), do the Galápagos Islands get a different amount from the sea around them, and do Quito, Guayaquil and Cuenca get a different amount from the land around them?

**Method:** for the coast, take the mainland cells whose centre is within 50 km of a sea cell and compare strokes per km² with the cells 50 to 150 km from the sea, and with all of mainland Ecuador further in; north and south of 2 S also apart, and once with only the coast cells whose four corners are on land. For the Galápagos, take the cells whose centre is on an island (all islands, Isabela alone, and the other islands) and compare with the sea cells within 100 km; sea cells that an island's outline passes through are left out of the sea. For a city, take the cells whose centre is within 25 km of the city centre and compare with the land cells 50 to 150 km away. 1.00 means no different. Land is any cell whose centre is in Ecuador, Colombia or Peru; sea cells are never land. The range (95 %) comes from resampling the seven years 2,000 times. Every test is run in both networks, FLASHMAP (the map) and WGLC (WWLLN). `test.py` does all of it, on ground strokes 2019-2025.

**FLASHMAP**

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the area around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Coast** (land within 50 km of the sea) against land 50-150 km from the sea | 39 | 1.274 | 112 | 2.800 | **0.455** | 0.362-0.510 | 0 of 7 |
| Coast against all land in Ecuador further in | 39 | 1.274 | 280 | 5.900 | 0.216 | 0.128-0.313 | 0 of 7 |
| Coast north of 2 S against land 50-150 km from the sea north of 2 S | 22 | 1.217 | 68 | 3.609 | 0.337 | 0.284-0.379 | 0 of 7 |
| Coast south of 2 S against land 50-150 km from the sea south of 2 S | 17 | 1.346 | 44 | 1.548 | 0.869 | 0.578-1.173 | 2 of 7 |
| Coast, cells wholly on land, against land 50-150 km from the sea | 24 | 1.525 | 112 | 2.800 | 0.545 | 0.428-0.620 | 0 of 7 |
| **Galápagos, all islands,** against sea within 100 km | 9 | 0.188 | 62 | 0.034 | **5.500** | 3.483-9.760 | 7 of 7 |
| Isabela against sea within 100 km | 7 | 0.193 | 48 | 0.035 | 5.482 | 3.043-10.596 | 7 of 7 |
| The other islands against sea within 100 km | 2 | 0.170 | 38 | 0.035 | 4.794 | 3.741-6.646 | 6 of 7 |
| **Quito** | 4 | 11.970 | 76 | 5.013 | **2.388** | 1.857-3.001 | 7 of 7 |
| Guayaquil | 1 | 2.811 | 63 | 2.109 | 1.333 | 0.801-1.732 | 4 of 7 |
| Cuenca | 2 | 4.724 | 77 | 3.260 | 1.449 | 1.196-1.725 | 7 of 7 |
| All three cities together | 7 | 8.593 | 182 | 3.766 | 2.282 | 1.863-2.694 | 7 of 7 |

**WGLC, the same cells and years**

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the area around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Coast** (land within 50 km of the sea) against land 50-150 km from the sea | 39 | 1.059 | 112 | 2.121 | **0.500** | 0.406-0.557 | 0 of 7 |
| Coast against all land in Ecuador further in | 39 | 1.059 | 280 | 3.527 | 0.300 | 0.195-0.414 | 0 of 7 |
| Coast north of 2 S against land 50-150 km from the sea north of 2 S | 22 | 0.974 | 68 | 2.907 | 0.335 | 0.287-0.390 | 0 of 7 |
| Coast south of 2 S against land 50-150 km from the sea south of 2 S | 17 | 1.169 | 44 | 0.904 | 1.294 | 0.908-1.637 | 3 of 7 |
| Coast, cells wholly on land, against land 50-150 km from the sea | 24 | 1.211 | 112 | 2.121 | 0.571 | 0.470-0.636 | 0 of 7 |
| **Galápagos, all islands,** against sea within 100 km | 9 | 0.169 | 62 | 0.040 | **4.242** | 3.012-7.115 | 7 of 7 |
| Isabela against sea within 100 km | 7 | 0.175 | 48 | 0.043 | 4.080 | 2.499-7.513 | 7 of 7 |
| The other islands against sea within 100 km | 2 | 0.149 | 38 | 0.041 | 3.630 | 2.618-4.313 | 6 of 7 |
| **Quito** | 4 | 4.580 | 76 | 3.460 | **1.324** | 1.078-1.591 | 6 of 7 |
| Guayaquil | 1 | 3.218 | 63 | 1.597 | 2.015 | 1.267-2.571 | 5 of 7 |
| Cuenca | 2 | 1.943 | 77 | 2.007 | 0.968 | 0.765-1.173 | 2 of 7 |
| All three cities together | 7 | 3.632 | 182 | 2.541 | 1.429 | 1.267-1.615 | 7 of 7 |

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from what is around it with nothing special there.
- **Made-up islands:** the Galápagos' own shape of 9 cells moved to 1,000 places at sea where all its cells are at least 50 km from land, tested the same way. In FLASHMAP the middle one is at 0.879, one in twenty at 1.515 or more, and the highest at 2.847; WGLC: 0.881, 1.539 and 2.860. Also, as for Papua New Guinea, 1,000 patches of sea (the sea within 25 km of a random point at least 50 km from land) against the sea within 100 km: middle 0.887, one in twenty at 1.899 or more, highest 5.684 (WGLC 0.888, 2.017, 5.462). The open sea in the box has 0.429 strokes per km² a year here and 0.285 in WGLC.
- **Cities:** the city test on 1,000 random places on the mainland (points drawn evenly), and on 1,000 random places in the same kind of land: the coast strip for Guayaquil, the Andes (the rough lines of `check.py`) for Quito and Cuenca. On the mainland the middle one is at 0.895 in FLASHMAP, one in twenty at 2.015 or more, one in twenty at 0.252 or less (WGLC 0.839, 2.255, 0.197). In the Andes: middle 0.558, one in twenty at 1.958 or more (WGLC 0.474, 1.717). In the coast strip: middle 0.408, one in twenty at 1.549 or more (WGLC 0.415, 2.139).
- **The coast** is one strip along the whole country, so it has no random copies. The check for it is the second network.

| Place | Times the area around, FLASHMAP | As far from 1, same side | Times the area around, WGLC | As far from 1, same side |
|---|---|---|---|---|
| Galápagos, all islands (moved shapes / sea patches) | 5.500 | 0 / 2 of 1000 | 4.242 | 0 / 2 of 1000 |
| Isabela (sea patches) | 5.482 | 2 of 1000 | 4.080 | 2 of 1000 |
| The other islands (sea patches) | 4.794 | 2 of 1000 | 3.630 | 3 of 1000 |
| Quito (random places on the mainland / in the Andes) | 2.388 | 11 / 11 of 1000 | 1.324 | 241 / 104 of 1000 |
| Guayaquil (on the mainland / in the coast strip) | 1.333 | 190 / 97 of 1000 | 2.015 | 78 / 67 of 1000 |
| Cuenca (on the mainland / in the Andes) | 1.449 | 147 / 107 of 1000 | 0.968 | 642 / 803 of 1000 |
| All three cities together (on the mainland) | 2.282 | 19 of 1000 | 1.429 | 200 of 1000 |

**Reading:**
- **The Galápagos are nearly empty, but they get more ground lightning than the sea around them, and both networks find it.** 0.19 strokes per km² a year, against 5.19 for the whole country (`quality.md`), but 5.5 times the sea within 100 km here and 4.2 times in WGLC, in every one of the seven years. None of 1,000 made-up islands of the same shape does as much, in either network, and 2 of 1,000 sea patches. The sea around the islands is itself very dark (0.034 here, 0.040 in WGLC), much darker than the open sea of the whole box (0.429), so "five times" is a ratio of small numbers.
- **The coast is darker than the land further in, but not empty as in Peru.** The strip within 50 km of the sea has 0.455 times the strokes of the next strip in (0.500 in WGLC), in every year. Keeping only cells wholly on land changes little (0.545 and 0.571). North of 2 S the coast is at a third of the next strip in both networks (0.337 and 0.335). South of 2 S, around the Gulf of Guayaquil, the networks disagree: 0.869 here and 1.294 in WGLC, both with ranges that cross 1. There the land further in is the dry southern slope (1.548 per km² a year), not bright.
- **Quito stands out here, much less in the second network.** Its four cells have 2.39 times the land around them in FLASHMAP, in every year, and only 11 of 1,000 random places in the Andes do as much. In WGLC it is 1.32, above 1 in six of seven years, but 104 of 1,000 places in the Andes do as much. Its cells hold the brightest cell in the country, just south-east of the city centre (`quality.md`), which WGLC has at less than half this grid's figure. So: shown in one network, not in the other.
- **Guayaquil and Cuenca show nothing firm.** Guayaquil is 1.33 here and 2.02 in WGLC, with 97 and 67 of 1,000 places in the coast strip doing as much; it is one cell. Cuenca is 1.45 here (107 of 1,000 in the Andes as high) and 0.97 in WGLC.

**What could mislead:**
- **This does not show why.** The test compares a place with what is around it; it cannot tell a city from the mountains it sits in, or an island from its volcanoes.
- **Quito sits in a narrow valley between high volcanic ranges.** Its land around takes in the dark western slope towards the coast as well as the high Andes, so a high figure is partly what its place gives without a city. Mountains, the valley, or something in the way GLD360 sees this area could all explain it, and the two networks disagree on its size.
- **Galápagos cells are mostly sea,** and their land is high volcanoes, so "island" here means a few cells that are part land. The made-up islands lie at least 50 km from land, anywhere in the box from 95 W to the coast; the sea near the islands is much darker than the open sea of the box on average (0.034 against 0.429).
- **The coast cells also hold sea,** and the coast strip is narrow: 39 cells along the whole country.
- **One to four cells per city.** A city centre can sit near a cell's edge, and the cells also hold countryside or, for Guayaquil, water.
- **Seven years,** and one network for the map. WGLC's share of this grid is higher in the west (coast and islands about 0.9) than inland (about 0.55), see `quality.md`, so a coast-against-inland ratio is not the same in the two.

City centres: typed in by hand, to a hundredth of a degree. Borders: the project's `data/borders.json` (Natural Earth). WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
