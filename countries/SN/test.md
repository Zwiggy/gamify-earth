# Senegal: what does lightning prefer?
The data is a count per day in cells of about 28 km (27.8 km north-south, 26.6 to 27.2 km east-west in Senegal), so it cannot see a mast. It can see things 30 km wide or more. So the test asks four things: does ground lightning follow the step from the dry north to the wet south, and is that step with latitude and not just somewhere in the country? Is the Atlantic coast different from the land inland and from the sea just offshore? Is the Casamance, south of The Gambia, different from the rest of Senegal? And do Dakar and Touba, the two biggest cities, get a different amount of lightning from the land around them?

**Method:** `test.py` does all of it, on ground strokes 2019-2025, and then the same on WGLC (WWLLN network), a second network. All splits were chosen before the test was run, but after the map had been drawn and looked at; the map shows a brighter strip on the coast around the Saloum delta and the Petite Côte (about 14 N), which falls in the second coast band below. One split was added after the run and is labelled **follow-up**.
- North to south: strokes per km² in bands of one degree of latitude, Senegalese cells only, and the change per degree from a straight line fitted to the logarithm of the density. Then a control: at 1,000 random places in Senegal, a circle of 25 km against the same circle moved 100 km north, south, east and west.
- The coast, in bands of latitude: 12.25-13.75 N (the Casamance coast), 13.75-14.75 N (the Saloum delta, the Petite Côte and Dakar), 14.75-16.25 N (the Grande Côte up to Saint-Louis), and as a whole (12.25-16.25 N). "Coastal" cells are Senegalese cells whose centre is at most 30 km from the centre of a sea cell; "inland" cells are Senegalese cells 60 to 160 km from the sea; "offshore" cells are sea cells at most 30 km from a Senegalese cell. A sea cell is one whose centre is inside no country. Two comparisons: coastal against inland, and offshore against coastal. **Control, made-up coasts:** the same sets of cells moved east by every whole number of cells that puts all of them on land (and up or down by at most two cells), so that each made-up coast is a line drawn on land at about the same latitude, in Senegal or its neighbours. That gives 121 to 166 made-up coasts per comparison, not 1,000: the land east of the coast at the same latitude has room for only so many.
- **The Casamance, outlined by two straight lines drawn by hand:** Senegalese cells south of 13.1 N and west of 13.8 W, where The Gambia ends (18 cells, 13,564 km²). Against (a) the Senegalese cells at the same latitudes further east (16 cells, towards Kédougou) and (b) Senegal north of The Gambia (the 177 Senegalese cells north of 13.8 N). Control: the same pairs moved east as the made-up coasts are (67 and 76 positions).
- Dakar and Touba: the land cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away. Controls: the same at 1,000 random places in Senegal and at 1,000 within half a degree of the city's latitude; for Dakar also at 1,000 on the coast.

**The Gambia** is a separate country in the project's borders and is not part of Senegal's map. In the tests its cells count as land (around a place, or for a made-up coast) but never as Senegalese cells. Land around may be in any neighbouring country but is never sea. 1.00 means no different. The range (95 %) comes from resampling the seven years 2,000 times; it only covers the difference between years. Natural Earth's lakes (1:10 million) hold no lake in Senegal, so no lake is tested.

## North to south

| Band | Cells | Strokes per km² a year | Lowest and highest year | Strokes per cell a year (middle cell) | WGLC per km² a year | WGLC strokes per cell a year (middle cell) | WGLC share |
|---|---|---|---|---|---|---|---|
| 12-13 N | 34 | 7.046 | 5.08-8.93 | 5454 | 1.0083 | 778.7 | 0.143 |
| 13-14 N | 64 | 4.638 | 2.93-6.20 | 3131 | 0.6600 | 480.6 | 0.142 |
| 14-15 N | 77 | 3.029 | 2.17-4.06 | 2149 | 0.3802 | 275.0 | 0.126 |
| 15-16 N | 59 | 1.859 | 1.10-2.61 | 1401 | 0.2354 | 178.1 | 0.127 |
| 16-17 N | 22 | 1.244 | 0.56-1.88 | 898 | 0.1574 | 114.4 | 0.126 |

From a straight line on the logarithm of the density, it falls to 0.62 times with each degree north here (0.61 from 12 to 14.5 N, 0.60 from 14.5 to 17 N), and to 0.59 in WGLC. North of 16 N gets 0.18 times what south of 13 N gets here, 0.16 in WGLC. Over the Senegalese cells the logarithm of the density correlates -0.94 with latitude here and -0.95 in WGLC; with longitude, 0.22 and 0.33.

**The control, and it decides the reading.** A circle of 25 km moved 100 km, over the circle at the place, at 1,000 random places in Senegal:

