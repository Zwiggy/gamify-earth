# Honduras: what does lightning prefer?
The data is a count per day in cells of about 28 km north-south and 27 km east-west, so it cannot see a mast. It can see things 30 km wide or more. So the test asks: does the Caribbean coast get a different amount of lightning from the land further in? Does the Pacific side, on the Gulf of Fonseca, differ from the land north of it? Do the Bay Islands differ from the sea around them? And the biggest cities, and the place of Lake Yojoa, from the land around them?

**Method:** land is a cell whose centre is in Honduras, Guatemala, El Salvador, Nicaragua, Belize, Mexico or Costa Rica and not on a lake; sea is a cell whose centre is in no country. Sea cells are never land.
- **Caribbean coast:** Honduran land cells within 50 km of a Caribbean sea cell (any sea that is not Pacific), against Honduran land cells more than 50 km from any sea and north of 14 N.
- **Pacific side:** Honduran land cells within 50 km of a Pacific sea cell (sea south of 14.5 N and west of 86 W: the Gulf of Fonseca and the ocean), against Honduran land cells 50 to 150 km from that sea. These are four cells at 13.1 to 13.6 N, 87.4 to 87.6 W, against 38 cells from 13.1 to 14.6 N, mostly north of them.
- A coast cell can be partly sea, so both coasts are tested again with only the cells whose four corners are on land.
- **Bay Islands:** no cell has its centre on Roatán or Guanaja, so the island cells are the four that their border lines pass through (two each). They are compared with the sea cells within 100 km.
- **Cities:** the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away.
- **Lake Yojoa** is not in Natural Earth's lakes, so it cannot be tested as a water. Its place is tested like a city.

1.00 means no different. The range (95 %) comes from resampling the seven years 2,000 times. Everything is run again in the second network, WGLC (WWLLN), on the same cells and years. `test.py` does all of it, on ground strokes 2019-2025.

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the area around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Caribbean coast (Honduran land within 50 km of the Caribbean) | 26 | 7.12 | 109 | 8.03 | 0.89 | 0.83-0.98 | 1 of 7 |
| Caribbean coast, cells wholly on land | 12 | 8.19 | 109 | 8.03 | 1.02 | 0.96-1.08 | 5 of 7 |
| **Pacific side** (Honduran land within 50 km of the Gulf of Fonseca or the ocean) | 4 | 49.66 | 38 | 12.71 | **3.91** | 3.62-4.30 | 7 of 7 |
| **Pacific side, cells wholly on land** | 1 | 43.49 | 38 | 12.71 | **3.42** | 3.03-3.77 | 7 of 7 |
| Bay Islands (Roatán and Guanaja) against sea within 100 km | 4 | 2.96 | 55 | 3.53 | 0.84 | 0.72-0.96 | 2 of 7 |
| Tegucigalpa | 3 | 6.55 | 80 | 16.35 | 0.40 | 0.35-0.45 | 0 of 7 |
| San Pedro Sula | 4 | 12.28 | 55 | 13.18 | 0.93 | 0.76-1.10 | 2 of 7 |
| La Ceiba | 2 | 6.28 | 44 | 6.99 | 0.90 | 0.80-0.98 | 2 of 7 |
| Choluteca | 3 | 51.40 | 62 | 15.77 | 3.26 | 3.00-3.57 | 7 of 7 |
| Comayagua | 2 | 10.98 | 82 | 14.67 | 0.75 | 0.67-0.83 | 0 of 7 |
| The place of Lake Yojoa | 2 | 16.97 | 79 | 13.65 | 1.24 | 1.11-1.40 | 7 of 7 |
| All five cities together | 14 | 18.44 | 154 | 14.35 | 1.29 | 1.22-1.35 | 7 of 7 |

**The same in WGLC:**

| Place (WGLC) | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the area around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Caribbean coast | 26 | 4.10 | 109 | 3.81 | 1.08 | 0.98-1.20 | 3 of 7 |
| Caribbean coast, cells wholly on land | 12 | 3.94 | 109 | 3.81 | 1.03 | 0.96-1.13 | 4 of 7 |
| **Pacific side** | 4 | 25.63 | 38 | 6.17 | **4.15** | 3.89-4.43 | 7 of 7 |
| **Pacific side, cells wholly on land** | 1 | 21.58 | 38 | 6.17 | **3.50** | 3.19-3.81 | 7 of 7 |
| Bay Islands | 4 | 2.28 | 55 | 2.71 | 0.84 | 0.77-0.92 | 0 of 7 |
| Tegucigalpa | 3 | 3.46 | 80 | 8.00 | 0.43 | 0.37-0.49 | 0 of 7 |
| San Pedro Sula | 4 | 6.32 | 55 | 6.87 | 0.92 | 0.74-1.11 | 2 of 7 |
| La Ceiba | 2 | 3.06 | 44 | 3.25 | 0.94 | 0.86-1.03 | 2 of 7 |
| Choluteca | 3 | 24.44 | 62 | 7.91 | 3.09 | 2.90-3.30 | 7 of 7 |
| Comayagua | 2 | 5.07 | 82 | 7.18 | 0.71 | 0.62-0.78 | 0 of 7 |
| The place of Lake Yojoa | 2 | 8.49 | 79 | 6.64 | 1.28 | 1.15-1.44 | 7 of 7 |
| All five cities together | 14 | 8.97 | 154 | 7.26 | 1.24 | 1.17-1.30 | 7 of 7 |

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from what is around it with nothing special there.
- **1,000 random places in Honduras** (points drawn evenly over the mainland, as Honduras has only 150 cells), with the city test. Lightning changes fast from place to place here: half of them come out between 0.64 and 1.12, one in twenty at 0.35 or less, one in twenty at 1.66 or more (WGLC: 0.64 to 1.12, 0.42 and 1.54).
- **1,000 made-up Bay Islands:** the outlines of Roatán and Guanaja moved together to random places at sea at least 50 km from land, with the island test. The middle one is at 0.93; one in twenty is at 0.70 or less, one in twenty at 1.18 or more (WGLC: 0.92, 0.71 and 1.18).

