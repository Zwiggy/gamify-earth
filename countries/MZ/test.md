# Mozambique: what does lightning prefer?
The data is a count per day in cells of about 28 km north-south and 25 to 27 km east-west (24.8 km in the far south, 27.3 km in the far north), so it cannot see a mast. It can see things 30 km wide or more. So the test asks three things: does the coast get a different amount of lightning from the land further in, do the two big waters (Lake Malawi, or Niassa, and the Cahora Bassa reservoir) get a different amount from the land around them, and do the biggest cities?

**Method:** for the coast, take Mozambique's land cells whose centre is within 50 km of a sea cell and compare strokes per km² with its land cells further in, in three bands: the north (north of 16 S), the centre (16 S to 21 S) and the south (south of 21 S). A coast cell can be partly sea, so the coast is also tested with only the cells whose four corners are on land. For a water, take the cells whose centre is on it and compare with the land cells within 100 km; Lake Malawi is taken whole, with its Malawian and Tanzanian parts. For a city, take the cells whose centre is within 25 km of the city centre and compare with the land cells 50 to 150 km away. 1.00 means no different. Land is any cell whose centre is in Mozambique, a neighbour or Botswana and not on a lake; sea cells are never land. The range (95 %) comes from resampling the seven years 2,000 times. Everything is run in both networks: FLASHMAP (the map) and WGLC (WWLLN network). `test.py` does all of it, on strokes 2019-2025.

**FLASHMAP, ground strokes**

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Coast, north (land within 50 km of the sea) | 26 | 4.90 | 464 | 5.55 | 0.88 | 0.73-1.03 | 1 of 7 |
| Coast, north, cells wholly on land | 17 | 5.09 | 464 | 5.55 | 0.92 | 0.78-1.04 | 2 of 7 |
| Control: band 50-100 km from the sea, north | 45 | 6.12 | 419 | 5.49 | 1.11 | 0.93-1.35 | 5 of 7 |
| Coast, north, against the band 50-100 km only | 26 | 4.90 | 45 | 6.12 | 0.80 | 0.73-0.89 | 0 of 7 |
| Coast, centre (land within 50 km of the sea) | 42 | 6.06 | 272 | 6.65 | 0.91 | 0.75-1.07 | 2 of 7 |
| Coast, centre, cells wholly on land | 16 | 6.64 | 272 | 6.65 | 1.00 | 0.88-1.12 | 4 of 7 |
| Control: band 50-100 km from the sea, centre | 67 | 7.73 | 205 | 6.29 | 1.23 | 1.10-1.34 | 6 of 7 |
| Coast, centre, against the band 50-100 km only | 42 | 6.06 | 67 | 7.73 | 0.78 | 0.68-0.91 | 1 of 7 |
| Coast, south (land within 50 km of the sea) | 39 | 4.90 | 215 | 4.04 | 1.21 | 1.06-1.37 | 6 of 7 |
| Coast, south, cells wholly on land | 19 | 4.87 | 215 | 4.04 | 1.21 | 1.08-1.34 | 6 of 7 |
| Control: band 50-100 km from the sea, south | 64 | 5.48 | 151 | 3.43 | 1.60 | 1.39-1.78 | 7 of 7 |
| Coast, south, against the band 50-100 km only | 39 | 4.90 | 64 | 5.48 | 0.89 | 0.80-0.99 | 2 of 7 |
| **Coast, whole country** (land within 50 km of the sea) | 107 | 5.36 | 951 | 5.53 | **0.97** | 0.88-1.05 | 3 of 7 |
| Coast, whole country, cells wholly on land | 52 | 5.49 | 951 | 5.53 | 0.99 | 0.93-1.06 | 4 of 7 |
| Control: band 50-100 km from the sea, whole country | 176 | 6.51 | 775 | 5.32 | 1.22 | 1.14-1.32 | 7 of 7 |
| Coast, whole country, against the band 50-100 km only | 107 | 5.36 | 176 | 6.51 | 0.82 | 0.76-0.89 | 1 of 7 |
| **Lake Malawi (Niassa)** | 40 | 10.49 | 179 | 5.26 | **1.99** | 1.80-2.18 | 7 of 7 |
| Cahora Bassa | 5 | 4.45 | 68 | 5.44 | 0.82 | 0.66-0.93 | 1 of 7 |
| Maputo and Matola | 4 | 8.80 | 66 | 9.90 | 0.89 | 0.68-1.12 | 3 of 7 |
| Beira | 2 | 7.25 | 56 | 6.90 | 1.05 | 0.51-1.73 | 3 of 7 |
| Nampula | 2 | 5.69 | 84 | 5.98 | 0.95 | 0.82-1.06 | 3 of 7 |
| Chimoio | 2 | 6.43 | 89 | 6.47 | 0.99 | 0.75-1.30 | 4 of 7 |
| Quelimane | 1 | 5.34 | 52 | 7.42 | 0.72 | 0.50-1.04 | 2 of 7 |
| Tete | 3 | 4.10 | 85 | 5.45 | 0.75 | 0.64-0.85 | 0 of 7 |
| All six cities together | 14 | 6.50 | 402 | 6.76 | 0.96 | 0.85-1.08 | 3 of 7 |

