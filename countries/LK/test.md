# Sri Lanka: what does lightning prefer?
The data is a count per day in cells of about 28 km, so it cannot see a mast. It can see things 30 km wide or more. Sri Lanka has only 86 such cells, so the questions are big ones: does the island get more lightning than the sea around it? The coast more or less than the inland? The wet south-west more than the dry north and east, and in which season? Colombo, Kandy and Jaffna are tested too, with 2 cells each.

**Method:** `test.py` reads a much larger box than the map (70 to 92 E, 2 S to 15 N: the sea all round, the south of India and the Maldives). Land is a cell whose centre is inside the project's border of Sri Lanka, India or the Maldives. Sea is a cell whose centre is outside and which no border line passes through, so sea cells are never land. Each set of cells is compared with another in strokes per km²; 1.00 means no different.
- The island: its 86 cells against the sea cells within 100 km.
- The coast: the 31 Sri Lankan cells next to a cell whose centre is off the land, against the 55 further in, and against the sea within 50 km. Only 9 coast cells have all four corners on land.
- Wet and dry: the cells south-west of a straight line from 80.0 E 7.7 N to 81.0 E 5.9 N (17 cells, a rough stand-in for the wet zone) against the other 69, over the year and by season.
- Towns: the cells whose centre is within 25 km of the town centre and on land, or which the Sri Lankan border passes through, against the land cells 50 to 150 km away (India's included). Without the border cells Jaffna has no cell: the border is coarse there.

The range (95 %) comes from resampling the seven years 2,000 times. Every test is run in both networks, on ground strokes 2019-2025.

**FLASHMAP (GLD360), the map's source:**

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the area around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Sri Lanka against sea within 100 km** | 86 | 11.90 | 130 | 3.72 | **3.20** | 2.91-3.53 | 7 of 7 |
| Its coast strip (cells next to sea) against sea within 50 km | 31 | 10.72 | 23 | 4.90 | 2.18 | 2.02-2.40 | 7 of 7 |
| Coast cells (next to sea) against the inland | 31 | 10.72 | 55 | 12.57 | 0.85 | 0.81-0.91 | 1 of 7 |
| Coast cells wholly on land against the inland | 9 | 12.97 | 55 | 12.57 | 1.03 | 0.98-1.08 | 5 of 7 |
| West coast against the inland west of the middle | 14 | 13.99 | 24 | 14.77 | 0.95 | 0.89-1.03 | 1 of 7 |
| East coast against the inland east of the middle | 17 | 8.02 | 31 | 10.86 | 0.74 | 0.71-0.77 | 0 of 7 |
| **Wet south-west against the dry north and east** | 17 | 19.26 | 69 | 10.08 | **1.91** | 1.45-2.48 | 7 of 7 |
| Wet against dry, December to February (north-east monsoon) | 17 | 2.23 | 69 | 0.34 | 6.56 | 5.19-7.78 | 7 of 7 |
| Wet against dry, March and April (first inter-monsoon) | 17 | 9.01 | 69 | 3.76 | 2.40 | 1.68-3.62 | 7 of 7 |
| Wet against dry, May to September (south-west monsoon) | 17 | 3.83 | 69 | 3.59 | 1.07 | 0.64-1.69 | 2 of 7 |
| Wet against dry, October and November (second inter-monsoon) | 17 | 4.19 | 69 | 2.39 | 1.75 | 1.12-2.52 | 5 of 7 |
| Colombo | 2 | 20.64 | 36 | 11.57 | 1.78 | 1.25-2.39 | 6 of 7 |
| Kandy | 2 | 5.48 | 61 | 12.76 | 0.43 | 0.34-0.52 | 0 of 7 |
| Jaffna | 2 | 4.70 | 30 | 9.11 | 0.52 | 0.42-0.64 | 0 of 7 |

**WGLC (WWLLN), the same cells and years:**

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the area around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Sri Lanka against sea within 100 km** | 86 | 1.15 | 130 | 0.76 | **1.50** | 1.37-1.68 | 7 of 7 |
| Its coast strip (cells next to sea) against sea within 50 km | 31 | 1.22 | 23 | 0.97 | 1.26 | 1.15-1.41 | 7 of 7 |
| Coast cells (next to sea) against the inland | 31 | 1.22 | 55 | 1.11 | 1.10 | 1.01-1.20 | 5 of 7 |
| Coast cells wholly on land against the inland | 9 | 1.31 | 55 | 1.11 | 1.18 | 1.05-1.31 | 6 of 7 |
| West coast against the inland west of the middle | 14 | 1.64 | 24 | 1.33 | 1.23 | 1.12-1.35 | 6 of 7 |
| East coast against the inland east of the middle | 17 | 0.87 | 31 | 0.93 | 0.94 | 0.86-1.02 | 2 of 7 |
| **Wet south-west against the dry north and east** | 17 | 2.20 | 69 | 0.89 | **2.47** | 1.88-3.19 | 7 of 7 |
| Wet against dry, December to February (north-east monsoon) | 17 | 0.36 | 69 | 0.08 | 4.39 | 2.79-6.24 | 7 of 7 |
| Wet against dry, March and April (first inter-monsoon) | 17 | 0.83 | 69 | 0.30 | 2.81 | 1.93-4.69 | 7 of 7 |
| Wet against dry, May to September (south-west monsoon) | 17 | 0.44 | 69 | 0.25 | 1.77 | 1.03-2.70 | 6 of 7 |
| Wet against dry, October and November (second inter-monsoon) | 17 | 0.57 | 69 | 0.26 | 2.16 | 1.40-2.88 | 5 of 7 |
| Colombo | 2 | 3.11 | 36 | 1.10 | 2.81 | 1.93-3.77 | 7 of 7 |
| Kandy | 2 | 0.39 | 61 | 1.29 | 0.30 | 0.25-0.36 | 0 of 7 |
| Jaffna | 2 | 0.58 | 30 | 0.80 | 0.72 | 0.57-0.92 | 1 of 7 |

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from what is around it with nothing special there.
- **1,000 made-up Sri Lankas:** the island's 86 cells moved as one block to random places at sea, at least 50 km from any land or small island, against the sea within 100 km of them. The middle one is at 0.94; one in twenty is at 1.09 or more, and the largest is 1.20. None reaches the real island's 3.20. In WGLC the middle is 0.95, the largest 1.21, and none reaches 1.50.
- **1,000 made-up small islands** (the sea within 25 km of a random place at sea, against the sea within 100 km of it, as for Papua New Guinea): the middle is 0.98, one in twenty 1.26 or more, the largest 1.73. None reaches 3.20 or the coast strip's 2.18. In WGLC 3 reach 1.50 and 58 reach the coast strip's 1.26.
- **1,000 random places on Sri Lanka,** with the town test. The island varies a lot: half are between 0.71 and 1.21, one in twenty is at 0.43 or less and one in twenty at 1.91 or more (WGLC: 0.45 and 2.22).

  | Town | Here | Random places as far out | WGLC | Random places as far out |
  |---|---|---|---|---|
  | Colombo | 1.78 | 67 of 1000 at or above | 2.81 | 30 of 1000 at or above |
  | Kandy | 0.43 | 52 of 1000 at or below | 0.30 | 24 of 1000 at or below |
  | Jaffna | 0.52 | 104 of 1000 at or below | 0.72 | 227 of 1000 at or below |

- **1,000 random straight lines through Sri Lanka,** each cutting it into two parts of 14 cells or more; the brighter part against the other. The middle line gives 1.34, one in twenty 1.77 or more, the largest 2.08. 11 of 1,000 reach the wet-zone line's 1.91. In WGLC the middle is 1.48 and 11 of 1,000 reach 2.47.

The random draws were run again in review, because the project's borders gained some small islands on 2026-12-29, which changes which places count as sea; the counts moved by a few in a thousand.

**Reading:**
- **The island gets more ground lightning than the sea around it.** 3.20 times the sea within 100 km here, 1.50 times in WGLC, in every year, and not one of 1,000 made-up Sri Lankas at sea comes near it in either network. The coast strip, too, gets more than the sea next to it (2.18 here, no made-up island that high; 1.26 in WGLC, where 58 in 1,000 do as much). The two networks agree on the direction but not on the size: 3.20 against 1.50.
- **The wet south-west is about twice as bright as the dry north and east,** 1.91 here and 2.47 in WGLC, every year. Only about one random line in a hundred cuts the island so unevenly, in either network. The difference is biggest in the north-east monsoon months (6.56 and 4.39, though those months hold little lightning), strong in March and April (2.40 and 2.81) and in October and November (1.75 and 2.16). In the south-west monsoon, May to September, it shrinks to 1.07 here, with a range from 0.64 to 1.69; WGLC still has 1.77. So the south-west is not brighter because of the south-west monsoon months: most of its lead comes from the months between the monsoons, when most of the year's lightning falls (see `quality.md`).
- **The coast against the inland: the networks disagree, so this shows nothing firm.** Here the coast cells are darker than the inland (0.85), most of all on the east coast (0.74). But coast cells wholly on land are not darker (1.03), and WGLC finds the coast a little brighter (1.10; 1.18 wholly on land; 1.23 on the west coast). Part of the dark coast here is the sea inside coast cells; the rest is a difference between the networks that `quality.md` also finds. Which network is right cannot be told from here.
- **Colombo is brighter than the land around it** (1.78 here, 2.81 in WGLC), but that cannot be put on the city. Colombo sits at the edge of the bright south-west, and 67 random places in 1,000 do as much here (30 in WGLC). So the ratio may say more about the south-west than about the city.
- **Kandy is darker than the land around it** (0.43 here, 0.30 in WGLC), at the edge of what random places do (52 and 24 in 1,000). That cannot be put on the town either: Kandy is in the hills, near the darkest cells of the country (see `quality.md`), which are dark in both networks. The test cannot separate the town from the hills.
- **Jaffna shows nothing:** 0.52 here and 0.72 in WGLC, with one random place in ten (here) or in five (WGLC) as low. Its two cells are mixed land and sea.

**What could mislead:**
- **86 cells.** Every figure rests on few cells: the wet side of the line is 17, a town 2. The wet-zone line is a straight line drawn by hand, not the real edge of the wet zone.
- **This does not show that flat land, the hills or a town is the cause.** The island has hills, and the test cannot separate land from the hills on it, nor a town from the place it stands in.
- **Cells are mixed.** A coast cell whose centre is on land also holds sea. Cells the border passes through are neither land nor sea here.
- **The made-up islands lie at least 50 km from land;** the sea around the real island comes nearer to land, and to India. Sea near land can have more storms than open sea.
- **Seven years,** and two networks that disagree on how strong the land and coast contrasts are. WGLC's share of this grid also drifts upward over the years (`quality.md`).

Town centres: typed in by hand, to a hundredth of a degree. Borders: the project's `data/borders.json` (Natural Earth). WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
