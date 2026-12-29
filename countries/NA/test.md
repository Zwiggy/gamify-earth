# Namibia: what does lightning prefer?
The data is a count per day in cells of about 28 km, so it cannot see a mast. It can see things 30 km wide or more. So the test asks three things: does the coast get a different amount of lightning from the land further in, do the larger towns get a different amount from the land around them, and does the Etosha pan?

**Method:** for the coast, take the Namibian land cells whose centre is within 50 km of a sea cell's centre and compare strokes per km² with the Namibian land further in; then bands by distance from the sea (0-50, 50-100, 100-200, 200-300 km), each against the land more than 300 km from the sea. A coast cell can be partly sea, so the coast is also tested with only the cells whose four corners are on land. For a town, take the cells whose centre is within 25 km of the town centre and compare with the land cells 50 to 150 km away. Walvis Bay and Swakopmund are 30 km apart and are taken as one place, at the midpoint. For the Etosha pan, take the cells whose centre is on the pan and compare with the land cells within 100 km. Land around a town may be in a neighbouring country (Rundu and Oshakati are close to Angola) but is never sea and never a lake. 1.00 means no different. The range (95 %) comes from resampling the seven years 2,000 times. `test.py` does all of it, on ground strokes 2019-2025, and then the same on WGLC (WWLLN network), a second network.

The Etosha pan is not in Natural Earth's lakes. It is in Natural Earth's dry lake beds ("playas", 1:10 million, public domain), so that file was used for it.

## The coast

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Coast, land within 50 km of the sea**, against all land further in | 69 | 0.065 | 1078 | 3.961 | **0.016** | 0.011-0.021 | 0 of 7 |
| Coast, 0-50 km, against the next band, 50-100 km | 69 | 0.065 | 104 | 0.223 | 0.291 | 0.232-0.388 | 0 of 7 |
| Band 0-50 km from the sea, against land more than 300 km in | 69 | 0.065 | 567 | 6.003 | 0.011 | 0.007-0.014 | 0 of 7 |
| Band 50-100 km, against land more than 300 km in | 104 | 0.223 | 567 | 6.003 | 0.037 | 0.023-0.051 | 0 of 7 |
| Band 100-200 km, against land more than 300 km in | 202 | 1.294 | 567 | 6.003 | 0.216 | 0.157-0.278 | 0 of 7 |
| Band 200-300 km, against land more than 300 km in | 205 | 2.767 | 567 | 6.003 | 0.461 | 0.407-0.505 | 0 of 7 |
| Coast, cells wholly on land, against all land further in | 38 | 0.072 | 1078 | 3.961 | 0.018 | 0.011-0.025 | 0 of 7 |
| Band 0-50 km, cells wholly on land, against land more than 300 km in | 38 | 0.072 | 567 | 6.003 | 0.012 | 0.007-0.017 | 0 of 7 |
| Band 50-100 km, cells wholly on land, against land more than 300 km in | 104 | 0.223 | 567 | 6.003 | 0.037 | 0.023-0.051 | 0 of 7 |

The same in WGLC:

| Place (WGLC) | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Coast, land within 50 km of the sea**, against all land further in | 69 | 0.008 | 1078 | 0.270 | **0.028** | 0.016-0.046 | 0 of 7 |
| Coast, 0-50 km, against the next band, 50-100 km | 69 | 0.008 | 104 | 0.016 | 0.470 | 0.278-0.780 | 1 of 7 |
| Band 0-50 km from the sea, against land more than 300 km in | 69 | 0.008 | 567 | 0.419 | 0.018 | 0.010-0.029 | 0 of 7 |
| Band 50-100 km, against land more than 300 km in | 104 | 0.016 | 567 | 0.419 | 0.039 | 0.020-0.059 | 0 of 7 |
| Band 100-200 km, against land more than 300 km in | 202 | 0.078 | 567 | 0.419 | 0.187 | 0.127-0.265 | 0 of 7 |
| Band 200-300 km, against land more than 300 km in | 205 | 0.173 | 567 | 0.419 | 0.413 | 0.343-0.465 | 0 of 7 |
| Coast, cells wholly on land, against all land further in | 38 | 0.008 | 1078 | 0.270 | 0.029 | 0.015-0.049 | 0 of 7 |
| Band 0-50 km, cells wholly on land, against land more than 300 km in | 38 | 0.008 | 567 | 0.419 | 0.019 | 0.010-0.031 | 0 of 7 |
| Band 50-100 km, cells wholly on land, against land more than 300 km in | 104 | 0.016 | 567 | 0.419 | 0.039 | 0.021-0.060 | 0 of 7 |

**Compared with chance.** Added in review (`chance.py`): the strip of coast was moved to every inland place where its own shape fits on land more than 100 km from the sea, and compared with the rest of the land in the same way.

| Strip | Cells | Times the land further in | Places tried | Middle | Lowest | As dark as the coast |
|---|---|---|---|---|---|---|
| **The whole coast** | 559 | 0.017 | 147 | 0.73 | 0.23 | none |
| North of 22.8 S | 282 | 0.010 | 1,465 | 1.17 | 0.26 | none |
| South of 22.8 S | 277 | 0.038 | 1,735 | 1.15 | 0.14 | none |