**WGLC, same cells and years**

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Coast, north (land within 50 km of the sea) | 26 | 0.50 | 464 | 0.48 | 1.04 | 0.83-1.24 | 3 of 7 |
| Coast, north, cells wholly on land | 17 | 0.50 | 464 | 0.48 | 1.04 | 0.85-1.21 | 4 of 7 |
| Control: band 50-100 km from the sea, north | 45 | 0.51 | 419 | 0.47 | 1.08 | 0.87-1.32 | 3 of 7 |
| Coast, north, against the band 50-100 km only | 26 | 0.50 | 45 | 0.51 | 0.97 | 0.90-1.04 | 4 of 7 |
| Coast, centre (land within 50 km of the sea) | 42 | 0.61 | 272 | 0.51 | 1.18 | 0.99-1.32 | 4 of 7 |
| Coast, centre, cells wholly on land | 16 | 0.64 | 272 | 0.51 | 1.24 | 1.02-1.46 | 4 of 7 |
| Control: band 50-100 km from the sea, centre | 67 | 0.61 | 205 | 0.48 | 1.27 | 1.11-1.46 | 6 of 7 |
| Coast, centre, against the band 50-100 km only | 42 | 0.61 | 67 | 0.61 | 0.99 | 0.89-1.07 | 2 of 7 |
| Coast, south (land within 50 km of the sea) | 39 | 0.29 | 215 | 0.29 | 1.01 | 0.92-1.14 | 3 of 7 |
| Coast, south, cells wholly on land | 19 | 0.31 | 215 | 0.29 | 1.06 | 0.96-1.18 | 4 of 7 |
| Control: band 50-100 km from the sea, south | 64 | 0.34 | 151 | 0.27 | 1.26 | 1.07-1.46 | 6 of 7 |
| Coast, south, against the band 50-100 km only | 39 | 0.29 | 64 | 0.34 | 0.87 | 0.78-0.95 | 2 of 7 |
| **Coast, whole country** (land within 50 km of the sea) | 107 | 0.47 | 951 | 0.45 | **1.05** | 0.94-1.12 | 4 of 7 |
| Coast, whole country, cells wholly on land | 52 | 0.47 | 951 | 0.45 | 1.06 | 0.95-1.15 | 4 of 7 |
| Control: band 50-100 km from the sea, whole country | 176 | 0.49 | 775 | 0.44 | 1.12 | 1.04-1.20 | 6 of 7 |
| Coast, whole country, against the band 50-100 km only | 107 | 0.47 | 176 | 0.49 | 0.96 | 0.89-1.02 | 2 of 7 |
| **Lake Malawi (Niassa)** | 40 | 1.13 | 179 | 0.43 | **2.66** | 2.45-2.94 | 7 of 7 |
| Cahora Bassa | 5 | 0.34 | 68 | 0.39 | 0.87 | 0.64-1.09 | 1 of 7 |
| Maputo and Matola | 4 | 0.39 | 66 | 0.42 | 0.92 | 0.66-1.20 | 3 of 7 |
| Beira | 2 | 0.70 | 56 | 0.56 | 1.24 | 0.77-1.71 | 3 of 7 |
| Nampula | 2 | 0.48 | 84 | 0.53 | 0.91 | 0.76-1.02 | 2 of 7 |
| Chimoio | 2 | 0.40 | 89 | 0.49 | 0.83 | 0.62-1.13 | 3 of 7 |
| Quelimane | 1 | 0.54 | 52 | 0.56 | 0.97 | 0.73-1.27 | 3 of 7 |
| Tete | 3 | 0.31 | 85 | 0.37 | 0.84 | 0.72-0.93 | 1 of 7 |
| All six cities together | 14 | 0.44 | 402 | 0.47 | 0.94 | 0.83-1.05 | 3 of 7 |

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from the land around it with nothing special there.
- For the cities, the city test was run on 1,000 random places in Mozambique (points drawn evenly over the country). The middle one is at 0.98 here and 1.01 in WGLC; one in twenty is at 1.34 or more (WGLC 1.41), one in twenty at 0.75 or less (WGLC 0.74).
- For each water, the water test was run on 1,000 random round patches of land with as many km² as the water, centred on random points in Mozambique. For Lake Malawi (radius 98 km) one patch in twenty is at 1.28 or more here and 1.27 or more in WGLC. For Cahora Bassa (radius 34 km) one in twenty is at 0.80 or less here, 0.78 or less in WGLC.
- For the coast, the control is the same test moved inland: the band 50 to 100 km from the sea against the land beyond 100 km.

