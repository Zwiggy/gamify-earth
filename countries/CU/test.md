# Cuba: what does lightning prefer?
The data is a count per day in cells of about 28 km north-south and 26 km east-west, so it cannot see a mast. It can see things 30 km wide or more. Cuba is long and narrow, 152 such cells, and much of it is coast, so the questions are: does the island get more lightning than the sea around it? The north coast more or less than the south coast? The coast more or less than the inland spine? Isla de la Juventud more than its sea? Havana, Santiago de Cuba, Camaguey and Holguin are tested too, with 1 to 3 cells each.

**Method:** `test.py` reads a much larger box than the map (98 to 60 W, 9 to 31 N: the Gulf of Mexico, the Caribbean, the Bahamas and the coasts around them). Land is a cell whose centre is inside the project's border of any country in that box. Sea is a cell whose centre is outside every border and which no border line passes through, so sea cells are never land. Islands too small for the project's borders count as sea. Each set of cells is compared with another in strokes per km²; 1.00 means no different. All splits were chosen before the results were seen.
- The island: Cuba's 152 cells against the 319 sea cells within 100 km, over the year and by season (May to October, November to April).
- The coast: the 92 Cuban cells next to a cell whose centre is off the land, against the 60 further in (the inland spine), and against the 68 sea cells within 50 km. Only 31 coast cells have all four corners on land.
- North and south: in each column of cells, the side of the middle latitude of the main island's cells in that column. This middle line is worked out by the script, not drawn by hand, but it is a simple split. North coast (40 cells) against south coast (44), each against the sea within 50 km on its own side (29 and 34), and the whole island north of the line (66) against south of it (62).
- Isla de la Juventud: its 3 cells with their centre inside and the 6 its border line passes through (so 9, mixed with sea), against the 50 sea cells within 100 km.
- Cities: the cells whose centre is within 25 km of the city centre and on land, or which the Cuban border passes through, against the land cells 50 to 150 km away. Havana is 1 cell (22 around), Santiago de Cuba 3 (33), Camaguey 2 (35), Holguin 2 (37).

The range (95 %) comes from resampling the seven years 2,000 times. Every test is run in both networks, on ground strokes 2019-2025.

**FLASHMAP (GLD360), the map's source:**

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the area around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Cuba against sea within 100 km** | 152 | 23.52 | 319 | 7.46 | **3.15** | 2.93-3.43 | 7 of 7 |
| Its coast strip (cells next to sea) against sea within 50 km | 92 | 21.97 | 68 | 8.90 | 2.47 | 2.33-2.63 | 7 of 7 |
| Coast cells (next to sea) against the inland spine | 92 | 21.97 | 60 | 25.90 | 0.85 | 0.82-0.88 | 0 of 7 |
| Coast cells wholly on land against the inland spine | 31 | 28.61 | 60 | 25.90 | 1.10 | 1.07-1.14 | 7 of 7 |
| North coast against south coast | 40 | 20.83 | 44 | 23.60 | 0.88 | 0.84-0.93 | 0 of 7 |
| North coast against the sea within 50 km north of the island | 40 | 20.83 | 29 | 7.35 | 2.84 | 2.61-3.08 | 7 of 7 |
| South coast against the sea within 50 km south of the island | 44 | 23.60 | 34 | 10.38 | 2.27 | 2.09-2.48 | 7 of 7 |
| Sea within 50 km north against sea within 50 km south | 29 | 7.35 | 34 | 10.38 | 0.71 | 0.64-0.76 | 0 of 7 |
| Island north of the middle line against south of it | 66 | 21.54 | 62 | 24.73 | 0.87 | 0.84-0.91 | 0 of 7 |
| **Isla de la Juventud against sea within 100 km** | 9 | 19.82 | 50 | 9.72 | **2.04** | 1.80-2.26 | 7 of 7 |
| Cuba against sea within 100 km, May to October (wet season) | 152 | 22.67 | 319 | 6.92 | 3.28 | 3.05-3.58 | 7 of 7 |
| Coast against the inland spine, May to October | 92 | 21.14 | 60 | 25.01 | 0.85 | 0.82-0.87 | 0 of 7 |
| Cuba against sea within 100 km, November to April (dry season) | 152 | 0.86 | 319 | 0.55 | 1.57 | 1.18-2.01 | 6 of 7 |
| Coast against the inland spine, November to April | 92 | 0.83 | 60 | 0.89 | 0.94 | 0.75-1.38 | 2 of 7 |
| Havana | 1 | 22.56 | 22 | 23.07 | 0.98 | 0.88-1.07 | 4 of 7 |
| Santiago de Cuba | 3 | 22.31 | 33 | 36.89 | 0.60 | 0.57-0.64 | 0 of 7 |
| Camaguey | 2 | 13.71 | 35 | 20.34 | 0.67 | 0.51-0.83 | 0 of 7 |
| Holguin | 2 | 44.87 | 37 | 34.98 | 1.28 | 1.16-1.39 | 6 of 7 |

