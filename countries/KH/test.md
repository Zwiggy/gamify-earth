# Cambodia: what does lightning prefer?
The data is a count per day in cells of 27.8 km north-south and about 27 km east-west, so it cannot see a mast. It can see things 30 km wide or more. So the test asks three things: does the Tonle Sap get a different amount of lightning from the land around it, does the coast on the Gulf of Thailand get a different amount from the land further in, and do Phnom Penh, Siem Reap and Battambang?

**Method:** for a city, take the cells whose centre is within 25 km of the city centre and compare strokes per km² with the land cells 50 to 150 km away. For the lake, take the cells whose centre is on it and compare with the land cells within 100 km. For the coast, take the land cells in Cambodia whose centre is within 50 km of a sea cell and compare them with the land cells in Cambodia 50 to 150 km from the sea; then the same on the Thai and Vietnamese coasts of the gulf beside it. 1.00 means no different. Land is any cell whose centre is in Cambodia, Thailand, Laos or Vietnam and not on the lake; sea cells are never land. The range (95 %) comes from resampling the seven years 2,000 times. Everything is run in a second network, WGLC (WWLLN), on the same cells and years. `test.py` does all of it, on ground strokes 2019-2025.

**Which outline of the Tonle Sap.** The lake grows and shrinks with the season. The outline used is Natural Earth's (1:10 million): 2,549 km², 103.69 to 104.62 E, 12.38 to 13.27 N. Three cells have their centre on it. That is about the dry-season size: FAO's text on the Tonle Sap ecosystem (https://www.fao.org/4/AB561E/ab561e06.htm, read on 2026-12-28) says the lake goes "from about 2 500 km2" in the dry season "to over 10 000 km2" in the flood season, "according to some sources, even to almost 16 000 km2". So the test is done a second time on a larger area: the lake and all cells within 25 km of its outline, 18 cells and 13,559 km², against the land 50 to 150 km from the outline. This larger area is not a measured flood outline; it holds the lake, the land it floods and more.

**FLASHMAP (GLD360 network)**

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Phnom Penh | 3 | 12.30 | 83 | 16.75 | 0.73 | 0.64-0.84 | 0 of 7 |
| Siem Reap | 1 | 13.50 | 84 | 16.77 | 0.81 | 0.67-0.94 | 1 of 7 |
| Battambang | 2 | 16.85 | 78 | 17.69 | 0.95 | 0.85-1.07 | 3 of 7 |
| All three cities together | 6 | 14.01 | 185 | 17.13 | 0.82 | 0.76-0.88 | 0 of 7 |
| **Tonle Sap** (Natural Earth outline) | 3 | 12.27 | 64 | 16.11 | **0.76** | 0.65-0.86 | 0 of 7 |
| Tonle Sap and the land within 25 km of its outline | 18 | 15.04 | 124 | 16.55 | 0.91 | 0.86-0.96 | 1 of 7 |
| **Coast of Cambodia** (land within 50 km of the sea) | 16 | 21.69 | 62 | 17.55 | **1.24** | 1.15-1.35 | 7 of 7 |
| Coast of Thailand, south-east (east of 101 E, south of 13.5 N) | 11 | 26.24 | 11 | 21.60 | 1.21 | 1.17-1.27 | 7 of 7 |
| Coast of Vietnam, west coast (west of 105.5 E) | 15 | 15.52 | 10 | 15.37 | 1.01 | 0.90-1.14 | 3 of 7 |

**WGLC (WWLLN network), same cells and years**

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Phnom Penh | 3 | 1.24 | 83 | 1.72 | 0.72 | 0.58-0.87 | 1 of 7 |
| Siem Reap | 1 | 1.39 | 84 | 1.65 | 0.84 | 0.57-1.11 | 2 of 7 |
| Battambang | 2 | 1.52 | 78 | 1.75 | 0.87 | 0.78-0.98 | 1 of 7 |
| All three cities together | 6 | 1.36 | 185 | 1.74 | 0.78 | 0.72-0.83 | 0 of 7 |
| **Tonle Sap** (Natural Earth outline) | 3 | 1.49 | 64 | 1.53 | **0.98** | 0.77-1.16 | 3 of 7 |
| Tonle Sap and the land within 25 km of its outline | 18 | 1.55 | 124 | 1.66 | 0.93 | 0.77-1.05 | 2 of 7 |
| **Coast of Cambodia** (land within 50 km of the sea) | 16 | 2.98 | 62 | 1.68 | **1.77** | 1.63-1.93 | 7 of 7 |
| Coast of Thailand, south-east | 11 | 2.96 | 11 | 1.91 | 1.55 | 1.43-1.67 | 7 of 7 |
| Coast of Vietnam, west coast | 15 | 2.06 | 10 | 1.65 | 1.25 | 1.08-1.42 | 6 of 7 |

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from the land around it with no city or lake there at all.
- For the cities: the city test on 1,000 random places in Cambodia (points drawn evenly over the country). The middle one is at 0.99 in this grid; one in twenty is at 0.73 or less, one in twenty at 1.38 or more. In WGLC: 1.00, 0.69 and 1.52.
- For the lake: the lake's own three-cell shape moved to 1,000 random places on land with its first cell in Cambodia, tested the same way. Middle 0.99; one in twenty at 0.78 or less, one in twenty at 1.21 or more. In WGLC: 0.99, 0.73 and 1.26.
- For the larger lake area: its 18-cell shape moved the same way, against the land 25 to 125 km from it. Middle 0.99; one in twenty at 0.81 or less, one in twenty at 1.15 or more. In WGLC: 1.02, 0.73 and 1.22.

| Place | FLASHMAP | Random places as far from 1, same side | WGLC | Random places as far from 1, same side |
|---|---|---|---|---|
| Phnom Penh | 0.73 | 58 of 1000 | 0.72 | 68 of 1000 |
| Siem Reap | 0.81 | 115 of 1000 | 0.84 | 190 of 1000 |
| Battambang | 0.95 | 409 of 1000 | 0.87 | 214 of 1000 |
| All three cities together | 0.82 | 127 of 1000 | 0.78 | 120 of 1000 |
| Tonle Sap (lake control) | 0.76 | 22 of 1000 | 0.98 | 432 of 1000 |
| Tonle Sap and land within 25 km (its own control) | 0.91 | 177 of 1000 | 0.93 | 255 of 1000 |

**For the coast,** a control was added in review (`tools/moved.py`). The strip of 16 coast cells was moved to every inland place where at least 80 % of it falls on Cambodian land more than 100 km from the sea, and compared with Cambodia's other land within 100 km of it. The real coast is compared that way too, so its figures differ a little from those above.

| Place | Network | Times the land around | Places tried | Middle | 95 % between | Lowest and highest | As far from 1, same side |
|---|---|---|---|---|---|---|---|
| The coast | FLASHMAP | 1.266 | 82 | 0.98 | 0.83-1.09 | 0.812-1.11 | 0 |
| The coast | WGLC | 1.800 | 82 | 0.99 | 0.78-1.08 | 0.736-1.09 | 0 |

No moved strip comes near the coast in either network. The 82 places overlap a lot, so they are few separate trials. The other checks are the coasts beside it and the second network. Strokes per km² a year on land in Cambodia by distance from the sea (no land cell centre is within 25 km of a sea cell centre, as cells are about 27 km apart):

| Distance from the sea, km | Cells | FLASHMAP | WGLC | WGLC share |
|---|---|---|---|---|
| 25-50 | 16 | 21.69 | 2.98 | 0.137 |
| 50-75 | 13 | 20.91 | 2.23 | 0.107 |
| 75-100 | 20 | 17.28 | 1.63 | 0.094 |
| 100-125 | 15 | 16.14 | 1.47 | 0.091 |
| 125-150 | 14 | 16.33 | 1.48 | 0.090 |
| 150-175 | 11 | 15.57 | 1.51 | 0.097 |
| 175-200 | 25 | 17.02 | 1.66 | 0.097 |
| 200-225 | 26 | 17.34 | 1.78 | 0.103 |
| 225-250 | 21 | 16.58 | 1.76 | 0.106 |

**Reading:**
- **The coast gets more ground lightning than the land further in, in both networks and every year.** 1.24 times the land 50 to 150 km in, here; 1.77 in WGLC. It falls off over the first 100 km and is flat beyond. The Thai coast next to it does the same (1.21 and 1.55). The flat Vietnamese coast of the Mekong delta does not in this grid (1.01) and only a little in WGLC (1.25).
- **The two networks do not agree on how strong it is.** WGLC finds the coast much brighter, relative to inland, than this grid does: its share of this grid is 0.137 on the coast and 0.090 to 0.107 inland. Which one is nearer the truth cannot be told from here.
- **The Tonle Sap: not shown.** In this grid its three cells are at 0.76, and only 22 of 1,000 moved copies of its shape are as low. But WGLC puts the same cells at 0.98, an ordinary value (432 of 1,000 as far). The two networks disagree, so this is no finding. The larger area of lake and shore is a little low in both (0.91 and 0.93), but one moved copy in four to six is as low.
- **Phnom Penh is darker than the land around it, in both networks** (0.73 and 0.72, below 1 in every year here and six of seven in WGLC). But about one random place in 15 is as low (58 and 68 of 1,000), and the darkest cells of the country in both networks lie west and south-west of the city centre, not on it (see `quality.md`): the dark patch is wider than the city. So it is not put on the city.
- **Siem Reap and Battambang show nothing.** Siem Reap (0.81, one cell) is low in both, but one random place in five to nine is as low. Battambang is close to 1 here.

**What could mislead:**
- **The coast is also where the mountains are.** The Cardamom and Elephant mountains rise just behind most of Cambodia's coast, and the busiest cells of the country are there. The test cannot tell the sea from the hills; the flat Vietnamese coast, which is not brighter in this grid, hints that the hills count, but does not show it.
- **Coast cells hold some sea.** Even so they come out brighter, not darker.
- **The Thai and Vietnamese rows have few inland cells** (11 and 10): their land in the window is narrow.
- **The lake's size.** Natural Earth's outline is about the dry-season lake. The wet-season lake is over 10,000 km² (FAO, above), and the season with the most lightning (April and May, see `quality.md`) comes before the lake fills. The larger area tries to cover that, roughly.
- **Siem Reap and Battambang sit near the Tonle Sap,** and Phnom Penh on the Mekong at the edge of the lowland; their land around mixes lowland, lake shore and hills.
- **One to three cells per city.** A city centre can sit near a cell's edge, and the cells also hold countryside.
- **Seven years,** and one network for the map.

Lakes: Natural Earth, public domain, https://www.naturalearthdata.com . City centres: typed in by hand, to a hundredth of a degree. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