| Moved 100 km | 2.5 % | 5 % | 25 % | 50 % | 75 % | 95 % | 97.5 % | Share above 1 |
|---|---|---|---|---|---|---|---|---|
| North | 0.51 | 0.53 | 0.61 | 0.68 | 0.77 | 0.95 | 1.01 | 0.028 |
| South | 1.14 | 1.21 | 1.36 | 1.54 | 1.77 | 2.37 | 2.60 | 0.997 |
| East | 0.70 | 0.77 | 1.00 | 1.13 | 1.27 | 1.43 | 1.49 | 0.751 |
| West | 0.72 | 0.74 | 0.85 | 0.97 | 1.20 | 1.53 | 1.70 | 0.468 |
| North (WGLC) | 0.45 | 0.47 | 0.57 | 0.65 | 0.74 | 0.94 | 1.03 | 0.032 |
| South (WGLC) | 1.00 | 1.08 | 1.41 | 1.58 | 1.80 | 2.29 | 2.41 | 0.976 |
| East (WGLC) | 0.72 | 0.79 | 0.98 | 1.10 | 1.24 | 1.60 | 1.78 | 0.695 |
| West (WGLC) | 0.60 | 0.65 | 0.82 | 0.94 | 1.13 | 1.56 | 1.72 | 0.415 |

## The Atlantic coast

| Comparison | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the cells around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| 12.25-13.75 N, coastal over inland | 5 | 7.206 | 20 | 5.894 | 1.223 | 0.898-1.510 | 5 of 7 |
| the same, WGLC | 5 | 0.775 | 20 | 0.846 | 0.916 | 0.711-1.082 | 3 of 7 |
| 12.25-13.75 N, offshore over coastal | 5 | 5.697 | 5 | 7.206 | 0.791 | 0.699-0.884 | 0 of 7 |
| the same, WGLC | 5 | 0.793 | 5 | 0.775 | 1.023 | 0.953-1.083 | 4 of 7 |
| 13.75-14.75 N, coastal over inland | 4 | 4.878 | 18 | 3.394 | 1.437 | 1.022-1.923 | 5 of 7 |
| the same, WGLC | 4 | 0.550 | 18 | 0.398 | 1.381 | 1.033-1.756 | 6 of 7 |
| 13.75-14.75 N, offshore over coastal | 4 | 4.141 | 4 | 4.878 | 0.849 | 0.687-1.092 | 3 of 7 |
| the same, WGLC | 4 | 0.491 | 4 | 0.550 | 0.894 | 0.783-1.054 | 2 of 7 |
| 14.75-16.25 N, coastal over inland | 6 | 2.202 | 25 | 1.866 | 1.180 | 0.975-1.387 | 5 of 7 |
| the same, WGLC | 6 | 0.250 | 25 | 0.226 | 1.105 | 0.946-1.309 | 5 of 7 |
| 14.75-16.25 N, offshore over coastal | 6 | 1.803 | 6 | 2.202 | 0.819 | 0.732-0.879 | 0 of 7 |
| the same, WGLC | 6 | 0.268 | 6 | 0.250 | 1.072 | 0.959-1.142 | 5 of 7 |
| 12.25-16.25 N, coastal over inland | 15 | 4.594 | 63 | 3.589 | 1.280 | 1.035-1.512 | 6 of 7 |
| the same, WGLC | 15 | 0.506 | 63 | 0.473 | 1.069 | 0.857-1.253 | 4 of 7 |
| 12.25-16.25 N, offshore over coastal | 15 | 3.733 | 15 | 4.594 | 0.812 | 0.753-0.883 | 0 of 7 |
| the same, WGLC | 15 | 0.503 | 15 | 0.506 | 0.995 | 0.929-1.063 | 4 of 7 |

Made-up coasts on land:

| Comparison | Made-up coasts | 2.5 % | 50 % | 97.5 % | Made-up coasts as far from 1 as the real one, same side |
|---|---|---|---|---|---|
| 12.25-13.75 N, coastal over inland | 122 | 0.80 | 0.98 | 1.43 | 19 |
| the same, WGLC | 122 | 0.76 | 1.02 | 1.34 | 21 (as low) |
| 12.25-13.75 N, offshore over coastal | 157 | 0.88 | 0.99 | 1.16 | 0 |
| the same, WGLC | 157 | 0.86 | 1.00 | 1.14 | 68 (as high) |
| 13.75-14.75 N, coastal over inland | 144 | 0.76 | 0.93 | 1.42 | 4 |
| the same, WGLC | 144 | 0.79 | 0.94 | 1.32 | 3 |
| 13.75-14.75 N, offshore over coastal | 166 | 0.85 | 0.98 | 1.19 | 4 |
| the same, WGLC | 166 | 0.85 | 0.99 | 1.15 | 14 |
| 14.75-16.25 N, coastal over inland | 139 | 0.71 | 0.91 | 1.36 | 9 |
| the same, WGLC | 139 | 0.72 | 0.92 | 1.34 | 20 |
| 14.75-16.25 N, offshore over coastal | 161 | 0.88 | 0.98 | 1.19 | 0 |
| the same, WGLC | 161 | 0.87 | 0.98 | 1.22 | 31 (as high) |
| 12.25-16.25 N, coastal over inland | 121 | 0.82 | 0.94 | 1.34 | 9 |
| the same, WGLC | 121 | 0.80 | 1.00 | 1.25 | 37 |
| 12.25-16.25 N, offshore over coastal | 156 | 0.90 | 0.99 | 1.10 | 0 |
| the same, WGLC | 156 | 0.89 | 0.99 | 1.10 | 82 |