**WGLC (WWLLN), the same cells and years:**

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the area around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Cuba against sea within 100 km** | 152 | 8.90 | 319 | 4.20 | **2.12** | 2.04-2.23 | 7 of 7 |
| Its coast strip (cells next to sea) against sea within 50 km | 92 | 8.54 | 68 | 4.73 | 1.81 | 1.75-1.87 | 7 of 7 |
| Coast cells (next to sea) against the inland spine | 92 | 8.54 | 60 | 9.46 | 0.90 | 0.87-0.93 | 0 of 7 |
| Coast cells wholly on land against the inland spine | 31 | 9.39 | 60 | 9.46 | 0.99 | 0.96-1.03 | 3 of 7 |
| North coast against south coast | 40 | 9.18 | 44 | 8.18 | 1.12 | 1.05-1.20 | 6 of 7 |
| North coast against the sea within 50 km north of the island | 40 | 9.18 | 29 | 4.72 | 1.94 | 1.83-2.06 | 7 of 7 |
| South coast against the sea within 50 km south of the island | 44 | 8.18 | 34 | 4.93 | 1.66 | 1.57-1.74 | 7 of 7 |
| Sea within 50 km north against sea within 50 km south | 29 | 4.72 | 34 | 4.93 | 0.96 | 0.89-1.03 | 3 of 7 |
| Island north of the middle line against south of it | 66 | 9.22 | 62 | 8.55 | 1.08 | 1.02-1.13 | 6 of 7 |
| **Isla de la Juventud against sea within 100 km** | 9 | 7.04 | 50 | 4.14 | **1.70** | 1.54-1.87 | 7 of 7 |
| Cuba against sea within 100 km, May to October (wet season) | 152 | 7.98 | 319 | 3.55 | 2.25 | 2.15-2.37 | 7 of 7 |
| Coast against the inland spine, May to October | 92 | 7.61 | 60 | 8.54 | 0.89 | 0.86-0.92 | 0 of 7 |
| Cuba against sea within 100 km, November to April (dry season) | 152 | 0.92 | 319 | 0.65 | 1.42 | 1.20-1.63 | 6 of 7 |
| Coast against the inland spine, November to April | 92 | 0.93 | 60 | 0.92 | 1.01 | 0.83-1.32 | 2 of 7 |
| Havana | 1 | 11.79 | 22 | 11.19 | 1.05 | 0.96-1.15 | 4 of 7 |
| Santiago de Cuba | 3 | 6.08 | 33 | 8.52 | 0.71 | 0.62-0.80 | 0 of 7 |
| Camaguey | 2 | 10.91 | 35 | 7.76 | 1.41 | 1.32-1.48 | 7 of 7 |
| Holguin | 2 | 9.57 | 37 | 8.75 | 1.09 | 0.98-1.21 | 5 of 7 |

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from what is around it with nothing special there.
- **1,000 made-up Cubas:** the island's 152 cells moved as one block to random places at sea, at least 50 km from any land or small island, against the sea within 100 km of them (5,805 places tried; 698 of the 1,000 lie in the Gulf of Mexico, the rest in the Caribbean). The middle one is at 0.91; one in twenty is at 1.06 or more, and the largest is 1.24. None reaches the real island's 3.15. In WGLC the middle is 0.92, the largest 1.16, and none reaches 2.12.
- **1,000 made-up small islands** (the sea within 25 km of a random place at sea, against the sea within 100 km of it, as for Papua New Guinea): the middle is 0.97, one in twenty 1.26 or more, the largest 2.05. None reaches Cuba's 3.15 or the coast strip's 2.47, and one reaches Isla de la Juventud's 2.04. In WGLC the largest is 1.76: none reaches 2.12 or 1.81, and one reaches 1.70.
- **1,000 random places on Cuba,** with the city test. The island varies a lot: half are between 0.68 and 1.16, one in twenty is at 0.34 or less and one in twenty at 1.64 or more (WGLC: half between 0.80 and 1.12; 0.58 and 1.40).

  | City | Here | Random places as far out | WGLC | Random places as far out |
  |---|---|---|---|---|
  | Havana | 0.98 | 587 of 1000 at or below | 1.05 | 367 of 1000 at or above |
  | Santiago de Cuba | 0.60 | 183 of 1000 at or below | 0.71 | 136 of 1000 at or below |
  | Camaguey | 0.67 | 238 of 1000 at or below | 1.41 | 49 of 1000 at or above |
  | Holguin | 1.28 | 195 of 1000 at or above | 1.09 | 313 of 1000 at or above |

