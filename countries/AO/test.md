# Angola: what does lightning prefer?
The data is a count per day in cells of about 28 km (27.8 km north-south, 26.5 to 27.7 km east-west in Angola), so it cannot see a mast. It can see things 30 km wide or more. So the test asks two things: does the coast get a different amount of lightning from the land further in, in the north and in the desert south, and do the three biggest cities, Luanda, Huambo and Lubango, get a different amount from the land around them? Natural Earth's lakes (1:10 million) hold no lake in or near Angola, so no water was tested.

**Method:** for the coast, take the Angolan land cells whose centre is within 50 km of a sea cell's centre and compare strokes per km² with the Angolan land further in; then bands by distance from the sea (0-50, 50-100, 100-200, 200-300 km), each against the land more than 300 km from the sea. All of it twice: north of 12 S (Cabinda, Luanda, Kwanza Sul) and south of 12 S (Benguela and the desert coast of Namibe, like Namibia's next door). A coast cell can be partly sea, so the coast is also tested with only the cells whose four corners are on land. For a city, take the cells whose centre is within 25 km of the city centre and compare with the land cells 50 to 150 km away; that land may be in a neighbouring country but is never sea. 1.00 means no different. The range (95 %) comes from resampling the seven years 2,000 times. `test.py` does all of it, on ground strokes 2019-2025, and then the same on WGLC (WWLLN network), a second network.

## The coast

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **North: coast, land within 50 km of the sea**, against all land further in | 40 | 3.721 | 722 | 13.255 | **0.281** | 0.222-0.331 | 0 of 7 |
| North: coast, 0-50 km, against the next band, 50-100 km | 40 | 3.721 | 61 | 7.702 | 0.483 | 0.450-0.543 | 0 of 7 |
| North: band 0-50 km, against land more than 300 km in | 40 | 3.721 | 477 | 14.156 | 0.263 | 0.203-0.318 | 0 of 7 |
| North: band 50-100 km, against land more than 300 km in | 61 | 7.702 | 477 | 14.156 | 0.544 | 0.418-0.659 | 0 of 7 |
| North: band 100-200 km, against land more than 300 km in | 96 | 12.912 | 477 | 14.156 | 0.912 | 0.743-1.099 | 2 of 7 |
| North: band 200-300 km, against land more than 300 km in | 88 | 12.607 | 477 | 14.156 | 0.891 | 0.811-0.988 | 1 of 7 |
| North: coast, cells wholly on land, against all land further in | 22 | 4.333 | 722 | 13.255 | 0.327 | 0.260-0.384 | 0 of 7 |
| North: band 0-50 km, cells wholly on land, against land more than 300 km in | 22 | 4.333 | 477 | 14.156 | 0.306 | 0.236-0.371 | 0 of 7 |
| **South: coast, land within 50 km of the sea**, against all land further in | 29 | 0.451 | 880 | 7.894 | **0.057** | 0.034-0.079 | 0 of 7 |
| South: coast, 0-50 km, against the next band, 50-100 km | 29 | 0.451 | 50 | 3.717 | 0.121 | 0.096-0.137 | 0 of 7 |
| South: band 0-50 km, against land more than 300 km in | 29 | 0.451 | 657 | 8.085 | 0.056 | 0.033-0.079 | 0 of 7 |
| South: band 50-100 km, against land more than 300 km in | 50 | 3.717 | 657 | 8.085 | 0.460 | 0.326-0.610 | 0 of 7 |
| South: band 100-200 km, against land more than 300 km in | 85 | 8.957 | 657 | 8.085 | 1.108 | 0.875-1.323 | 3 of 7 |
| South: band 200-300 km, against land more than 300 km in | 88 | 7.821 | 657 | 8.085 | 0.967 | 0.838-1.082 | 3 of 7 |
| South: coast, cells wholly on land, against all land further in | 10 | 0.923 | 880 | 7.894 | 0.117 | 0.066-0.161 | 0 of 7 |
| South: band 0-50 km, cells wholly on land, against land more than 300 km in | 10 | 0.923 | 657 | 8.085 | 0.114 | 0.062-0.162 | 0 of 7 |

The same in WGLC:

| Place (WGLC) | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **North: coast, land within 50 km of the sea**, against all land further in | 40 | 0.440 | 722 | 1.079 | **0.408** | 0.309-0.494 | 0 of 7 |
| North: coast, 0-50 km, against the next band, 50-100 km | 40 | 0.440 | 61 | 0.667 | 0.660 | 0.610-0.725 | 0 of 7 |
| North: band 0-50 km, against land more than 300 km in | 40 | 0.440 | 477 | 1.198 | 0.368 | 0.270-0.455 | 0 of 7 |
| North: band 50-100 km, against land more than 300 km in | 61 | 0.667 | 477 | 1.198 | 0.557 | 0.422-0.681 | 0 of 7 |
| North: band 100-200 km, against land more than 300 km in | 96 | 0.853 | 477 | 1.198 | 0.712 | 0.615-0.815 | 0 of 7 |
| North: band 200-300 km, against land more than 300 km in | 88 | 0.971 | 477 | 1.198 | 0.811 | 0.760-0.882 | 1 of 7 |
| North: coast, cells wholly on land, against all land further in | 22 | 0.467 | 722 | 1.079 | 0.432 | 0.323-0.529 | 0 of 7 |
| North: band 0-50 km, cells wholly on land, against land more than 300 km in | 22 | 0.467 | 477 | 1.198 | 0.390 | 0.286-0.488 | 0 of 7 |
| **South: coast, land within 50 km of the sea**, against all land further in | 29 | 0.059 | 880 | 0.669 | **0.088** | 0.046-0.135 | 0 of 7 |
| South: coast, 0-50 km, against the next band, 50-100 km | 29 | 0.059 | 50 | 0.256 | 0.230 | 0.170-0.308 | 0 of 7 |
| South: band 0-50 km, against land more than 300 km in | 29 | 0.059 | 657 | 0.694 | 0.085 | 0.042-0.131 | 0 of 7 |
| South: band 50-100 km, against land more than 300 km in | 50 | 0.256 | 657 | 0.694 | 0.369 | 0.236-0.524 | 0 of 7 |
| South: band 100-200 km, against land more than 300 km in | 85 | 0.646 | 657 | 0.694 | 0.931 | 0.725-1.130 | 2 of 7 |
| South: band 200-300 km, against land more than 300 km in | 88 | 0.734 | 657 | 0.694 | 1.057 | 0.932-1.176 | 4 of 7 |
| South: coast, cells wholly on land, against all land further in | 10 | 0.106 | 880 | 0.669 | 0.159 | 0.077-0.249 | 0 of 7 |
| South: band 0-50 km, cells wholly on land, against land more than 300 km in | 10 | 0.106 | 657 | 0.694 | 0.153 | 0.072-0.242 | 0 of 7 |

## Cities

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Luanda (12 km from the sea) | 1 | 1.907 | 39 | 5.878 | 0.324 | 0.208-0.455 | 0 of 7 |
| Huambo (241 km from the sea) | 4 | 10.788 | 78 | 11.645 | 0.926 | 0.848-1.012 | 3 of 7 |
| Lubango (147 km from the sea) | 2 | 5.785 | 85 | 5.245 | 1.103 | 0.975-1.226 | 5 of 7 |

The same in WGLC:

| Place (WGLC) | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Luanda | 1 | 0.165 | 39 | 0.496 | 0.332 | 0.218-0.445 | 0 of 7 |
| Huambo | 4 | 0.932 | 78 | 0.972 | 0.960 | 0.860-1.072 | 2 of 7 |
| Lubango | 2 | 0.433 | 85 | 0.445 | 0.973 | 0.801-1.163 | 4 of 7 |

(Distance from the sea: from the city centre to the nearest sea cell centre.)

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from the land around it with no city there at all, and in Angola much more so near the sea. So the city test was run on sets of 1,000 random places, drawn evenly by area: anywhere in Angola; for each city, at about the same distance from the sea as the city (within 50 km of it); near the sea, north and south of 12 S; and more than 300 km from the sea.

| Random places | 2.5 % | 5 % | 25 % | 50 % | 75 % | 95 % | 97.5 % |
|---|---|---|---|---|---|---|---|
| Anywhere in Angola | 0.13 | 0.35 | 0.88 | 0.97 | 1.06 | 1.32 | 1.45 |
| 0-62 km from the sea (for Luanda) | 0.02 | 0.03 | 0.14 | 0.37 | 0.58 | 0.81 | 0.88 |
| 191-291 km from the sea (for Huambo) | 0.79 | 0.81 | 0.91 | 0.99 | 1.07 | 1.33 | 1.41 |
| 97-197 km from the sea (for Lubango) | 0.57 | 0.72 | 1.00 | 1.19 | 1.39 | 1.67 | 1.75 |
| Within 50 km of the sea, north of 12 S | 0.17 | 0.21 | 0.36 | 0.47 | 0.63 | 0.79 | 0.83 |
| Within 50 km of the sea, south of 12 S | 0.02 | 0.02 | 0.04 | 0.08 | 0.16 | 0.33 | 0.47 |
| More than 300 km from the sea | 0.76 | 0.81 | 0.92 | 0.98 | 1.05 | 1.16 | 1.22 |