No inland strip of the same shape comes near it. (These are the map's 0.1 degree cells, so the counts of cells and the first ratio differ a little from the table above.)

## Towns and the Etosha pan

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Windhoek | 3 | 4.370 | 88 | 3.495 | 1.250 | 1.065-1.440 | 5 of 7 |
| Walvis Bay and Swakopmund | 2 | 0.029 | 51 | 0.265 | 0.110 | 0.076-0.198 | 0 of 7 |
| Rundu | 2 | 6.421 | 89 | 7.662 | 0.838 | 0.721-0.962 | 1 of 7 |
| Oshakati | 3 | 4.496 | 84 | 5.036 | 0.893 | 0.789-1.007 | 2 of 7 |
| Etosha pan | 5 | 4.045 | 67 | 5.596 | 0.723 | 0.637-0.798 | 0 of 7 |

The same in WGLC:

| Place (WGLC) | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Windhoek | 3 | 0.185 | 88 | 0.192 | 0.965 | 0.701-1.167 | 3 of 7 |
| Walvis Bay and Swakopmund | 2 | 0.001 | 51 | 0.011 | 0.134 | 0.067-0.376 | 0 of 7 |
| Rundu | 2 | 0.545 | 89 | 0.673 | 0.811 | 0.703-0.911 | 0 of 7 |
| Oshakati | 3 | 0.516 | 84 | 0.506 | 1.021 | 0.895-1.180 | 4 of 7 |
| Etosha pan | 5 | 0.401 | 67 | 0.474 | 0.847 | 0.685-0.960 | 1 of 7 |

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from the land around it with no town there at all, and in Namibia much more so near the desert. So the town test was run on three sets of 1,000 random places, drawn evenly by area: anywhere in Namibia; within 50 km of the sea; more than 150 km from the sea. The last is the fair control for the inland towns and the pan, whose rings then hold little desert.

| Random places | 2.5 % | 5 % | 25 % | 50 % | 75 % | 95 % | 97.5 % |
|---|---|---|---|---|---|---|---|
| Anywhere in Namibia | 0.08 | 0.15 | 0.79 | 0.96 | 1.08 | 1.24 | 1.31 |
| Within 50 km of the sea | 0.03 | 0.03 | 0.06 | 0.12 | 0.21 | 0.42 | 0.51 |
| More than 150 km from the sea | 0.74 | 0.79 | 0.92 | 1.01 | 1.10 | 1.28 | 1.35 |

| Place | Times the land around | Random places as far from 1, same side: anywhere | within 50 km of the sea | more than 150 km from the sea |
|---|---|---|---|---|
| Windhoek | 1.25 | 46 of 1000 | - | 58 of 1000 |
| Walvis Bay and Swakopmund | 0.11 | 32 of 1000 | 472 of 1000 | - |
| Rundu | 0.84 | 295 of 1000 | - | 100 of 1000 |
| Oshakati | 0.89 | 360 of 1000 | - | 180 of 1000 |
| Etosha pan | 0.72 | 229 of 1000 | - | 20 of 1000 |

(A dash: that control does not fit that place. The script prints those numbers too.)

**Reading:**
- **The coast gets far less ground lightning than the land further in, and it is a slope, not an edge.** The first 50 km have 0.016 times the strokes of the land further in, in every year; 0.018 on cells wholly on land. Each band from the sea is darker than the next: 0.011, 0.037, 0.216 and 0.461 times the land more than 300 km in. WGLC finds the same slope, band by band, at 0.018, 0.039, 0.187 and 0.413. So both networks see it, and the part-sea cells do not cause it.
- **The step from the first 50 km to the next 50 km is weaker in WGLC** (0.47, range 0.28-0.78, against 0.29 here). WGLC has only 2,630 strokes in seven years in the first 50 km, so its figure is rough.
- **No town shows anything of its own.** Walvis Bay and Swakopmund (0.11) look very low against all of Namibia, but random places on the coast are just as low: 472 of 1,000 are at or below it. That is the coast, not the towns. Rundu (0.84) and Oshakati (0.89) are within the spread of inland random places (100 and 180 of 1,000 as low). WGLC has only 14 strokes in seven years in the Walvis Bay and Swakopmund cells.
- **Windhoek (1.25) is not shown.** It is above the land around in five of seven years, and only one random place in seventeen to twenty-two does as much (46 and 58 of 1,000). But WGLC finds Windhoek at 0.97, no different from the land around. A rise that only one network sees is not a finding.
- **The Etosha pan is darker than the land around it, in both networks.** Here 0.72 (0.64-0.80), below 1 in all seven years; in WGLC 0.85 (0.69-0.96), below 1 in six. Only 20 of 1,000 inland random places are as low. This is a hint, not proof: five places were tested, so one result that one random place in fifty reaches is not strong, and the two networks do not agree on how much darker the pan is.

**What could mislead:**
- **This does not show why the coast is dark.** The coast of Namibia is the Namib desert. The test cannot tell the sea apart from the desert, the cold current or the land's height. It shows only that both networks find the same slope.
- **The Etosha pan lies where lightning rises fast to the north** (the Owambo plain, see `quality.md`), so its ring is brighter on one side. Random places have the same kind of slope in their rings, which is why the control matters, but the pan also is flat and bare, and the test cannot say which of these counts.
- **Windhoek sits in the highlands,** higher than much of the land around. Whatever makes it brighter in this grid, if anything, need not be the town.
- **Rundu and Oshakati are on or near the Angolan border;** their cells hold Angolan land too.
- **Two or three cells per town.** A town centre can sit near a cell's edge, and the cells also hold countryside.
- **Seven years,** and one network for the map.

Lakes and dry lake beds: Natural Earth, public domain, https://www.naturalearthdata.com . Town centres: typed in by hand, to a hundredth of a degree. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