| Place | FLASHMAP | Random as far, same side | WGLC | Random as far, same side |
|---|---|---|---|---|
| Lake Malawi (Niassa) | 1.99 | 0 of 1000 | 2.66 | 0 of 1000 |
| Cahora Bassa | 0.82 | 87 of 1000 | 0.87 | 173 of 1000 |
| Maputo and Matola | 0.89 | 267 of 1000 | 0.92 | 327 of 1000 |
| Beira | 1.05 | 352 of 1000 | 1.24 | 147 of 1000 |
| Nampula | 0.95 | 438 of 1000 | 0.91 | 295 of 1000 |
| Chimoio | 0.99 | 536 of 1000 | 0.83 | 158 of 1000 |
| Quelimane | 0.72 | 30 of 1000 | 0.97 | 432 of 1000 |
| Tete | 0.75 | 56 of 1000 | 0.84 | 179 of 1000 |
| All six cities together | 0.96 | 459 of 1000 | 0.94 | 358 of 1000 |

**Reading:**
- **Lake Malawi gets about twice the ground lightning of the land around it:** 1.99 times here and 2.66 in WGLC, in every one of the seven years, and no random patch of land does as much in either network. Of its 40 cells, 10 are inside Mozambique's border; they have 9.31 strokes per km² a year here (WGLC 1.04), against 5.52 (0.45) on Mozambique's land. The shores are brighter too: the land within 50 km of the lake has 1.10 times the land 50 to 150 km away on the Mozambican side and 1.16 on the Malawian and Tanzanian side (WGLC 1.24 and 1.32). No control was run for the shores, so they are only a description. This is what Lake Tanganyika showed in Zambia's test.
- **The coast shows nothing of its own.** The land within 50 km of the sea has about what the land further in has: 0.97 here, 1.05 in WGLC; 0.99 and 1.06 on cells wholly on land. Unlike Madagascar's coasts, it is not darker. But the control shows that this hides a slow change across the country: in both networks the band 50 to 100 km from the sea is brighter than the land beyond (1.22 here, 1.12 in WGLC), most of all in the south (1.60 and 1.26), where the inland of Gaza is the darkest part of the country. Right at the shore this grid finds less than in the band behind it (0.82, below 1 in six of seven years); WGLC finds almost no step (0.96), except in the south (0.87). So the two networks do not agree on a dip at the shore.
- **The north and the south differ.** In the north and the centre the coast is a little below the inland here (0.88 and 0.91) and a little above it in WGLC (1.04 and 1.18); in the south it is above the dark inland in this grid (1.21, six of seven years) and level in WGLC (1.01). In every band the control band 50 to 100 km from the sea is above the land beyond it in both networks (here 1.11, 1.23 and 1.60; WGLC 1.08, 1.27 and 1.26), so what the coast rows show is mostly how dark the far inland is, not the shore.
- **Cahora Bassa is a little darker than the land around it (0.82 here, 0.87 in WGLC), but not clearly.** It is below 1 in six of seven years, yet 87 random patches in 1,000 are as dark here and 173 in WGLC. Not shown.
- **No city stands out.** Tete (0.75, below 1 in all seven years) and Quelimane (0.72) are low here, but 56 and 30 random places in 1,000 are as low, and WGLC puts them at 0.84 and 0.97: the two networks do not agree. Maputo, Beira, Nampula and Chimoio are close to 1, and one random place in seven or more does as much in both networks.

**What could mislead:**
- **The lake test cannot say why the lake is bright.** The water itself, the high ground and steep shores around it, or networks seeing water and land differently could all play a part. Both networks find it, so it is not one network's doing; but both locate strokes from radio waves, which travel differently over water and land.
- **Lake Malawi's cells are big.** Only the cells whose centre is on the water count; cells by the shore hold land too.
- **Tete sits on low ground in the Zambezi valley, and Cahora Bassa lies upstream in the same valley.** The whole valley may be darker than the land around it; this test cannot tell. Neither result can be put on the town or the water.
- **Coastal cities.** Maputo, Beira and Quelimane sit on the shore; only the land cells near them count, one to four cells. The test compares them with land inland, so the coast and the city cannot be told apart. Maputo's land around also takes in Eswatini and South Africa, and the far south is the part of the country where the two networks disagree most (see `quality.md`).
- **Coast cells still hold some sea,** even "wholly on land" cells sit beside it, and the bands at 16 S and 21 S are lines drawn by hand.
- **The late 2025 shortfall and the rise of WGLC from 2022** (see `quality.md`) change both networks' totals, but each test compares places inside the same network and the same years, so they change little here.
- **Seven years,** and one network for the map.

Lakes and the reservoir: Natural Earth, public domain, https://www.naturalearthdata.com . City centres: typed in by hand, to a hundredth of a degree. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
