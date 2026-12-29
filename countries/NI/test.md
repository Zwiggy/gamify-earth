# Nicaragua: what does lightning prefer?
The data is a count per day in cells of about 28 km, so it cannot see a mast. It can see things 30 km wide or more. So the test asks three things: do Nicaragua's two big lakes get a different amount of lightning from the land around them, does the land by the Pacific or by the Caribbean get a different amount from the land further in, and do Managua, León and Bluefields?

**Method:** for a lake, take the cells whose centre is on it (Natural Earth's outline) and compare strokes per km² with the land cells within 100 km. For a city, take the land cells whose centre is within 25 km of the city centre and compare with the land cells 50 to 150 km away. For the coasts, take the Nicaraguan land cells whose centre is within 50 km of a Pacific sea cell (14 cells) or a Caribbean sea cell (20 cells), and compare each with the 126 Nicaraguan land cells more than 50 km from any sea. A coast cell can be partly sea, so the coasts are also tested with only the cells whose four corners are inside the border. Land is any cell whose centre is in Nicaragua, Honduras, El Salvador or Costa Rica and not on a lake; sea cells are never land. 1.00 means no different. The range (95 %) comes from resampling the seven years 2,000 times. `test.py` does all of it, on ground strokes 2019-2025, and then the same in WGLC (WWLLN network) as a second opinion.

**The lakes and the map.** The project's border of Nicaragua has no holes, so on the map both lakes are part of the country and their cells are shaded like land. Lake Nicaragua covers 11 of the country's 172 cells. Here the lakes are taken from Natural Earth instead and kept out of the land.

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Lake Nicaragua (Cocibolca) | 11 | 8.17 | 67 | 9.42 | 0.87 | 0.77-0.97 | 2 of 7 |
| Lake Managua (Xolotlán) | 1 | 21.43 | 33 | 17.62 | 1.22 | 1.03-1.36 | 5 of 7 |
| Pacific coast (land within 50 km of the Pacific) | 14 | 27.02 | 126 | 7.50 | 3.60 | 3.21-4.20 | 7 of 7 |
| Caribbean coast (land within 50 km of the Caribbean) | 20 | 7.78 | 126 | 7.50 | 1.04 | 0.89-1.22 | 5 of 7 |
| Pacific coast, cells wholly on land | 5 | 20.57 | 126 | 7.50 | 2.74 | 2.47-3.12 | 7 of 7 |
| Caribbean coast, cells wholly on land | 4 | 7.20 | 126 | 7.50 | 0.96 | 0.86-1.09 | 2 of 7 |
| Pacific coast south of 12.25 N | 7 | 10.83 | 126 | 7.50 | 1.44 | 1.32-1.57 | 7 of 7 |
| Managua | 2 | 13.43 | 45 | 14.71 | 0.91 | 0.77-1.04 | 2 of 7 |
| León | 2 | 38.98 | 41 | 18.07 | 2.16 | 1.90-2.51 | 7 of 7 |
| Bluefields | 2 | 8.12 | 44 | 7.44 | 1.09 | 0.97-1.21 | 5 of 7 |
| All three cities together | 6 | 20.16 | 99 | 12.41 | 1.62 | 1.53-1.74 | 7 of 7 |

**The same in WGLC**, on the same cells and years:

| Place (WGLC) | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Lake Nicaragua (Cocibolca) | 11 | 5.36 | 67 | 4.70 | 1.14 | 1.03-1.26 | 6 of 7 |
| Lake Managua (Xolotlán) | 1 | 12.20 | 33 | 8.55 | 1.43 | 1.16-1.66 | 6 of 7 |
| Pacific coast (land within 50 km of the Pacific) | 14 | 14.40 | 126 | 3.92 | 3.68 | 3.28-4.18 | 7 of 7 |
| Caribbean coast (land within 50 km of the Caribbean) | 20 | 5.63 | 126 | 3.92 | 1.44 | 1.27-1.64 | 7 of 7 |
| Pacific coast, cells wholly on land | 5 | 10.29 | 126 | 3.92 | 2.63 | 2.40-2.85 | 7 of 7 |
| Caribbean coast, cells wholly on land | 4 | 5.05 | 126 | 3.92 | 1.29 | 1.14-1.48 | 7 of 7 |
| Pacific coast south of 12.25 N | 7 | 6.40 | 126 | 3.92 | 1.63 | 1.47-1.79 | 7 of 7 |
| Managua | 2 | 7.06 | 45 | 7.13 | 0.99 | 0.81-1.13 | 3 of 7 |
| León | 2 | 18.83 | 41 | 9.24 | 2.04 | 1.81-2.32 | 7 of 7 |
| Bluefields | 2 | 6.00 | 44 | 4.32 | 1.39 | 1.19-1.60 | 7 of 7 |
| All three cities together | 6 | 10.62 | 99 | 6.54 | 1.62 | 1.52-1.74 | 7 of 7 |

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from the land around it with no lake, coast or city there at all, and in Nicaragua it differs a lot: the Pacific plain north-west of León has 30.51 strokes per km² a year, the northern hills 3.90 (see `quality.md`). So each test was also run on 1,000 random places in Nicaragua (points drawn evenly over the country), in both networks:
- for each lake, a round patch of land as large as the lake (radius 51 km for Lake Nicaragua, 15 km for Lake Managua), against the land within 100 km of it. One in twenty is at 1.71 or more for Lake Nicaragua's size and at 1.34 or more for Lake Managua's (1.65 and 1.42 in WGLC); one in twenty at 0.41 or less and 0.35 or less (0.42 and 0.40 in WGLC).
- for each coast, a round patch of Nicaraguan land as large as the coast strip (radius 58 km for the Pacific, 69 km for the Caribbean), against the inland cells outside the patch. The middle one is at 0.93 to 1.02; one in forty is at 6.2 or more for the Pacific size and 5.2 or more for the Caribbean size (5.6 and 4.6 in WGLC), because patches on the north-west plain are so bright.
- for the cities, the same city test. In FLASHMAP the middle one is at 0.94; one in twenty is at 1.51 or more, one in twenty at 0.32 or less. In WGLC: 0.95, 1.64 and 0.35.

| Place | FLASHMAP | Random places as far from 1, same side | WGLC | Random places as far from 1, same side |
|---|---|---|---|---|
| Lake Nicaragua | 0.87 | 356 of 1000 | 1.14 | 201 of 1000 |
| Lake Managua | 1.22 | 122 of 1000 | 1.43 | 48 of 1000 |
| Pacific coast | 3.60 | 58 of 1000 | 3.68 | 54 of 1000 |
| Caribbean coast | 1.04 | 241 of 1000 | 1.44 | 141 of 1000 |
| Managua | 0.91 | 463 of 1000 | 0.99 | 560 of 1000 |
| León | 2.16 | 35 of 1000 | 2.04 | 32 of 1000 |
| Bluefields | 1.09 | 231 of 1000 | 1.39 | 82 of 1000 |
| All three cities together | 1.62 | 46 of 1000 | 1.62 | 51 of 1000 |

**Reading:**
- **The lakes show nothing that holds.** Lake Nicaragua is at 0.87 in FLASHMAP and 1.14 in WGLC: the two networks do not even agree on the side, and 356 and 201 random patches in 1,000 go as far. Lake Managua is at 1.22 and 1.43, but it is one cell, and 122 random patches in 1,000 go as far in FLASHMAP (48 in WGLC).
- **The Pacific coast is far brighter than the inland, in both networks and every year:** 3.60 times here, 3.68 in WGLC; 2.74 and 2.63 on cells wholly on land. But 58 and 54 random patches of land in 1,000 do as much, because the strip runs along the brightest part of the country, the plain north-west of León. South of 12.25 N, away from that plain, the Pacific coast is still above the inland (1.44 here, 1.63 in WGLC, every year), much less so. So the test shows that the Pacific side is bright, not that the sea makes it so.
- **The Caribbean coast shows nothing in FLASHMAP** (1.04, and 0.96 on cells wholly on land), **but is brighter in WGLC** (1.44 and 1.29, every year). The control does not settle it (241 and 141 of 1,000). WGLC finds more, relative to FLASHMAP, towards the east in general (`quality.md`) and over the lakes here; which network is nearer the truth at the coast cannot be told from here.
- **Managua shows nothing:** 0.91 here and 0.99 in WGLC; about half the random places go as far.
- **León is about twice as bright as the land around it** in both networks (2.16 and 2.04), above 1 in every year, and only 35 and 32 random places in 1,000 go as far. But León sits on the bright north-west plain, between the Pacific and the dark hills, and its "land around" takes in the hills, Lake Managua's shore and the sea's edge. So this does not show that the city does it. The bright area is much wider than the city: the five busiest cells of the country lie north-west of it.
- **Bluefields is at 1.09 here and 1.39 in WGLC,** the same split as the Caribbean coast it sits on. Not shown.
- **"All three cities together, 1.62"** is León's figure carried along; Managua and Bluefields alone do not reach it.
- **Eleven rows were tested.** At the one-in-twenty line, about one could pass by chance.

**What could mislead:**
- **The north-west plain decides much of this.** From the plain to the hills the country goes from 30.51 to 3.90 strokes per km² a year, so any test whose "land around" mixes the two moves a lot without the place itself doing anything. The controls show how much.
- **WGLC finds the lakes and the Caribbean side brighter, relative to the land, than FLASHMAP does.** It is the same thing in each case: more water or more of the east. Which network sees water better cannot be told from here.
- **Lake Managua is one cell;** Lake Nicaragua's cells hold islands and shore, and Natural Earth's outline is coarse.
- **Managua and Bluefields sit on water.** Their cells on the lake or at sea are not counted, so each has only two land cells.
- **The lake controls are round patches of land centred in Nicaragua.** Lake Nicaragua is long, not round, and lies near the Pacific side.
- **2025 is low in FLASHMAP only** (see `quality.md`); if it lowers every place by the same share, the ratios do not change, but that was not checked.
- **Seven years,** and one network for the map.

Lakes: Natural Earth, public domain, https://www.naturalearthdata.com . Borders: the project's `data/borders.json`. City centres: typed in by hand, to a hundredth of a degree. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
