# Venezuela: what does lightning prefer?
Lake Maracaibo is known as the place with the most lightning on Earth. The data is a number per month and 9 km cell, 2010-2025, so masts cannot be tested here. Water can: does the lake get more than the land around it, and is that simply because it is water?

**Method:** add up the strokes on the cells of a water body, per km². Do the same for the land cells whose centre is within a stated distance of it, inside Venezuela. The ratio is "times the land around": 1.00 means no different. The ranges (95 %) come from resampling the 16 years 2,000 times. `test.py` does all of it. The numbers per km² are about three times too low (quality.md); the ratios do not depend on that.

| Water | Cells | Strokes per km² a year | Land cells | Strokes per km² a year | Times the land around | Range |
|---|---|---|---|---|---|---|
| **Lake Maracaibo, against land within 100 km** | 97 | 20.9 | 537 | 5.4 | **3.87** | 3.61-4.13 |
| The south of the lake (south of 9.8 N), same land | 53 | 25.4 | 537 | 5.4 | 4.71 | 4.41-5.03 |
| The north of the lake, same land | 44 | 15.4 | 537 | 5.4 | 2.86 | 2.60-3.13 |
| Land within 15 km of the lake, against land 50 to 100 km away | 36 | 8.4 | 316 | 5.1 | 1.67 | 1.57-1.77 |
| **Guri reservoir, against land within 50 km** | 8 | 1.6 | 147 | 1.3 | **1.20** | 1.11-1.31 |
| Guri reservoir, against land within 100 km | 8 | 1.6 | 415 | 1.2 | 1.29 | 1.18-1.41 |

The lake by season, against the same land (strokes per km² in those three months):

| Months | Lake | Land | Times the land around | Range |
|---|---|---|---|---|
| January to March | 1.1 | 0.4 | 2.83 | 1.95-3.85 |
| April to June | 5.7 | 1.5 | 3.80 | 3.47-4.07 |
| July to September | 4.7 | 1.3 | 3.50 | 3.20-3.82 |
| October to December | 9.3 | 2.1 | 4.34 | 4.02-4.69 |

**Reading:** the lake gets about four times the lightning of the land around it, in every season and in every resampling of the years. The south of the lake gets more than the north, and the busiest cell of the whole country, 45 strokes per km² a year, lies on the water at 9.6 N, 71.8 W, off the mouth of the Catatumbo river. The shore shares in it: land within 15 km has two thirds more than land further off. The lake is 1.3 % of the mapped area and holds 11 % of the strokes.

Water alone does not explain it. The Guri reservoir, the country's other large water body, has only 1.2 to 1.3 times the land around it. So a lake helps a little, and Lake Maracaibo does something more. The usual explanation is its setting: warm water in a bowl of high mountains, where night winds from the Andes meet over the lake. This test says nothing about that; it only shows that being water is not enough.

**Compared with chance.** The outline of the lake was moved to 2,134 other places in the country and compared with the land within 100 km of each, in the same way (`chance.py`, added in review). In the middle those places get 0.98 times the land around them, 95 % lie between 0.61 and 1.49, and the highest gets 2.09. None comes near the lake's 3.87.

**What could mislead:**
- **A second network agrees on the lake.** On half-degree cells, FLASHMAP (ground strokes, 2019-2025) has 36 strokes per km² a year on the lake against 11 on the land to the west of 69.5 W and north of 8 N: 3.2 times. This data gives 3.8 times for the same cells. So the result does not hang on one network, though the size is uncertain by a fifth or so.
- **The land around the lake includes the high Andes**, which are very dark on the map. Without them the lake's lead would be smaller. Land in Colombia, west of the lake, is not in the comparison.
- **Radio waves travel better over water.** A network could locate strokes over a lake more easily than over mountains. Guri, also water, shows little, which speaks against a large effect of that kind, but Guri is small.
- **This data flatters lakes.** In the Congo, where the second network is fine enough to test four lakes, this data gives the water a fifth to a half more than the second network does (pull request #12). Lake Maracaibo's lead is far larger than that, but Guri's 1.2 is within it and may be nothing.
- **Guri is 8 cells** whose centre falls on Natural Earth's outline of the reservoir, about 1,000 km² of its 4,000. Its range only measures how the years vary.
- **The season in this data is flattened** (quality.md), so the table by season should be read for "every season", not for which season is strongest.
- Cloud and ground strokes are not separated. Nothing was tested about masts, towers or the ground itself; the cells are far too coarse.

Lake outline for Guri: Natural Earth, public domain. FLASHMAP: https://doi.org/10.5281/zenodo.17376946 .
