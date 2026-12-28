# Guyana: what does lightning prefer?
The data is a count per day in cells of about 28 km by 28 km, so it cannot see a mast. It can see things 30 km wide or more. So the test asks three things: does the coast get a different amount of lightning from the land behind it, do the Rupununi savannahs in the south-west get a different amount from the forest around them, and do the towns, Georgetown above all, stand out from the land around them?

**Method.** `test.py` does all of it, on ground strokes 2019-2025, and runs every row in the second network, WGLC (WWLLN), on the same cells and years. 1.00 means no different. The range (95 %) comes from resampling the seven years 2,000 times; it covers only the difference between years.
- **Coast, in bands.** A cell is sea if its centre is in no country. Guyana's cells are put in bands by the distance from their centre to the nearest sea cell's centre. Each band is compared with the far inland (Guyana's cells 300 km or more from the sea). Then the coast band (under 50 km) is compared with the land just behind it (50 to 150 km): all of it, only the cells whose four corners are on land, and split at 58.5 W, near the Essequibo's mouth, each side against the land behind it on the same side.
- **Savannah.** There is no map of savannah in the data used here, so the Rupununi savannahs are two rough boxes typed in by hand and cut by Guyana's border: 3.35 to 4.25 N and 1.9 to 2.85 N, both west of 59.0 W, leaving out the forested Kanuku Mountains between them. 22 cells, 16,974 km². They are compared with Guyana's other cells within 100 km, which are mostly forest. The land across the border in Brazil is savannah too, so it is not used.
- **Towns.** The cells whose centre is within 25 km of the town centre, against the land cells 50 to 150 km away (Guyana or a neighbour, never sea). Georgetown and New Amsterdam are on the coast, so they are also compared with coast-band cells 50 to 200 km along the coast. Linden is in the brightest band, so it is also compared with that band (50 to 150 km from the sea), 50 to 200 km away.

FLASHMAP:

FLASHMAP, ground strokes 2019-2025
| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Band 0 to 50 km from the sea, against 300 km or more | 22 | 3.14 | 97 | 2.13 | 1.47 | 1.20-1.81 | 6 of 7 |
| Band 50 to 100 km from the sea, against 300 km or more | 35 | 4.63 | 97 | 2.13 | 2.17 | 1.81-2.68 | 7 of 7 |
| Band 100 to 150 km from the sea, against 300 km or more | 31 | 4.16 | 97 | 2.13 | 1.95 | 1.60-2.47 | 7 of 7 |
| Band 150 to 200 km from the sea, against 300 km or more | 25 | 3.40 | 97 | 2.13 | 1.60 | 1.39-1.89 | 7 of 7 |
| Band 200 to 300 km from the sea, against 300 km or more | 65 | 2.32 | 97 | 2.13 | 1.09 | 0.95-1.29 | 4 of 7 |
| Coast band (under 50 km) against 50 to 150 km | 22 | 3.14 | 66 | 4.41 | 0.71 | 0.64-0.78 | 0 of 7 |
| Coast band, cells wholly on land, against 50 to 150 km | 11 | 3.36 | 66 | 4.41 | 0.76 | 0.66-0.88 | 0 of 7 |
| Coast band west of 58.5 W against 50 to 150 km west of 58.5 W | 13 | 2.90 | 44 | 4.08 | 0.71 | 0.64-0.80 | 0 of 7 |
| Coast band east of 58.5 W against 50 to 150 km east of 58.5 W | 9 | 3.49 | 22 | 5.06 | 0.69 | 0.59-0.80 | 0 of 7 |
| Rupununi savannah boxes, against Guyana within 100 km | 22 | 1.95 | 64 | 1.97 | 0.99 | 0.83-1.15 | 3 of 7 |
| Georgetown | 1 | 3.06 | 46 | 4.33 | 0.71 | 0.57-0.87 | 1 of 7 |
| New Amsterdam | 3 | 2.04 | 42 | 5.07 | 0.40 | 0.32-0.51 | 0 of 7 |
| Linden | 4 | 6.32 | 64 | 4.05 | 1.56 | 1.45-1.68 | 7 of 7 |
| Georgetown, against the coast band 50 to 200 km away | 1 | 3.06 | 16 | 2.94 | 1.04 | 0.87-1.26 | 4 of 7 |
| New Amsterdam, against the coast band 50 to 200 km away | 3 | 2.04 | 9 | 3.96 | 0.52 | 0.41-0.63 | 0 of 7 |
| Linden, against the band 50 to 150 km from the sea, 50 to 200 km away | 4 | 6.32 | 40 | 4.17 | 1.52 | 1.42-1.60 | 7 of 7 |

WGLC (WWLLN network), same cells and years:

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Band 0 to 50 km from the sea, against 300 km or more | 22 | 0.88 | 97 | 0.56 | 1.56 | 1.38-1.78 | 7 of 7 |
| Band 50 to 100 km from the sea, against 300 km or more | 35 | 1.09 | 97 | 0.56 | 1.93 | 1.70-2.29 | 7 of 7 |
| Band 100 to 150 km from the sea, against 300 km or more | 31 | 0.98 | 97 | 0.56 | 1.75 | 1.46-2.15 | 7 of 7 |
| Band 150 to 200 km from the sea, against 300 km or more | 25 | 0.91 | 97 | 0.56 | 1.62 | 1.44-1.90 | 7 of 7 |
| Band 200 to 300 km from the sea, against 300 km or more | 65 | 0.61 | 97 | 0.56 | 1.09 | 0.98-1.28 | 4 of 7 |
| Coast band (under 50 km) against 50 to 150 km | 22 | 0.88 | 66 | 1.04 | 0.85 | 0.75-0.94 | 1 of 7 |
| Coast band, cells wholly on land, against 50 to 150 km | 11 | 0.90 | 66 | 1.04 | 0.87 | 0.76-0.98 | 2 of 7 |
| Coast band west of 58.5 W against 50 to 150 km west of 58.5 W | 13 | 0.84 | 44 | 0.99 | 0.85 | 0.78-0.93 | 1 of 7 |
| Coast band east of 58.5 W against 50 to 150 km east of 58.5 W | 9 | 0.93 | 22 | 1.14 | 0.82 | 0.65-0.97 | 2 of 7 |
| Rupununi savannah boxes, against Guyana within 100 km | 22 | 0.52 | 64 | 0.52 | 0.99 | 0.85-1.11 | 3 of 7 |
| Georgetown | 1 | 0.98 | 46 | 1.04 | 0.94 | 0.67-1.19 | 2 of 7 |
| New Amsterdam | 3 | 0.58 | 42 | 1.19 | 0.49 | 0.39-0.60 | 0 of 7 |
| Linden | 4 | 1.41 | 64 | 1.00 | 1.41 | 1.31-1.55 | 7 of 7 |
| Georgetown, against the coast band 50 to 200 km away | 1 | 0.98 | 16 | 0.82 | 1.19 | 0.91-1.41 | 3 of 7 |
| New Amsterdam, against the coast band 50 to 200 km away | 3 | 0.58 | 9 | 1.09 | 0.54 | 0.45-0.61 | 0 of 7 |
| Linden, against the band 50 to 150 km from the sea, 50 to 200 km away | 4 | 1.41 | 40 | 0.98 | 1.44 | 1.33-1.61 | 7 of 7 |


**The controls, and they decide the reading.** A place can differ from what is around it with no savannah or town there at all.
- For the savannah: 1,000 round patches of Guyana as large as the savannah (radius 74 km), centred on points drawn evenly over Guyana, each against Guyana within 100 km. One in twenty is at 1.35 or more, one in twenty at 0.68 or less (WGLC: 1.30 and 0.73).
- For the towns: the town test on 1,000 random points in Guyana. One in twenty at 1.50 or more, one in twenty at 0.46 or less (WGLC: 1.44 and 0.51).
- For the coast towns against the coast band: 1,000 random points in the coast band. The middle one is at 0.81; one in twenty at 3.11 or more, one in twenty at 0.39 or less (WGLC: 0.79, 2.64 and 0.50). Few coast cells lie around each point, so this spread is wide.
- For Linden against its band: 1,000 random points in the band 50 to 150 km from the sea. One in twenty at 1.65 or more (WGLC 1.55).

| Place | FLASHMAP | Random as far, same side | WGLC | Random as far, same side |
|---|---|---|---|---|
| Rupununi savannah boxes | 0.99 | 533 of 1000 | 0.99 | 527 of 1000 |
| Georgetown | 0.71 | 201 of 1000 | 0.94 | 456 of 1000 |
| New Amsterdam | 0.40 | 35 of 1000 | 0.49 | 43 of 1000 |
| Linden | 1.56 | 40 of 1000 | 1.41 | 60 of 1000 |
| Georgetown, against the coast band | 1.04 | 321 of 1000 | 1.19 | 222 of 1000 |
| New Amsterdam, against the coast band | 0.52 | 198 of 1000 | 0.54 | 94 of 1000 |
| Linden, against its band | 1.52 | 83 of 1000 | 1.44 | 93 of 1000 |

There is no random control for a strip along the whole coast. For the coast, the check is that both networks find it, and in how many of the seven years.

**Reading:**
- **The land 50 to 150 km from the sea gets the most ground lightning, and the coast less than the land just behind it.** The band 50 to 100 km from the sea has 2.17 times the strokes per km² of the far inland, 100 to 150 km 1.95, 150 to 200 km 1.60; 200 to 300 km is at 1.09, about the same as the far inland. The coast band itself is at 1.47. Against the land just behind it, the coast band is at 0.71, below 1 in all seven years; 0.76 in cells wholly on land; 0.71 west of 58.5 W and 0.69 east of it. WGLC finds the same shape: 1.93, 1.75, 1.62, 1.09 and 1.56 for the bands, 0.85 for the coast against the land behind it (0.87 in cells wholly on land), but less strongly, and below 1 in five or six of the seven years, not all.
- **The Rupununi savannahs show nothing.** 0.99 in both networks; half the random patches are as far from 1. The whole south of Guyana is darker than the north, savannah and forest alike.
- **Georgetown shows nothing.** It is at 0.71 against the land around it (201 random places in 1,000 as low; WGLC 0.94), and at 1.04 against the coast band (WGLC 1.19), which many random coast points match. Only one cell has its centre within 25 km of the city centre.
- **New Amsterdam is low (0.40, and 0.49 in WGLC; only 35 and 43 random places in 1,000 are as low), but that is mostly the coast.** Against the coast band it is 0.52 (0.54 in WGLC), and one random coast point in five (one in eleven in WGLC) is as low. Not shown as a town effect.
- **Linden is bright, in both networks and every year (1.56 and 1.41), and its cells hold some of the busiest in Guyana** (6.1 N 58.4 W, see `quality.md`). Against its own bright band it is still at 1.52 (WGLC 1.44), but one random point of that band in twelve (one in eleven in WGLC) does as much. So Linden is near the top of a band that is bright anyway; this is suggestive at most, not shown.

**What could mislead:**
- **This does not show why the coast and the land behind it differ.** Sea breeze, rivers, the land's height or something else could do it; the test cannot say. It shows only that both networks find it, FLASHMAP more strongly.
- **Coast cells still hold sea and river mouths.** Even "wholly on land" cells sit beside the sea, and the bands are measured from cell centres, so they are rough to about 15 km.
- **The savannah boxes are rough.** They were typed in by hand to cover the north and south Rupununi as they appear on common maps, not drawn from a land-cover map. They hold some forest, gallery forest along rivers and hills, and the forest around holds some savannah. A sharper outline could give another answer.
- **The dark patch south-west of Kaieteur (see `quality.md`) lies just north of the north savannah box,** inside the "around". It pulls the around down a little.
- **Towns are one to four cells,** which also hold countryside and, for the coast towns, sea. Georgetown has one cell. Linden lies on the Demerara river in the bright band; something about the place other than the town, such as the river valley or the land's shape, could explain its figure as well as anything about the town. Bauxite mining around Linden is not tested.
- **Seven years,** and the networks disagree on the season (see `quality.md`).

Lakes: Natural Earth, public domain, https://www.naturalearthdata.com (none in Guyana; two outside it are taken out of the land). Town centres: typed in by hand, to a hundredth of a degree. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