| Place | Here | Random places as far from 1, same side | WGLC | The same in WGLC |
|---|---|---|---|---|
| Caribbean coast | 0.89 | 526 of 1000 | 1.08 | 283 of 1000 |
| Caribbean coast, cells wholly on land | 1.02 | 331 of 1000 | 1.03 | 317 of 1000 |
| **Pacific side** | 3.91 | **1 of 1000** | 4.15 | **0 of 1000** |
| **Pacific side, cells wholly on land** | 3.42 | **6 of 1000** | 3.50 | **5 of 1000** |
| Bay Islands (made-up islands) | 0.84 | 240 of 1000 | 0.84 | 242 of 1000 |
| Tegucigalpa | 0.40 | 67 of 1000 | 0.43 | 60 of 1000 |
| San Pedro Sula | 0.93 | 565 of 1000 | 0.92 | 594 of 1000 |
| La Ceiba | 0.90 | 538 of 1000 | 0.94 | 611 of 1000 |
| Choluteca | 3.26 | 11 of 1000 | 3.09 | 10 of 1000 |
| Comayagua | 0.75 | 397 of 1000 | 0.71 | 359 of 1000 |
| The place of Lake Yojoa | 1.24 | 189 of 1000 | 1.28 | 154 of 1000 |
| All five cities together | 1.29 | 171 of 1000 | 1.24 | 167 of 1000 |

**Reading:**
- **The Pacific side gets about four times the ground lightning of the land north of it,** in every year and in both networks (3.91 here, 4.15 in WGLC). One random place in 1,000 does as much (none in WGLC). Keeping only the one cell wholly on land it is still 3.42 (3.50 in WGLC), and only 6 random places in 1,000 (5 in WGLC) do as much. Four of the five busiest cells of the whole country are its four cells (see `quality.md`).
- **The Caribbean coast shows nothing.** The networks do not even agree on the side: 0.89 here, 1.08 in WGLC. With only cells wholly on land both are at 1.02 to 1.03, and a third of the random places are as far from 1. The control is for places 50 km wide, not for a strip along the whole coast, but the two networks and the "wholly on land" rows all say the same: no clear difference.
- **The Bay Islands show nothing.** They are at 0.84 against the sea around them in both networks, but one made-up island in four is as low. Their four cells are mostly sea.
- **Choluteca (3.26) is high, but that is the Pacific side, not the city.** It lies in the bright south, and its land around reaches north into darker land.
- **Tegucigalpa (0.40) is darker than the land around it in every year and in both networks,** but one random place in 15 is as dark. Not shown. Tegucigalpa lies in the darker centre, and its land 50 to 150 km away takes in part of the bright south, so a low figure is what its place alone would give.
- **San Pedro Sula, La Ceiba and Comayagua show nothing,** and nor do the five cities together (1.29, driven by Choluteca), nor the place of Lake Yojoa (1.24; 189 random places in 1,000 do as much).

**What could mislead:**
- **This does not show that the sea or the Gulf of Fonseca is the cause of the bright Pacific side.** It is four cells, and the test cannot separate the gulf from the lowland around it, the hills behind it or the weather that comes from the Pacific. It shows only that both networks find it, every year.
- **Cells are mixed.** A coast cell whose centre is on land also holds sea, and the island cells are mostly sea. This makes land and sea look more alike.
- **The made-up islands lie at least 50 km from land;** the sea around the real Bay Islands comes nearer to the mainland, and sea near land can have more storms than open sea.
- **Two to four cells per city,** and a city centre can sit near a cell's edge. The cells also hold countryside.
- **The source drifts over the years against WGLC** (see `quality.md`). Each test is a ratio inside the same years, and WGLC gives the same readings, so the drift does not change them much.
- **Seven years.**

Lakes: Natural Earth, public domain, https://www.naturalearthdata.com . City centres and the centre of Lake Yojoa: typed in by hand, to a hundredth of a degree. Borders: the project's `data/borders.json` (Natural Earth). WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
