# Panama: what does lightning prefer?
The data is a count per day in cells of about 28 km (at Panama's latitudes 28 km north-south and 27.5 km east-west), so it cannot see a mast. It can see things 30 km wide or more. Panama is a narrow isthmus between two seas, so the test asks: does the land get a different amount of lightning from the sea on each side, does the Pacific side get a different amount from the Caribbean side, and do Gatún Lake, the islands and the three biggest cities get a different amount from what is around them? All the tests and controls below were chosen before any of them was run.

**Method:** land is a cell whose centre is inside any country of the project's border file and not on a lake; sea is every other cell. The sea is split into the Pacific and the Caribbean by flooding it from one point in each (`sides.py`), so the split follows the land and is not drawn by hand. Sea cells that a line of Panama's border passes through are left out of the sea.
- **Land against sea:** the mainland cells within 50 km of a Pacific sea cell (the Pacific coast strip) against the Pacific sea cells within 100 km of that strip; the same for the Caribbean.
- **Pacific side against Caribbean side:** each cell of Panama goes to the side of the nearer ocean. The same split for Costa Rica, next door, is shown as a comparison, not a control.
- **Gatún Lake** (Natural Earth's lakes): no cell centre is on it, so the test takes the one cell holding the largest part of it (9.125 N 79.875 W, which holds 70 % of the lake; the lake is 40 % of that cell) against the land cells within 100 km. This rule was settled before the first run but written into the script only after that run stopped on the empty lake.
- **Islands:** the cells whose centre is on one of Panama's islands, against the sea within 100 km. Only Coiba and Isla del Rey have a cell centre on them (one each); the two small islands, by Bocas del Toro and Isla San José, have none and are not tested.
- **Cities:** Panama City, Colón and David: the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away.

1.00 means no different. The range (95 %) comes from resampling the seven years 2,000 times. Every test is run in both networks, FLASHMAP (the map) and WGLC (WWLLN). `test.py` does all of it, on ground strokes 2019-2025.

**FLASHMAP**

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the area around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Pacific coast strip** against the Pacific within 100 km | 43 | 17.007 | 96 | 19.710 | 0.863 | 0.768-0.991 | 2 of 7 |
| **Caribbean coast strip** against the Caribbean within 100 km | 32 | 14.826 | 78 | 22.947 | **0.646** | 0.600-0.707 | 0 of 7 |
| **Pacific side of Panama** against the Caribbean side | 58 | 17.726 | 43 | 14.655 | 1.210 | 1.154-1.267 | 7 of 7 |
| Comparison: Pacific side of Costa Rica against its Caribbean side | 46 | 13.187 | 20 | 6.856 | 1.923 | 1.754-2.111 | 7 of 7 |
| Gatún Lake (the cell holding most of it) against land within 100 km | 1 | 22.738 | 19 | 20.267 | 1.122 | 0.993-1.244 | 6 of 7 |
| Panama's islands (Coiba, Isla del Rey) against the sea within 100 km | 2 | 16.203 | 45 | 18.253 | 0.888 | 0.814-0.983 | 1 of 7 |
| Panama City | 2 | 34.540 | 25 | 18.346 | 1.883 | 1.697-2.058 | 7 of 7 |
| Colón | 1 | 26.820 | 24 | 18.408 | 1.457 | 1.323-1.602 | 7 of 7 |
| David | 3 | 16.000 | 36 | 10.580 | 1.512 | 1.418-1.614 | 7 of 7 |
| All three cities together | 6 | 23.976 | 64 | 13.919 | 1.723 | 1.605-1.840 | 7 of 7 |

**WGLC, the same cells and years**

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the area around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Pacific coast strip** against the Pacific within 100 km | 43 | 6.500 | 96 | 11.148 | **0.583** | 0.526-0.639 | 0 of 7 |
| **Caribbean coast strip** against the Caribbean within 100 km | 32 | 6.584 | 78 | 13.806 | **0.477** | 0.434-0.523 | 0 of 7 |
| **Pacific side of Panama** against the Caribbean side | 58 | 6.819 | 43 | 6.311 | 1.080 | 1.038-1.130 | 7 of 7 |
| Comparison: Pacific side of Costa Rica against its Caribbean side | 46 | 6.184 | 20 | 3.825 | 1.617 | 1.479-1.744 | 7 of 7 |
| Gatún Lake (the cell holding most of it) against land within 100 km | 1 | 8.006 | 19 | 7.410 | 1.080 | 1.019-1.129 | 6 of 7 |
| Panama's islands (Coiba, Isla del Rey) against the sea within 100 km | 2 | 8.896 | 45 | 10.742 | 0.828 | 0.747-0.909 | 0 of 7 |
| Panama City | 2 | 10.623 | 25 | 7.407 | 1.434 | 1.275-1.561 | 6 of 7 |
| Colón | 1 | 12.670 | 24 | 7.122 | 1.779 | 1.633-1.958 | 7 of 7 |
| David | 3 | 6.692 | 36 | 4.685 | 1.429 | 1.314-1.539 | 7 of 7 |
| All three cities together | 6 | 8.996 | 64 | 5.762 | 1.561 | 1.481-1.622 | 7 of 7 |

The open sea, 50 km or more from land, is much darker than the sea along Panama: the open Pacific in the box has 4.848 strokes per km² a year here (WGLC 3.249) and the open Caribbean 6.760 (WGLC 4.532), against 19.7 and 22.9 in the sea within 100 km of the coast strips.

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from what is around it with nothing special there.
- **Made-up land:** each coast strip's own shape of cells moved by whole cells to 1,000 places in the same ocean where all its cells are open sea, tested the same way against the sea within 100 km. The Pacific strip fits in 811 different places, the Caribbean strip only in 320, so places were drawn with repeats. FLASHMAP, Pacific: middle 0.936, one in twenty at 0.754 or less, lowest 0.667; Caribbean: middle 0.908, one in twenty at 0.811 or less, lowest 0.756. WGLC, Pacific: 0.947, 0.774, 0.697; Caribbean: 0.917, 0.836, 0.801.
- **Made-up islands:** the islands' two cells moved to 1,000 places in the open Pacific. FLASHMAP middle 0.952, one in twenty at 0.734 or less; WGLC 0.960 and 0.753.
- **Gatún Lake:** its cell moved to 1,000 places on land in Panama, Costa Rica or Colombia. FLASHMAP middle 0.926, one in twenty at 1.842 or more; WGLC 0.921 and 1.895. One cell against what is around it varies a lot.
- **Cities:** the city test on 1,000 random places on Panama's mainland (points drawn evenly). FLASHMAP middle 0.96, one in twenty at 2.00 or more; WGLC 0.908 and 1.689.
- **The Pacific side against the Caribbean side has no random copies.** Its only checks are the years and the second network. **That is a weak control.** Costa Rica is a comparison, not a control.

| Place | Times the area around, FLASHMAP | As far from 1, same side | Times the area around, WGLC | As far from 1, same side |
|---|---|---|---|---|
| Pacific coast strip (made-up land) | 0.863 | 226 of 1000 | 0.583 | 0 of 1000 |
| Caribbean coast strip (made-up land) | 0.646 | 0 of 1000 | 0.477 | 0 of 1000 |
| Islands (made-up islands) | 0.888 | 270 of 1000 | 0.828 | 119 of 1000 |
| Gatún Lake (moved cell) | 1.122 | 329 of 1000 | 1.080 | 340 of 1000 |
| Panama City (random places) | 1.883 | 68 of 1000 | 1.434 | 143 of 1000 |
| Colón (random places) | 1.457 | 160 of 1000 | 1.779 | 33 of 1000 |
| David (random places) | 1.512 | 143 of 1000 | 1.429 | 144 of 1000 |
| All three cities together (random places) | 1.723 | 95 of 1000 | 1.561 | 80 of 1000 |

**Reading:**
- **The Caribbean coast gets less ground lightning than the sea just off it, and both networks find it.** The land within 50 km of the Caribbean has 0.646 times the strokes of the Caribbean within 100 km here and 0.477 in WGLC, in every year, and no made-up strip of sea does as little in either network. This is the opposite of what the open sea would suggest: the sea along Panama is three to four times brighter than the open sea in the box.
- **The Pacific coast: the networks disagree.** WGLC finds the Pacific coast strip darker than the sea off it (0.583, every year, no made-up strip as low). Here it is 0.863, and 226 of 1,000 made-up strips do as little. So: shown in one network, not in the other.
- **The Pacific side is brighter than the Caribbean side, in every year, in both networks,** but by much less in WGLC: 1.210 here, 1.080 there. Costa Rica next door shows the same direction, more strongly (1.923 and 1.617). With no random control this is a description, not a finding. `quality.md` shows that the lead comes from the dark north-west (Bocas del Toro), that around the Canal the Caribbean side is the brighter, and that WGLC sees the Caribbean side a little better than this grid does.
- **Gatún Lake shows nothing.** 1.122 here and 1.080 in WGLC, and a third of the moved cells do as much. Its cell is next to the busiest cell of the country (`quality.md`), which was known before the test was chosen; the test itself is one cell, 40 % lake.
- **The islands show nothing.** Coiba and Isla del Rey together are at 0.888 and 0.828 of the sea around them, and 270 and 119 of 1,000 made-up islands do as little.
- **The cities are all above the land around them, in nearly every year, in both networks, but none is shown.** Panama City is at 1.88 here (68 of 1,000 random places as high) and 1.43 in WGLC (143). Colón is at 1.46 here (160) and 1.78 in WGLC (33). David is at about 1.5 in both (143 and 144). All three together: 1.72 and 1.56, with 95 and 80 of 1,000 random places as high. Not one is beyond one in twenty in both networks.

**What could mislead:**
- **This does not show why.** The test compares a place with what is around it; it cannot tell a coast from the hills behind it, or a city from the bay it sits on.
- **The coast strips are not pure land.** Panama is narrow, so a cell within 50 km of the sea often holds sea too, and the Caribbean strip takes in the dark north-west (Bocas del Toro), the darkest part of the country in both networks (`quality.md`).
- **The made-up land is a weak match.** It shows how much a strip of open sea differs from the sea around it, but the real strips sit beside coastal sea, which is much brighter than the open sea. Sea near a coast can be bright for reasons of its own (winds off the land at night, warm shallow water), so "land darker than the sea off it" may say as much about that sea as about the land. The Caribbean strip fits in only 320 different places at sea.
- **Panama City and Colón lie on the bright band along the Canal,** between the Gulf of Panama and the bright cells by Gatún Lake. Their land around takes in the darker Azuero peninsula and parts of the west, so a high figure is partly what their place gives without a city. David sits on the Pacific plain below the mountains of Chiriquí.
- **One to three cells per city, one cell for the lake.** A centre can sit near a cell's edge.
- **The Pacific and Caribbean sides and the bands in `quality.md`:** the sides come from the nearer ocean, not from the mountains' crest; the bands are two lines of longitude typed in by hand.
- **Seven years,** and one network for the map. WGLC's share of this grid is higher on the Caribbean side (`quality.md`), so a Pacific-against-Caribbean ratio is not the same in the two.

City centres: typed in by hand, to a hundredth of a degree. Lakes: Natural Earth, public domain, https://www.naturalearthdata.com . Borders: the project's `data/borders.json` (Natural Earth). WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