## The Casamance (outlined by hand)

| Comparison | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the cells around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Casamance over the south-east (same latitudes, east of 13.8 W) | 18 | 6.408 | 16 | 7.764 | 0.825 | 0.654-1.053 | 3 of 7 |
| the same, WGLC | 18 | 0.894 | 16 | 1.136 | 0.787 | 0.614-1.024 | 2 of 7 |
| Casamance over Senegal north of The Gambia (north of 13.8 N) | 18 | 6.408 | 177 | 2.521 | 2.541 | 2.191-2.975 | 7 of 7 |
| the same, WGLC | 18 | 0.894 | 177 | 0.322 | 2.780 | 2.288-3.408 | 7 of 7 |

| The same pair moved east | Positions | 2.5 % | 50 % | 97.5 % | Positions as far from 1 as the real one, same side |
|---|---|---|---|---|---|
| Casamance over the south-east | 67 | 0.55 | 0.68 | 1.05 | 55 |
| the same, WGLC | 67 | 0.67 | 0.80 | 1.30 | 30 |
| Casamance over the north | 76 | 1.82 | 2.24 | 2.61 | 7 |
| the same, WGLC | 76 | 2.17 | 2.63 | 2.94 | 14 |

## Dakar and Touba

**Dakar cannot be tested by the city rule.** No cell has its centre on land within 25 km of Dakar's centre: the three cells within 25 km all have their centre at sea, and the nearest land cell centre is 34.6 km away. The Cap-Vert peninsula is narrower than a cell.

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Touba | 1 | 2.285 | 79 | 2.841 | 0.804 | 0.658-0.928 | 1 of 7 |
| Touba (WGLC) | 1 | 0.322 | 79 | 0.337 | 0.958 | 0.744-1.180 | 3 of 7 |

| Random places | 2.5 % | 50 % | 97.5 % | As low as Touba |
|---|---|---|---|---|
| Anywhere in Senegal | 0.71 | 0.92 | 1.28 | 160 of 1000 |
| Within half a degree of Touba's latitude | 0.76 | 0.94 | 1.15 | 80 of 1000 |
| Anywhere in Senegal (WGLC) | 0.65 | 0.92 | 1.29 | 637 of 1000 |
| Within half a degree of Touba's latitude (WGLC) | 0.70 | 0.91 | 1.13 | 689 of 1000 |

**Follow-up (added after the run showed Dakar had no land cell): Dakar with all cells within 25 km, land or sea.** Those three cells (centres 14.625 N 17.625 W, 14.625 N 17.375 W, 14.875 N 17.375 W) against the 23 land cells 50 to 150 km away. Control: the same rule at 1,000 random places on the Senegalese coast (a sea cell centre within 25 km).

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Dakar, cells within 25 km (land or sea) | 3 | 2.282 | 23 | 3.462 | 0.659 | 0.383-1.057 | 1 of 7 |
| the same, WGLC | 3 | 0.262 | 23 | 0.393 | 0.668 | 0.422-0.916 | 1 of 7 |

| Random places on the coast, same rule | 2.5 % | 50 % | 97.5 % | As low as Dakar |
|---|---|---|---|---|
| All 1,000 | 0.69 | 1.02 | 1.55 | 24 of 1000 |
| All 1,000 (WGLC) | 0.67 | 0.93 | 1.71 | 30 of 1000 |
| The 61 with no land cell centre within 25 km, as Dakar | 0.60 | 0.72 | 0.92 | 24 of 61 |
| The same 61 (WGLC) | 0.65 | 0.69 | 0.90 | 19 of 61 |

