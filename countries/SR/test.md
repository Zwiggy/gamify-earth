# Suriname: what does lightning prefer?
The data is a count per day in cells of about 28 km by 28 km, so it cannot see a mast. It can see things 30 km wide or more. So the test asks three things: does the coast get a different amount of lightning from the land behind it, does the Brokopondo reservoir get a different amount from the land around it, and does Paramaribo stand out from the land around it?

**Method.** `test.py` does all of it, on ground strokes 2019-2025, and runs every row in the second network, WGLC (WWLLN), on the same cells and years. 1.00 means no different. The range (95 %) comes from resampling the seven years 2,000 times; it covers only the difference between years.
- **Coast, in bands.** A cell is sea if its centre is in no country. Suriname's cells are put in bands by the distance from their centre to the nearest sea cell's centre. Each band is compared with the far inland (Suriname's cells 300 km or more from the sea). Then the coast band (under 50 km) is compared with the land just behind it (50 to 150 km): all of it, only the cells whose four corners are on land, and split at 55.5 W, near Paramaribo, each side against the land behind it on the same side.
- **Reservoir.** Brokopondo (the Van Blommestein lake) is the only lake in Natural Earth inside Suriname. The cells whose centre is on it (4 cells, 3,080 km², middle at 4.75 N 55.00 W, 152 km from the sea on average) against the land cells within 100 km (Suriname or a neighbour, never sea or lake). Also: the land within 50 km of the reservoir against the land 50 to 100 km from it, and the reservoir against the land around it west and east of 55 W.
- **Paramaribo.** The cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away (Suriname or a neighbour, never sea). As Paramaribo is on the coast, it is also compared with coast-band cells 50 to 200 km along the coast.
- **Drawn by hand:** no region in this test is outlined by hand, but the split of the coast at 55.5 W and of the reservoir's surroundings at 55 W are lines chosen by hand, and the boxes for the regions in `quality.md` (dark south-centre, south-west, north-east corner) were typed in by hand from the map. The city centre is typed in by hand, to a hundredth of a degree.

FLASHMAP, ground strokes 2019-2025:

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Band 0 to 50 km from the sea, against 300 km or more | 17 | 4.05 | 43 | 1.23 | 3.30 | 2.85-3.90 | 7 of 7 |
| Band 50 to 100 km from the sea, against 300 km or more | 24 | 4.86 | 43 | 1.23 | 3.96 | 3.24-4.88 | 7 of 7 |
| Band 100 to 150 km from the sea, against 300 km or more | 30 | 2.62 | 43 | 1.23 | 2.13 | 1.81-2.54 | 7 of 7 |
| Band 150 to 200 km from the sea, against 300 km or more | 24 | 2.01 | 43 | 1.23 | 1.64 | 1.46-1.83 | 7 of 7 |
| Band 200 to 300 km from the sea, against 300 km or more | 52 | 1.50 | 43 | 1.23 | 1.22 | 1.10-1.35 | 6 of 7 |
| Coast band (under 50 km) against 50 to 150 km | 17 | 4.05 | 54 | 3.61 | 1.12 | 1.05-1.22 | 7 of 7 |
| Coast band, cells wholly on land, against 50 to 150 km | 6 | 6.17 | 54 | 3.61 | 1.71 | 1.58-1.84 | 7 of 7 |
| Coast band west of 55.5 W against 50 to 150 km west of 55.5 W | 10 | 5.18 | 35 | 3.50 | 1.48 | 1.36-1.61 | 7 of 7 |
| Coast band east of 55.5 W against 50 to 150 km east of 55.5 W | 7 | 2.43 | 19 | 3.82 | 0.64 | 0.56-0.73 | 0 of 7 |
| Brokopondo reservoir, against the land within 100 km | 4 | 3.54 | 52 | 2.83 | 1.25 | 1.05-1.45 | 6 of 7 |
| Land within 50 km of the reservoir, against land 50 to 100 km from it | 12 | 2.87 | 40 | 2.82 | 1.02 | 0.92-1.12 | 5 of 7 |
| Brokopondo reservoir, against the land within 100 km west of 55 W | 4 | 3.54 | 26 | 3.17 | 1.12 | 0.92-1.30 | 5 of 7 |
| Brokopondo reservoir, against the land within 100 km east of 55 W | 4 | 3.54 | 26 | 2.49 | 1.42 | 1.22-1.61 | 6 of 7 |
| Paramaribo | 2 | 4.12 | 39 | 3.72 | 1.11 | 0.88-1.41 | 3 of 7 |
| Paramaribo, against the coast band 50 to 200 km away | 2 | 4.12 | 12 | 3.83 | 1.08 | 0.86-1.35 | 3 of 7 |

WGLC (WWLLN network), same cells and years:

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Band 0 to 50 km from the sea, against 300 km or more | 17 | 0.99 | 43 | 0.30 | 3.32 | 3.02-3.72 | 7 of 7 |
| Band 50 to 100 km from the sea, against 300 km or more | 24 | 1.06 | 43 | 0.30 | 3.57 | 3.11-4.23 | 7 of 7 |
| Band 100 to 150 km from the sea, against 300 km or more | 30 | 0.64 | 43 | 0.30 | 2.15 | 1.88-2.54 | 7 of 7 |
| Band 150 to 200 km from the sea, against 300 km or more | 24 | 0.51 | 43 | 0.30 | 1.70 | 1.54-1.90 | 7 of 7 |
| Band 200 to 300 km from the sea, against 300 km or more | 52 | 0.39 | 43 | 0.30 | 1.33 | 1.26-1.42 | 7 of 7 |
| Coast band (under 50 km) against 50 to 150 km | 17 | 0.99 | 54 | 0.83 | 1.20 | 1.10-1.30 | 7 of 7 |
| Coast band, cells wholly on land, against 50 to 150 km | 6 | 1.44 | 54 | 0.83 | 1.74 | 1.55-1.89 | 7 of 7 |
| Coast band west of 55.5 W against 50 to 150 km west of 55.5 W | 10 | 1.25 | 35 | 0.82 | 1.54 | 1.38-1.70 | 7 of 7 |
| Coast band east of 55.5 W against 50 to 150 km east of 55.5 W | 7 | 0.61 | 19 | 0.85 | 0.72 | 0.64-0.81 | 0 of 7 |
| Brokopondo reservoir, against the land within 100 km | 4 | 0.87 | 52 | 0.66 | 1.33 | 1.16-1.52 | 7 of 7 |
| Land within 50 km of the reservoir, against land 50 to 100 km from it | 12 | 0.68 | 40 | 0.65 | 1.04 | 0.98-1.08 | 6 of 7 |
| Brokopondo reservoir, against the land within 100 km west of 55 W | 4 | 0.87 | 26 | 0.73 | 1.19 | 1.04-1.37 | 5 of 7 |
| Brokopondo reservoir, against the land within 100 km east of 55 W | 4 | 0.87 | 26 | 0.58 | 1.51 | 1.29-1.74 | 7 of 7 |
| Paramaribo | 2 | 1.04 | 39 | 0.84 | 1.24 | 1.01-1.51 | 5 of 7 |
| Paramaribo, against the coast band 50 to 200 km away | 2 | 1.04 | 12 | 0.94 | 1.11 | 0.91-1.32 | 3 of 7 |

Brokopondo by year, 2019-2025, against the land within 100 km: FLASHMAP 1.22, 1.16, 1.64, 1.38, 0.82, 1.01, 1.35; WGLC 1.02, 1.25, 1.81, 1.38, 1.13, 1.09, 1.41.

**The controls, and they decide the reading.** A place can differ from what is around it with no reservoir or city there at all.
- For the reservoir, its own four cells moved, without turning, to 1,000 places in Suriname where every moved cell is land, each against the land within 100 km. They fit in 166 different places, so the 1,000 draws repeat them. One in twenty is at 1.63 or more (WGLC 1.47).
- For the reservoir again, moved only within the band 100 to 200 km from the sea, where it lies, since lightning changes so much with the distance from the sea. They fit in only 45 different places there. One in forty is at 1.22 or more (WGLC 1.16).
- For Paramaribo: the city test on 1,000 random points in Suriname. One in twenty at 1.78 or more, one in twenty at 0.55 or less (WGLC: 1.64 and 0.56).
- For Paramaribo against the coast band: 1,000 random points in the coast band. One in twenty at 2.08 or more, one in twenty at 0.34 or less (WGLC: 1.89 and 0.35). Few coast cells lie around each point, so this spread is wide.

| Place | Control | FLASHMAP | Random as far, same side | WGLC | Random as far, same side |
|---|---|---|---|---|---|
| Brokopondo reservoir | moved anywhere in Suriname | 1.25 | 131 of 1000 | 1.33 | 80 of 1000 |
| Brokopondo reservoir | moved within its band (45 places) | 1.25 | 0 of 1000 | 1.33 | 0 of 1000 |
| Paramaribo | random points in Suriname | 1.11 | 281 of 1000 | 1.24 | 182 of 1000 |
| Paramaribo, against the coast band | random points in the coast band | 1.08 | 423 of 1000 | 1.11 | 401 of 1000 |

There is no random control for a strip along the whole coast. For the coast, the check is that both networks find it, and in how many of the seven years.

**Reading:**
- **The land within 100 km of the sea gets the most ground lightning, and it falls off steadily inland.** The band 50 to 100 km from the sea has 3.96 times the strokes per km² of the far inland, the coast band 3.30, 100 to 150 km 2.13, 150 to 200 km 1.64, 200 to 300 km 1.22. WGLC finds the same shape, almost the same figures: 3.57, 3.32, 2.15, 1.70, 1.33. All above 1 in every year but one.
- **Guyana found most lightning 50 to 150 km from the sea and a darker coast strip. Here only part of that shows.** The 50 to 100 km band is the brightest here too, but the 100 to 150 km band is already much darker (2.13 against 3.96). And the coast band is not darker than the land behind it over the whole country: it is at 1.12 (WGLC 1.20), and 1.71 in the cells wholly on land (WGLC 1.74). It depends on the side: west of 55.5 W the coast is brighter than the land behind it (1.48, WGLC 1.54), east of 55.5 W darker (0.64, WGLC 0.72), every year in both networks. The east part includes the dark corner at the mouth of the Marowijne (see `quality.md`). So a darker coast strip, as in Guyana, shows only in the east of Suriname.
- **The two networks peak in different months here too,** as in Guyana, and further apart: this grid in August, WGLC in November (`quality.md`).
- **Brokopondo is brighter than the land around it in both networks (1.25 and 1.33), but this is suggestive, not shown.** Against the whole country's moved copies, one in eight (FLASHMAP) and one in twelve (WGLC) does as much. Against moved copies in its own band, none of the 45 places does as much, in either network. But 45 places that overlap one another are a thin control, and the band is taken from cell centres. The land within 50 km of the reservoir is not brighter than the land further out (1.02, WGLC 1.04), so if there is a bright spot, it is on the reservoir's own cells. It is clearer against the darker land to the east (1.42, WGLC 1.51) than to the west (1.12, WGLC 1.19), and the year figures go from 0.82 to 1.64.
- **Paramaribo shows nothing.** It is at 1.11 against the land around it (281 random places in 1,000 as high; WGLC 1.24, 182) and 1.08 against the coast band (WGLC 1.11), which four in ten random coast points match. The busiest cell of the whole country (5.625 N 55.375 W, see `quality.md`) lies just south of the city, outside the 25 km circle; that is the bright row inland of the coast, not the city.

**What could mislead:**
- **This does not show why the coast and the land behind it differ, or why west and east differ.** Sea breeze, the shape of the coast, river mouths, the land's height or the swamps and savannahs of the coastal plain could all do it; the test cannot say. It shows only that both networks find it.
- **Coast cells still hold sea and river mouths.** Even "wholly on land" cells sit beside the sea, and the bands are measured from cell centres, so they are rough to about 15 km. Only 6 coast cells are wholly on land.
- **The reservoir is long and branched.** Only 4 cells have their centre on the water, and each still holds land and forest. Something about the place other than the water could explain the figure as well as the water: the reservoir lies where the bright land near the coast gives way to the darker interior, and its east side is darker than its west, so the land around it is not even. The dam at Afobaka, the hills around and the Suriname river valley are not tested.
- **The networks disagree on the season,** and seven years is short: one season can move a figure (Brokopondo was at 0.82 in 2023 and 1.64 in 2021).
- **Paramaribo has 2 cells,** which also hold countryside and river.

Lakes: Natural Earth, public domain, https://www.naturalearthdata.com . City centre: typed in by hand, to a hundredth of a degree. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
