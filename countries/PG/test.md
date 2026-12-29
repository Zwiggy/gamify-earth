# Papua New Guinea: what does lightning prefer?
The data is a count per day in cells of about 28 km, so it cannot see a mast. It can see things 30 km wide or more. The biggest towns are small, so the main question is: does land get more lightning than the sea around it? Port Moresby and Lae are tested too, for completeness.

**Method:** land is a cell whose centre is inside the project's border of Papua New Guinea, Indonesia, Australia or the Solomon Islands; every other cell in the box is sea. For a piece of land, take its land cells and compare strokes per km² with the sea cells within 100 km of it. "New Guinea mainland" is both halves of the island, as far west as the box goes (140.5 E). For a town, take the cells whose centre is within 25 km of the town centre and compare with the land cells 50 to 150 km away. 1.00 means no different. The range (95 %) comes from resampling the seven years 2,000 times. `test.py` does all of it, on ground strokes 2019-2025.

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the area around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **New Guinea mainland against sea within 100 km** | 573 | 8.18 | 374 | 4.06 | **2.01** | 1.83-2.29 | 7 of 7 |
| Its coast strip (land within 50 km of sea) against sea within 50 km | 140 | 5.93 | 145 | 4.73 | 1.25 | 1.08-1.44 | 6 of 7 |
| **New Britain** against sea within 100 km | 46 | 6.98 | 160 | 4.22 | **1.65** | 1.49-1.83 | 7 of 7 |
| **New Ireland** against sea within 100 km | 9 | 1.09 | 103 | 1.87 | **0.58** | 0.51-0.67 | 0 of 7 |
| **Bougainville** against sea within 100 km | 10 | 11.96 | 69 | 4.78 | **2.50** | 2.33-2.66 | 7 of 7 |
| Manus against sea within 100 km | 3 | 1.97 | 48 | 1.29 | 1.53 | 1.25-1.81 | 6 of 7 |
| Small islands together (13 with a cell centre on them) against sea within 100 km | 16 | 2.44 | 390 | 2.48 | 0.98 | 0.90-1.07 | 3 of 7 |
| Port Moresby | 2 | 9.04 | 40 | 8.01 | 1.13 | 1.00-1.24 | 5 of 7 |
| Lae | 3 | 3.92 | 48 | 4.65 | 0.84 | 0.69-1.02 | 2 of 7 |

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from what is around it with nothing special there.
- **1,000 made-up islands:** random places at sea, at least 50 km from land. The sea cells within 25 km of the place are compared with the sea cells within 100 km of them, as for the islands. The middle one is at 0.93; one in twenty is at 0.70 or less, one in twenty at 1.24 or more. 49 of 1,000 reach 1.25, 6 reach 1.53, 1 reaches 1.65 and 2.01, none 2.50. 8 of 1,000 are at 0.58 or less.
- **1,000 random places on Papua New Guinea's part of the mainland,** with the town test. The land varies a lot: one in twenty is at 0.32 or less, one in twenty at 2.15 or more. 289 of 1,000 reach Port Moresby's 1.13; 453 are at Lae's 0.84 or less.

**The islands in the second network.** Added in review (`tools/moved.py`). Each island's own shape was moved, four ways up, to open sea at least 50 km from land, and compared with the sea within 100 km of it, in both networks. The sea here is any cell outside every border, so Bougainville comes out a little higher than above. Moved places overlap, so they are not that many separate trials.

| Place | Network | Times the land around | Places tried | Middle | 95 % between | Lowest and highest | As far from 1, same side |
|---|---|---|---|---|---|---|---|
| New Britain (46 cells) | FLASHMAP | 1.654 | 932 | 0.87 | 0.68-1.13 | 0.603-1.28 | 0 |
| New Britain (46 cells) | WGLC | 1.890 | 932 | 0.88 | 0.66-1.11 | 0.543-1.26 | 0 |
| New Ireland (9 cells) | FLASHMAP | 0.583 | 1461 | 0.90 | 0.67-1.22 | 0.563-1.44 | 2 |
| New Ireland (9 cells) | WGLC | 0.657 | 1461 | 0.90 | 0.65-1.20 | 0.521-1.43 | 42 |
| Bougainville (10 cells) | FLASHMAP | 2.626 | 2262 | 0.91 | 0.68-1.25 | 0.496-1.63 | 0 |
| Bougainville (10 cells) | WGLC | 2.901 | 2262 | 0.91 | 0.66-1.24 | 0.470-1.65 | 0 |
| Manus (3 cells) | FLASHMAP | 1.533 | 774 | 0.94 | 0.67-1.37 | 0.516-1.79 | 4 |
| Manus (3 cells) | WGLC | 1.678 | 774 | 0.94 | 0.62-1.39 | 0.466-1.92 | 3 |

New Britain and Bougainville beat every moved copy in both networks, and Manus nearly every one. New Ireland is low in both, but less rare in WGLC: 42 of 1,461 copies are as low there, 2 here.

**Reading:**
- **Land gets more ground lightning than the sea around it.** The mainland has twice the strokes of the sea within 100 km, Bougainville two and a half times, New Britain 1.65 times, every year. At most 1 made-up island in 1,000 does as much. This fits the satellite finding that lightning falls mainly over land, on average ten times as much as over the oceans (Christian and others, "Global frequency and distribution of lightning as observed from space by the Optical Transient Detector", read from its abstract at https://ntrs.nasa.gov/citations/20020051098). The difference is much smaller here because the sea compared is within 100 km of land, not open ocean.
- **Manus (1.53) stands out too, less firmly:** 6 made-up islands in 1,000 do as much, and Manus has only 3 cells.
- **The coast strip (1.25) is at the edge:** about one made-up island in twenty does as much. Close to the shore land and sea are not very different in this grid. Not shown.
- **New Ireland goes the other way:** 0.58, below its sea in every year, and only 8 made-up islands in 1,000 are as low. WGLC also finds New Ireland dark (see `quality.md`), so it is not one network's hole. Why it is dark cannot be told from here.
- **The small islands show nothing** (0.98). Most of each of their cells is sea.
- **Port Moresby and Lae show nothing.** Both are well inside what random places on the mainland do.

**What could mislead:**
- **This does not show that flat land is the cause.** Bougainville, New Britain and the mainland are mountainous; the test cannot separate land from the mountains on it.
- **Cells are mixed.** A coast cell whose centre is on land also holds sea, and the other way round. This makes land and sea look more alike, most of all for thin and small islands.
- **The made-up islands lie at least 50 km from land;** the sea around the real islands comes nearer to land. Sea near land can have more storms than open sea.
- **Two or three cells per town,** and the town centre can sit near a cell's edge.
- **Seven years.** The mainland, the coast strip and the towns were tested in one network only; the islands in both.

City centres: typed in by hand, to a hundredth of a degree. Borders: the project's `data/borders.json` (Natural Earth).
