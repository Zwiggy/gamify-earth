# Peru: what does lightning prefer?
The data is a count per day in cells of about 28 km (at Peru's latitudes 28 km north-south and 26 to 28 km east-west), so it cannot see a mast. It can see things 30 km wide or more. So the test asks three things: does the coast get a different amount of lightning from the land further in, does Lake Titicaca get a different amount from the land around it, and do Peru's big cities?

**Method:** for the coast, take the land cells in Peru whose centre is within 50 km of a sea cell and compare strokes per km² with the land cells 50 to 150 km from the sea (the next strip in, the western slope of the Andes), and with all land in Peru further in; north and south of 8 S also apart, and once with only the coast cells whose four corners are on land. For Lake Titicaca, take the cells whose centre is on the lake, whole (with Bolivia's part) and Peru's part alone, and compare with the land cells within 100 km. For a city, take the cells whose centre is within 25 km of the city centre and compare with the land cells 50 to 150 km away. 1.00 means no different. Land is any cell whose centre is in Peru, Ecuador, Colombia, Brazil, Bolivia or Chile and not on a lake; sea cells are never land. The range (95 %) comes from resampling the seven years 2,000 times. Every test is run in both networks, FLASHMAP (the map) and WGLC (WWLLN). `test.py` does all of it, on ground strokes 2019-2025.

**FLASHMAP**

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Coast** (land within 50 km of the sea) against land 50-150 km from the sea | 106 | 0.013 | 286 | 3.053 | **0.004** | 0.002-0.009 | 0 of 7 |
| Coast against all land in Peru further in | 106 | 0.013 | 1590 | 7.750 | 0.002 | 0.001-0.004 | 0 of 7 |
| Coast north of 8 S against land 50-150 km from the sea north of 8 S | 31 | 0.034 | 73 | 0.558 | 0.061 | 0.015-0.119 | 0 of 7 |
| Coast south of 8 S against land 50-150 km from the sea south of 8 S | 75 | 0.004 | 213 | 3.927 | 0.001 | 0.001-0.002 | 0 of 7 |
| Coast, cells wholly on land, against land 50-150 km from the sea | 47 | 0.019 | 286 | 3.053 | 0.006 | 0.003-0.012 | 0 of 7 |
| Lake Titicaca, whole | 11 | 8.992 | 88 | 9.443 | 0.952 | 0.890-1.023 | 3 of 7 |
| Lake Titicaca, cells in Peru | 7 | 9.309 | 88 | 9.443 | 0.986 | 0.918-1.069 | 3 of 7 |
| Lima | 2 | 0.008 | 42 | 3.367 | 0.002 | 0.000-0.006 | 0 of 7 |
| Arequipa | 2 | 1.503 | 72 | 7.851 | 0.191 | 0.122-0.271 | 0 of 7 |
| Cusco | 4 | 8.393 | 79 | 12.484 | 0.672 | 0.613-0.726 | 0 of 7 |
| Iquitos | 4 | 9.051 | 76 | 8.705 | 1.040 | 0.845-1.281 | 2 of 7 |
| Pucallpa | 2 | 6.964 | 83 | 10.804 | 0.645 | 0.507-0.758 | 0 of 7 |
| All five cities together | 14 | 6.221 | 352 | 9.239 | 0.673 | 0.615-0.734 | 0 of 7 |

**WGLC, the same cells and years**

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Coast** (land within 50 km of the sea) against land 50-150 km from the sea | 106 | 0.012 | 286 | 1.033 | **0.011** | 0.003-0.025 | 0 of 7 |
| Coast against all land in Peru further in | 106 | 0.012 | 1590 | 2.961 | 0.004 | 0.001-0.009 | 0 of 7 |
| Coast north of 8 S against land 50-150 km from the sea north of 8 S | 31 | 0.032 | 73 | 0.218 | 0.145 | 0.026-0.262 | 0 of 7 |
| Coast south of 8 S against land 50-150 km from the sea south of 8 S | 75 | 0.003 | 213 | 1.318 | 0.002 | 0.001-0.004 | 0 of 7 |
| Coast, cells wholly on land, against land 50-150 km from the sea | 47 | 0.015 | 286 | 1.033 | 0.014 | 0.004-0.031 | 0 of 7 |
| Lake Titicaca, whole | 11 | 3.522 | 88 | 2.899 | 1.215 | 1.146-1.282 | 7 of 7 |
| Lake Titicaca, cells in Peru | 7 | 3.626 | 88 | 2.899 | 1.251 | 1.170-1.339 | 7 of 7 |
| Lima | 2 | 0.008 | 42 | 1.158 | 0.007 | 0.000-0.019 | 0 of 7 |
| Arequipa | 2 | 0.441 | 72 | 2.492 | 0.177 | 0.109-0.243 | 0 of 7 |
| Cusco | 4 | 2.677 | 79 | 4.727 | 0.566 | 0.479-0.641 | 0 of 7 |
| Iquitos | 4 | 3.631 | 76 | 3.707 | 0.980 | 0.835-1.208 | 1 of 7 |
| Pucallpa | 2 | 2.197 | 83 | 3.996 | 0.550 | 0.435-0.674 | 0 of 7 |
| All five cities together | 14 | 2.192 | 352 | 3.456 | 0.634 | 0.591-0.690 | 0 of 7 |

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from the land around it with no city or lake there at all.
- **Cities:** the city test on 1,000 random places in Peru (points drawn evenly over the country). In FLASHMAP the middle one is at 0.949; one in twenty is at 1.888 or more, one in twenty at 0.006 or less. WGLC: 0.92, 1.897 and 0.005. The spread is huge because a place in the coast strip sits next to the Andes. For Lima, on the coast, also 1,000 random places in the coast strip: there the middle one is at 0.002 in FLASHMAP and 0.003 in WGLC.
- **Lake Titicaca:** the lake's own shape of 11 cells moved to 1,000 random places in Peru where all its cells are land, and again to 1,000 places in the southern Andes only (south of 10 S, inland of the coast strip and west of the rough line along the foot of the eastern slope used in `check.py`), tested the same way.
- **The coast** is one strip along the whole country, so it has few places to be moved to; see the next table.

| Place | Times the land around, FLASHMAP | As far from 1, same side | Times the land around, WGLC | As far from 1, same side |
|---|---|---|---|---|
| Lake Titicaca, whole (moved shapes, Peru / southern Andes) | 0.952 | 433 / 454 of 1000 | 1.215 | 213 / 357 of 1000 |
| Lake Titicaca, cells in Peru (moved shapes, Peru / southern Andes) | 0.986 | 507 / 481 of 1000 | 1.251 | 204 / 339 of 1000 |
| Lima (random places in Peru / in the coast strip) | 0.002 | 41 / 519 of 1000 | 0.007 | 53 / 629 of 1000 |
| Arequipa | 0.191 | 105 of 1000 | 0.177 | 92 of 1000 |
| Cusco | 0.672 | 276 of 1000 | 0.566 | 239 of 1000 |
| Iquitos | 1.040 | 362 of 1000 | 0.980 | 587 of 1000 |
| Pucallpa | 0.645 | 268 of 1000 | 0.550 | 234 of 1000 |
| All five cities together | 0.673 | 278 of 1000 | 0.634 | 269 of 1000 |

**The coast against chance.** Added in review (`tools/moved.py`). The strip of 106 cells was moved inland to every place where at least 80 % of it falls on Peruvian land more than 100 km from the sea, and compared with Peru's other land within 100 km of it. The real coast is compared that way too.

| Place | Network | Times the land around | Places tried | Middle | 95 % between | Lowest and highest | As far from 1, same side |
|---|---|---|---|---|---|---|---|
| The coast | FLASHMAP | 0.005 | 102 | 1.13 | 0.88-1.56 | 0.816-1.69 | 0 |
| The coast | WGLC | 0.012 | 102 | 1.10 | 0.82-1.46 | 0.753-1.56 | 0 |

No inland place comes near it. The 102 places overlap a lot, because the strip is as long as the country, so they are few separate trials. But single cells say the same: of Peru's 1,304 cells more than 150 km from the sea, not one has as little lightning as the coast has on average. The darkest of them has 13 times as much here and 5 times as much in WGLC.

**Reading:**
- **The coast gets almost no ground lightning, and both networks find it.** The strip within 50 km of the sea has 0.004 times the strokes of the next strip in (0.011 in WGLC), in every one of the seven years. Keeping only cells wholly on land changes nothing (0.006 and 0.014). South of 8 S it is close to nought in both (0.001 and 0.002). North of 8 S, in Piura, Tumbes and Lambayeque, the coast is less empty (0.061 here, 0.145 in WGLC), but so is the land behind it (0.558 and 0.218 per km² a year).
- **Lake Titicaca shows nothing.** 0.95 here and 1.22 in WGLC, taken whole; these are the same figures countries/BO found for the whole lake, so the two scripts agree. Moved over Peru or over the southern Andes, the lake's shape does as much in 433 to 507 of 1,000 places here and in 204 to 357 of 1,000 in WGLC. As in Bolivia, the two networks lean different ways: WGLC puts the lake above the land around it in all seven years, this grid in three.
- **The cities show nothing of their own.** Lima is at nought, but so is the coast strip it sits in: half the random places in the strip are as low. Cusco and Pucallpa are at about 0.6 in both networks, and one random place in four is as low. Iquitos is close to 1. Arequipa is low in both (0.19 and 0.18), and one random place in ten is as low. No city has more lightning than the land around it.

**What could mislead:**
- **This does not show why the coast is dark.** It shows only that both networks find almost nothing there.
- **"Times the land around" is a ratio of small numbers on the coast.** With 0.013 strokes per km² a year, a few storms can move the figure a lot (see the ranges).
- **Arequipa sits on the dry western slope, below the bright high Andes.** Its land around mixes the empty coast side and the bright high plain, so a low figure is what its place would give without a city. The test compares a place with the land around it; it cannot tell a city from the slope it is built on.
- **Cusco and Pucallpa** have bright land around them: Cusco's ring of land reaches towards the brightest cells in Peru, at 13.1 S, 70.4 to 70.9 W (`quality.md`), Pucallpa in the bright lowlands. A city in a slightly darker patch is not shown to be the cause.
- **Lake Titicaca's 11 cells include shore,** and its land around includes the high plain of both countries and the mountains east of the lake. The two networks disagree on which way it leans, and neither is beyond its controls.
- **Two to four cells per city.** A city centre can sit near a cell's edge, and the cells also hold countryside or, for Lima, sea.
- **Seven years,** and one network for the map. The two networks disagree on the season in the northern Andes and drift apart over the years (see `quality.md`).

Lakes: Natural Earth, public domain, https://www.naturalearthdata.com . City centres: typed in by hand, to a hundredth of a degree. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