**Reading:**
- **Ground lightning falls steadily from the wet south to the dry north, in both networks,** from 7.05 strokes per km² a year at 12-13 N to 1.24 at 16-17 N here, and from 1.01 to 0.157 in WGLC. The fall is about the same in every part: 0.62 times per degree north here, 0.59 in WGLC. That is steeper than the fall of about 0.70 per degree reported for Mali, Niger and Chad (not rerun here). The control shows the change is with latitude: a circle moved 100 km north is at or below 1 at 972 of 1,000 places (middle 0.68), moved south above 1 at 997 of 1,000 (middle 1.54). Moved west it is above 1 at about half the places (0.468, middle 0.97). **Moved east it is above 1 at three places in four** (0.751, middle 1.13; WGLC 0.695 and 1.10): Senegal also gets brighter from west to east, though much less than from north to south. Part of that is the coast and the sea (below), part the brighter south-east.
- **The sea just offshore is darker than the coast in this grid but not in WGLC.** Here the offshore cells have 0.79 to 0.85 times the coastal land, and in three of the four bands no made-up coast on land is as low (0 of 157, 0 of 161, 0 of 156; in the middle band 4 of 166). In WGLC the sea has 0.89 to 1.07 times the coast, ordinary against the made-up coasts. Mauritania found the same split between the two networks. So either GLD360 sees the sea worse than the land here, or WWLLN sees it better; it cannot be told from here, and it is a fact about the networks as much as about the sea.
- **The coast around the Saloum delta and the Petite Côte (13.75-14.75 N) is brighter than the inland, in both networks:** 1.44 times here and 1.38 in WGLC, and only 4 and 3 of 144 made-up coasts on land are as high. But this band was chosen after the brighter strip had been seen on the map, so it is weaker than it looks; it has only 4 coastal cells, and in 2 of the 7 years it is not above 1 here (1 in WGLC).
- **The rest of the coast shows nothing clear.** The coast as a whole is 1.28 times the inland here (9 of 121 made-up coasts as high) but 1.07 in WGLC (37 of 121). The Grande Côte is 1.18 and 1.11 (9 and 20 of 139). The Casamance coast is 1.22 here but 0.92 in WGLC: the networks disagree.
- **The Casamance gets what its latitude gives.** It has 2.54 times as much as Senegal north of The Gambia here and 2.78 in WGLC, every year, but the same pair of areas moved east gets 2.24 and 2.63 in the middle, and 7 and 14 of 76 positions are as high. Against the south-east at the same latitudes it is darker (0.83 here, 0.79 in WGLC), but moved east the same pair is darker still in the middle (0.68 and 0.80): the land keeps getting brighter towards the Guinea highlands. So the Casamance shows nothing of its own. With only 67 and 76 positions, these controls are weaker than 1,000 random places.
- **Touba shows nothing.** 0.80 times the land around here, 0.96 in WGLC; 80 of 1,000 places at its latitude are as low here, 689 in WGLC. Only one cell has its centre within 25 km of the city.
- **Dakar cannot be told apart from its peninsula.** Taking its three cells, land or sea, it has 0.66 times the land around in both networks. Against all coastal places that is low (24 and 30 of 1,000), but those places have more land in their cells than Dakar. Among the 61 coastal places whose cells are all sea by their centres, as Dakar's are, 24 and 19 are as low, so Dakar is ordinary for a place on the tip of the peninsula. Nearly all of those 61 places are on the Cap-Vert peninsula itself, so **this control is weak**: it compares Dakar mostly with its own surroundings.

**What could mislead:**
- **The Casamance is outlined by two straight lines** (13.1 N and 13.8 W), drawn by hand, not by the administrative border. The regions in `quality.md` are straight lines too.
- **Coast cells are partly sea, and the sea is darker in this grid.** So "coastal over inland" in this grid is pulled down by the sea in the coastal cells, and the offshore result depends on which network is right about the sea.
- **Few cells.** The coast bands have 4 to 6 coastal cells, the Casamance 18. Made-up coasts number 67 to 166, not 1,000, because Senegal is narrow and the land east of the coast at the same latitude has room for only so many.
- **Made-up coasts are lines on land:** they ask whether any strip of land differs that much from its neighbour, not whether a real coast elsewhere does.
- **Latitude is not the cause.** It stands for how far north the rains reach, which changes from year to year (see `quality.md`). The test cannot tell these apart.
- **What else could make Dakar dark:** its cells are mostly sea, which this grid sees darker; the land 50 to 150 km away lies east of it, at latitudes where the coast is brighter (above). The test does not show that the city does anything. **What else could make Touba dark here:** one cell is little, and the land around it reaches from the dry Ferlo to the brighter south; WGLC does not find it.
- **Seven years,** and one network for the map. The tests are on all months; Senegal's season is July to October (see `quality.md`).

Borders and sea: the project's borders (Natural Earth); a sea cell is one whose centre is inside no country. The centres of Dakar (14.69 N, 17.44 W) and Touba (14.86 N, 15.88 W), and the two lines around the Casamance: typed in by hand. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
