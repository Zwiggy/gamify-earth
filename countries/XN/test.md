# Northern Cyprus: what does lightning prefer?
The cells are 9 km or coarser, so masts cannot be tested. The clearest thing the cells can show here is the island itself: does lightning prefer the land or the sea, and does that change with the season?

**Method:** the north is a strip of about 80 by 20 km with a long tail, too small for a good test alone. So the first test takes the whole island: its land against the sea within 75 km. The second sets the north against the same sea and against the rest of the island. Everything is run in two independent world networks, on their own cells and years. The range (95 %) comes from resampling whole years 2,000 times. `test.py` does all of it.

**The control.** The island's own shape was moved to every place in the sea around (31-37 N, 27.5-36 E) that is water and at least 25 km from land, and compared with the sea within 75 km of it in the same way. Places overlap, so they are not that many separate trials. The last column counts how many are as far from 1 on the same side.

**The island, WGLC, 2010-2025:**

| What | Season | Strokes per km2 a year | Beside it | Times | Range | Years above 1 | Moved shape, middle and 95 % | Moved shapes as far, same side |
|---|---|---|---|---|---|---|---|---|
| The island against the sea around | All year | 0.679 | 1.19 | 0.57 | 0.49-0.66 | 0 of 16 | 0.92, 0.73-1.07 | 0 of 2288 |
| The island against the sea around | June to August | 0.0165 | 0.00882 | 1.88 | 1.25-4.50 | 9 of 16 | 0.52, 0.05-2.78 | 201 of 2288 |
| The island against the sea around | September to November | 0.273 | 0.507 | 0.54 | 0.45-0.65 | 2 of 16 | 0.94, 0.72-1.16 | 0 of 2288 |
| The island against the sea around | December to February | 0.249 | 0.565 | 0.44 | 0.38-0.52 | 0 of 16 | 0.88, 0.67-1.18 | 0 of 2288 |
| The island against the sea around | March to May | 0.141 | 0.112 | 1.26 | 0.87-1.63 | 10 of 16 | 0.82, 0.60-1.20 | 44 of 2288 |

**The island, FLASHMAP, 2019-2025:**

| What | Season | Strokes per km2 a year | Beside it | Times | Range | Years above 1 | Moved shape, middle and 95 % | Moved shapes as far, same side |
|---|---|---|---|---|---|---|---|---|
| The island against the sea around | All year | 1.44 | 2.28 | 0.63 | 0.47-0.80 | 0 of 7 | 0.95, 0.75-1.24 | 0 of 381 |
| The island against the sea around | June to August | 0.115 | 0.0309 | 3.72 | 1.34-12.91 | 6 of 7 | 0.58, 0.04-2.49 | 0 of 381 |
| The island against the sea around | September to November | 0.627 | 1.02 | 0.61 | 0.39-0.92 | 2 of 7 | 0.98, 0.70-1.31 | 0 of 381 |
| The island against the sea around | December to February | 0.426 | 1.01 | 0.42 | 0.37-0.50 | 0 of 7 | 0.93, 0.68-1.31 | 0 of 381 |
| The island against the sea around | March to May | 0.269 | 0.222 | 1.21 | 0.95-1.39 | 5 of 7 | 0.86, 0.62-1.34 | 23 of 381 |

**The north, WGLC:**

| What | Season | Strokes per km2 a year | Beside it | Times | Range | Years above 1 |
|---|---|---|---|---|---|---|
| The north against the sea around the island | All year | 0.648 | 1.19 | 0.54 | 0.46-0.64 | 0 of 16 |
| The north against the sea around the island | June to August | 0.00985 | 0.00882 | 1.12 | 0.83-1.53 | 8 of 16 |
| The north against the sea around the island | September to November | 0.274 | 0.507 | 0.54 | 0.43-0.69 | 2 of 16 |
| The north against the sea around the island | December to February | 0.221 | 0.565 | 0.39 | 0.34-0.43 | 0 of 16 |
| The north against the sea around the island | March to May | 0.144 | 0.112 | 1.28 | 0.87-1.64 | 9 of 16 |
| The north against the rest of the island | All year | 0.648 | 0.701 | 0.92 | 0.80-1.03 | 7 of 16 |
| The north against the rest of the island | June to August | 0.00985 | 0.0211 | 0.47 | 0.18-0.81 | 2 of 16 |
| The north against the rest of the island | September to November | 0.274 | 0.272 | 1.01 | 0.82-1.21 | 9 of 16 |
| The north against the rest of the island | December to February | 0.221 | 0.269 | 0.82 | 0.65-1.00 | 5 of 16 |
| The north against the rest of the island | March to May | 0.144 | 0.139 | 1.03 | 0.79-1.31 | 7 of 16 |

**The north, FLASHMAP:**

| What | Season | Strokes per km2 a year | Beside it | Times | Range | Years above 1 |
|---|---|---|---|---|---|---|
| The north against the sea around the island | All year | 1.43 | 2.28 | 0.63 | 0.44-0.83 | 0 of 7 |
| The north against the sea around the island | June to August | 0.0829 | 0.0309 | 2.68 | 1.05-8.95 | 6 of 7 |
| The north against the sea around the island | September to November | 0.747 | 1.02 | 0.73 | 0.43-1.16 | 3 of 7 |
| The north against the sea around the island | December to February | 0.347 | 1.01 | 0.34 | 0.29-0.40 | 0 of 7 |
| The north against the sea around the island | March to May | 0.249 | 0.222 | 1.12 | 0.97-1.25 | 5 of 7 |
| The north against the rest of the island | All year | 1.43 | 1.44 | 0.99 | 0.84-1.13 | 2 of 7 |
| The north against the rest of the island | June to August | 0.0829 | 0.129 | 0.64 | 0.42-0.77 | 0 of 7 |
| The north against the rest of the island | September to November | 0.747 | 0.573 | 1.30 | 0.95-1.59 | 6 of 7 |
| The north against the rest of the island | December to February | 0.347 | 0.461 | 0.75 | 0.57-0.93 | 1 of 7 |
| The north against the rest of the island | March to May | 0.249 | 0.278 | 0.89 | 0.73-1.16 | 3 of 7 |

**Reading:**
- **Over the year, lightning prefers the sea.** The island gets 0.57 and 0.63 times the strokes of the sea around it, below 1 in every year in both networks. None of 2,288 and 381 pieces of open sea of the same shape are as low.
- **That is winter.** From December to February the island gets 0.44 and 0.42 times the sea, again with no piece of sea as low. Winter storms live on the warm sea.
- **In summer it may turn round.** From June to August the island gets 1.88 and 3.72 times the sea. In FLASHMAP no piece of sea does as much, but in WGLC 201 of 2,288 do. There are very few summer strokes, so this is a hint.
- **The north is like the rest of the island:** 0.92 and 0.99 times over the year. In winter it gets a little less (0.82 and 0.75). In summer it gets less too (0.47 and 0.64), which fits the higher Troodos mountains lying in the south ([Cyprus's test](../CY/test.md)).

**What could mislead:**
- **Radio waves travel better over water,** so a network can hear sea strokes more easily. That would push the island down all year, and cannot make it rise in summer.
- **Four FLASHMAP cells** make up the whole north.
- **WGLC hears too little in summer** (quality.md), so its summer rows are weak.
- **WGLC does not separate cloud and ground strokes;** FLASHMAP's are ground strokes only.
- **The seasons were chosen before the figures were seen,** but Cyprus's test had already shown that the season matters.

FLASHMAP: CC BY 4.0, https://zenodo.org/records/18925362 . WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 . Borders: Natural Earth, public domain.