- **1,000 random straight lines through Cuba,** each cutting the main island into two parts of 30 cells or more; the brighter part against the other. The middle line gives 1.38, one in twenty 1.96 or more. 730 of 1,000 are at least as uneven as the north-south split (1.15, the inverse of 0.87). In WGLC the middle is 1.14 and 939 of 1,000 reach the split's 1.08.

The random draws were run again in review, because the project's borders gained some small islands on 2026-12-29, which changes which places count as sea; the counts moved by a few in a thousand.

**Reading:**
- **The island gets more ground lightning than the sea around it.** 3.15 times the sea within 100 km here, 2.12 times in WGLC, in every year, and not one of 1,000 made-up Cubas at sea comes near it in either network. The contrast is there in both seasons, strongest in the wet season (3.28 and 2.25), weaker in the dry season (1.57 and 1.42). The coast strip, too, gets more than the sea next to it (2.47 here, 1.81 in WGLC, no made-up island that high in either). The two networks agree on the direction but not on the size.
- **Isla de la Juventud, too, gets more than its sea:** 2.04 here and 1.70 in WGLC, every year, and only one made-up small island in 1,000 does as much in either network. It rests on 9 cells, 6 of them mixed with sea, so the true contrast may be larger. Its sea includes the shallow Gulf of Batabano between it and the main island.
- **The coast against the inland spine shows nothing beyond the sea inside coast cells.** Coast cells are darker than the inland (0.85 here, 0.90 in WGLC), but coast cells wholly on land are not (1.10 here, 0.99 in WGLC). So the darker coast is the sea that coast cells also hold. The same holds in the wet season; in the dry season both networks show nothing (0.94 and 1.01, wide ranges).
- **North against south: the networks disagree, and the split is ordinary.** Here the north coast is darker than the south coast (0.88) and the north half darker than the south half (0.87); in WGLC it is the other way round (1.12 and 1.08). Most random lines cut Cuba at least as unevenly, in both networks (730 and 939 of 1,000). So this shows nothing firm about the north and south of the island. The sea near the coasts differs the same way: here the sea within 50 km to the north has 0.71 times the sea to the south, in WGLC 0.96. That fits the finding in `quality.md` that WGLC's share of this grid is higher north of Cuba than south of it.
- **The cities show nothing that can be put on them.** Havana is 0.98 here and 1.05 in WGLC, with more than a third of random places further out. Holguin (1.28 and 1.09) and Santiago de Cuba (0.60 and 0.71) are inside what one random place in three to seven does. Santiago's 3 cells hold sea, and the land 50 to 150 km around it takes in part of the bright row at 20.4 N (`quality.md`). Camaguey is darker here (0.67) and brighter in WGLC (1.41, 49 random places in 1,000 as high): the networks disagree, which fits their disagreement over the centre and the east in `quality.md`.

**What could mislead:**
- **152 cells, and coarse.** A city is 1 to 3 cells; Isla de la Juventud 9; a coast cell whose centre is on land also holds sea, and cells a border passes through are neither land nor sea. The north-south line is a simple rule, not a real boundary.
- **This does not show that the land, the hills or a city is the cause.** The island has hills (the Sierra Maestra, the Escambray, the Sierra de los Organos); the test cannot separate flat land from hills, nor a city from the place it stands in.
- **The made-up islands lie at least 50 km from land,** most in the Gulf of Mexico; the sea around the real island comes nearer to land and is in places shallow (the banks to the north and the Gulf of Batabano). Sea near land can have more storms than open sea.
- **Two networks that disagree on where Cuba is brightest** (`quality.md`): their ratio changes by more than two across the country and the sea around it. The island-against-sea result holds in both; the finer contrasts inside Cuba do not.

City centres: typed in by hand, to a hundredth of a degree. Borders: the project's `data/borders.json` (Natural Earth). WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