| Place | Times the land around | Random places as far from 1, same side: anywhere | at the same distance from the sea |
|---|---|---|---|
| Luanda | 0.32 | 47 of 1000 | 432 of 1000 |
| Huambo | 0.93 | 373 of 1000 | 306 of 1000 |
| Lubango | 1.10 | 180 of 1000 | 632 of 1000 |

**Moving the strip.** Added in review. The coast strip's own shape was laid over every inland place in Angola where it fits (more than 100 km from the sea, four ways up) and compared with the rest of the inland. `chance.py` does it on the map's own cells of 0.1 degree, so the strip's figures differ a little from the table above.

| Coast strip | Cells | Times the inland | Moved to | Middle | Lowest | As dark |
|---|---|---|---|---|---|---|
| North of 12 S | 339 | 0.318 | 3,178 places | 0.98 | 0.60 | 0 |
| South of 12 S | 250 | 0.104 | 3,984 places | 0.98 | 0.51 | 0 |

No inland place comes near either strip. The same check on the quarter-degree cells gives none as dark either, in this data or in WGLC.

**Reading:**
- **The coast gets less ground lightning than the land further in, in the north and far more so in the south.** The first 50 km have 0.28 times the strokes of the land further in north of 12 S, and 0.057 south of it, in every year; 0.33 and 0.12 on cells wholly on land. WGLC finds the same, at 0.41 and 0.088. Random places by the sea agree: their small circle against its ring is at 0.47 in the middle north of 12 S and 0.08 south of it, while random places far from the sea sit around 0.98, with 95 % of them between 0.76 and 1.22. So the coast is unlike any inland place, in both halves, in both networks.
- **The dark strip is about 100 km wide, then it stops.** Band by band against the land more than 300 km in: north 0.26, 0.54, then 0.91 and 0.89; south 0.056, 0.46, then 1.11 and 0.97. In Namibia, next door, the slope went on to 300 km (see `countries/NA/test.md`). Here the land 100-300 km from the sea is as bright as the land further in, or close to it.
- **WGLC makes the coast less dark than this grid does,** in the north most (0.41 against 0.28; the next band, 0.66 against 0.48). WGLC also finds the north a little darker 100-300 km from the sea (0.71 and 0.81) than this grid does (0.91 and 0.89). Which is right cannot be told from here; both see a dark coast.
- **No city shows anything of its own.** Luanda (0.32) looks very low against all of Angola: only 47 of 1,000 random places are as low. But random places near the sea are just as low: 432 of 1,000 at the same distance from the sea are at or below it. That is the coast, not the city. WGLC gives Luanda the same, 0.33. Huambo (0.93) and Lubango (1.10) are well inside the spread of random places at their distance from the sea, and WGLC finds them at 0.96 and 0.97.

**What could mislead:**
- **This does not show why the coast is dark.** The south coast of Angola is desert. The test cannot tell the sea apart from the dry climate, the cold current or the land's height. It shows only that both networks find a dark strip about 100 km wide, much darker in the south.
- **Part-sea cells.** A coast cell can be partly sea, which could lower its count. With only the cells wholly on land the coast is still dark (0.33 north, 0.12 south), so the part-sea cells do not cause it, though they deepen it in the south.
- **Luanda has only one cell** whose centre is within 25 km of the city centre and on land, and much of its ring is sea, so its "land around" is the coastal strip and the land behind it.
- **Huambo and Lubango are in the highlands.** The central highlands (Huambo, Bié) are named here only as a region; height was not tested. Whatever makes a highland city differ from its ring, if anything, need not be the city.
- **The busiest cell south of 12 S lies inland from Benguela** (12.1 S 14.6 E, 23.8 strokes per km² a year, see `quality.md`), not far from the coast; it may lift one of the southern bands. Why it is bright was not tested.
- **Two to four cells per city.** A city centre can sit near a cell's edge, and the cells also hold countryside.
- **Seven years,** and one network for the map.

Borders and sea: the project's borders (Natural Earth); a sea cell is one whose centre is inside no country. City centres: typed in by hand, to a hundredth of a degree. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
