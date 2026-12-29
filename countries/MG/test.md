# Madagascar: what does lightning prefer?
The data is a count per day in cells of about 28 km, so it cannot see a mast. It can see things 30 km wide or more. So the test asks two things: do Madagascar's big cities get a different amount of lightning from the land around them, and does the coast of the island get a different amount from the land further in?

**Method:** for a city, take the cells whose centre is within 25 km of the city centre and compare strokes per km² with the land cells 50 to 150 km away. For the coast, take the land cells whose centre is within 50 km of a sea cell and compare them with the land cells further in. East and west are split at the middle of the land in each row of cells, and each coast is compared with the inland on its own side. A coast cell can be partly sea, so the coasts are also tested with only the cells whose four corners are on land. 1.00 means no different. Sea cells are never used. The range (95 %) comes from resampling the seven years 2,000 times. `test.py` does all of it, on ground strokes 2019-2025.

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Antananarivo | 2 | 6.11 | 89 | 9.92 | 0.62 | 0.52-0.73 | 0 of 7 |
| Toamasina | 1 | 2.77 | 42 | 5.10 | 0.54 | 0.47-0.61 | 0 of 7 |
| Antsirabe | 2 | 6.98 | 90 | 11.49 | 0.61 | 0.53-0.68 | 0 of 7 |
| Fianarantsoa | 3 | 6.80 | 81 | 7.45 | 0.91 | 0.78-1.02 | 3 of 7 |
| Mahajanga | 0 | - | - | - | - | - | - |
| Toliara | 1 | 2.01 | 49 | 5.88 | 0.34 | 0.25-0.46 | 0 of 7 |
| Antsiranana | 2 | 1.74 | 16 | 6.91 | 0.25 | 0.21-0.30 | 0 of 7 |
| All seven cities together | 11 | 4.96 | 336 | 8.61 | 0.58 | 0.52-0.62 | 0 of 7 |
| Lac Alaotra | 0 | - | - | - | - | - | - |
| **East coast** (land within 50 km of the sea) | 80 | 2.85 | 340 | 7.23 | **0.39** | 0.34-0.44 | 0 of 7 |
| **West coast** (land within 50 km of the sea) | 91 | 7.52 | 302 | 12.40 | **0.61** | 0.56-0.67 | 0 of 7 |
| Whole coast (land within 50 km of the sea) | 171 | 5.34 | 642 | 9.66 | 0.55 | 0.52-0.59 | 0 of 7 |
| East coast, cells wholly on land | 31 | 3.57 | 340 | 7.23 | 0.49 | 0.42-0.56 | 0 of 7 |
| West coast, cells wholly on land | 55 | 8.76 | 302 | 12.40 | 0.71 | 0.64-0.78 | 0 of 7 |

**Two rows are empty.** Mahajanga's centre is on the shore, and no land cell has its centre within 25 km of it. Lac Alaotra is in the lakes file, but it is narrower than a cell and no cell has its centre on it. Neither could be tested. There is no other big water in the lakes file for Madagascar.

**The control, and it decides the reading for the cities.** The ranges above only cover the difference between years. A place can differ from the land around it with no city there at all. So the city test was run on 1,000 random places inside Madagascar. Half of them come out between 0.72 and 1.18; one in twenty is at 1.59 or more, one in twenty at 0.37 or less. That spread is wide: lightning changes fast from place to place on this island.

| City | Times the land around | Random places as low or lower |
|---|---|---|
| Antananarivo | 0.62 | 168 of 1000 |
| Toamasina | 0.54 | 114 of 1000 |
| Antsirabe | 0.61 | 163 of 1000 |
| Fianarantsoa | 0.91 | 441 of 1000 |
| Toliara | 0.34 | 40 of 1000 |
| Antsiranana | 0.25 | 17 of 1000 |
| All seven together | 0.58 | 134 of 1000 |

**The second network, for the coasts.** The control above is for places 50 km wide, not for a strip round the whole island. For the coasts the better check is whether WGLC (WWLLN network), on the same cells and years, finds the same thing. It does, less strongly:

| Place (WGLC) | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| East coast (land within 50 km of the sea) | 80 | 0.27 | 340 | 0.50 | 0.53 | 0.45-0.59 | 0 of 7 |
| West coast (land within 50 km of the sea) | 91 | 0.61 | 302 | 0.84 | 0.73 | 0.67-0.80 | 0 of 7 |
| Whole coast (land within 50 km of the sea) | 171 | 0.45 | 642 | 0.66 | 0.68 | 0.64-0.74 | 0 of 7 |
| East coast, cells wholly on land | 31 | 0.30 | 340 | 0.50 | 0.60 | 0.50-0.67 | 0 of 7 |
| West coast, cells wholly on land | 55 | 0.67 | 302 | 0.84 | 0.80 | 0.71-0.88 | 0 of 7 |

**Could the coast strip be moved inland?** No: tried in review (`tools/moved.py`), and the island is too narrow; the strip fits nowhere. Single cells can be compared. Of the 218 cells more than 150 km from the sea, 17 here and 78 in WGLC have as little lightning as the coast has on average. So the coast is dark beside the land behind it, but it is not the only dark land on the island.

**Reading:**
- **The coast gets less ground lightning than the land further in, most of all on the east coast.** The east coast strip has 0.39 times the strokes of the inland on its side, in every one of the seven years. Keeping only cells wholly on land it is still 0.49. WGLC finds the same, at 0.53 and 0.60. The west coast is lower too, but less: 0.61 here, 0.71 on cells wholly on land, 0.73 and 0.80 in WGLC.
- **The cities show nothing of their own.** No city has more lightning than the land around it. Antananarivo, Antsirabe and Toamasina are at about 0.6, but one random place in six to nine is as low; Fianarantsoa is close to 1.
- **Toliara (0.34) and Antsiranana (0.25) are low, but that is the coast, not the city.** Both sit on the shore and are compared with land inland; Antsiranana, at the northern tip, has only 16 land cells around it. Few random places are as low (40 and 17 in 1,000), but the coast rows show that the shore as a whole is low.
- **"All seven together, 0.58" should not be read as a city effect:** three of the six that could be tested are on the shore, and the three inland ones are not above 1 either.

**What could mislead:**
- **This does not show why the coast is darker.** The test cannot say whether it is the sea breeze, the land's height or something else. It shows only that both networks find it.
- **The two networks do not agree on how strong it is.** FLASHMAP finds a sharper contrast than WGLC. Which one is nearer the truth cannot be told from here.
- **Coast cells still hold some sea,** even "wholly on land" cells sit beside it, and the split into east and west at the middle of each row puts the north tip and the south coast partly on each side.
- **Two or three cells per city.** A city centre can sit near a cell's edge, and the cells also hold countryside.
- **Seven years,** and one network for the map.

Lakes: Natural Earth, public domain, https://www.naturalearthdata.com . City centres: typed in by hand, to a hundredth of a degree. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
