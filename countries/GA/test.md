# Gabon: what does lightning prefer?
The data is a count per day in cells of about 28 km (27.8 km north-south and 27.7 to 27.8 km east-west, as Gabon lies across the equator), so it cannot see a mast. It can see things 30 km wide or more. So the test asks three things: does the coast get a different amount of lightning from the land further in; does the sea just off the coast get a different amount from the land on the coast; and do the biggest towns, Libreville, Port-Gentil, Franceville and Oyem, get a different amount from the land around them? Natural Earth's lakes (1:10 million) hold one lake in Gabon, Lac Onangué, but no cell has its centre on it, so it could not be tested.

**Method:** a sea cell is one whose centre is inside no country's border; sea is never land. For the coast, take the Gabonese land cells whose centre is within 50 km of a sea cell's centre and compare strokes per km² with the Gabonese land further in, for the whole coast and north and south of 1 S; then bands by distance from the sea, each against the land more than 300 km from the sea and against the band 200-300 km. A coast cell can be partly sea, so the coast is also tested with only the cells whose four corners are on land. For the sea, take the sea cells whose nearest land cell is in Gabon, in bands 0-50, 50-100 and 100-200 km from that land, and compare each with the Gabonese coast (land within 50 km of the sea). For a town, take the cells whose centre is within 25 km of the town centre and compare with the land cells 50 to 150 km away; that land may be in a neighbouring country but is never sea. 1.00 means no different. The range (95 %) comes from resampling the seven years 2,000 times. `test.py` does all of it, on ground strokes 2019-2025, and then the same on WGLC (WWLLN network), a second network.

**No region was outlined by hand.** The coast and the sea are worked out from the project's borders. The split at 1 S (between the Libreville coast and the Port-Gentil coast) and the south-east used for one control (south of 0.5 S, east of 12.5 E, around Franceville) are straight lines I chose by hand, on whole or half degrees.

## The coast and the sea

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the cells around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Coast, land within 50 km of the sea**, against all land further in | 33 | 10.853 | 306 | 14.241 | **0.762** | 0.730-0.806 | 0 of 7 |
| North of 1 S: coast, against all land further in north of 1 S | 13 | 13.897 | 191 | 12.185 | 1.140 | 1.080-1.207 | 7 of 7 |
| South of 1 S: coast, against all land further in south of 1 S | 20 | 8.872 | 115 | 17.657 | 0.502 | 0.473-0.540 | 0 of 7 |
| Coast, cells wholly on land, against all land further in | 16 | 12.139 | 306 | 14.241 | 0.852 | 0.828-0.884 | 0 of 7 |
| Band 0-50 km from the sea, against land more than 300 km in | 33 | 10.853 | 126 | 17.086 | 0.635 | 0.606-0.684 | 0 of 7 |
| Band 50-100 km, against land more than 300 km in | 37 | 11.237 | 126 | 17.086 | 0.658 | 0.638-0.681 | 0 of 7 |
| Band 100-200 km, against land more than 300 km in | 74 | 12.499 | 126 | 17.086 | 0.732 | 0.702-0.764 | 0 of 7 |
| Band 200-300 km, against land more than 300 km in | 69 | 12.524 | 126 | 17.086 | 0.733 | 0.708-0.760 | 0 of 7 |
| **Band 0-50 km, against the band 200-300 km** | 33 | 10.853 | 69 | 12.524 | **0.867** | 0.834-0.905 | 0 of 7 |
| Band 50-100 km, against the band 200-300 km | 37 | 11.237 | 69 | 12.524 | 0.897 | 0.877-0.921 | 0 of 7 |
| Band 100-200 km, against the band 200-300 km | 74 | 12.499 | 69 | 12.524 | 0.998 | 0.973-1.027 | 3 of 7 |
| **Sea 0-50 km off the coast**, against the coast | 34 | 10.784 | 33 | 10.853 | **0.994** | 0.942-1.043 | 2 of 7 |
| Sea 50-100 km off, against the coast | 45 | 11.213 | 33 | 10.853 | 1.033 | 0.940-1.126 | 5 of 7 |
| Sea 100-200 km off, against the coast | 89 | 7.858 | 33 | 10.853 | 0.724 | 0.649-0.796 | 0 of 7 |

The same in WGLC:

| Place (WGLC) | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the cells around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Coast, land within 50 km of the sea**, against all land further in | 33 | 1.722 | 306 | 1.492 | **1.154** | 1.064-1.242 | 6 of 7 |
| North of 1 S: coast, against all land further in north of 1 S | 13 | 2.335 | 191 | 1.301 | 1.795 | 1.642-1.945 | 7 of 7 |
| South of 1 S: coast, against all land further in south of 1 S | 20 | 1.323 | 115 | 1.809 | 0.732 | 0.668-0.798 | 0 of 7 |
| Coast, cells wholly on land, against all land further in | 16 | 1.805 | 306 | 1.492 | 1.210 | 1.120-1.293 | 6 of 7 |
| Band 0-50 km from the sea, against land more than 300 km in | 33 | 1.722 | 126 | 1.695 | 1.016 | 0.930-1.114 | 4 of 7 |
| Band 50-100 km, against land more than 300 km in | 37 | 1.542 | 126 | 1.695 | 0.910 | 0.852-0.982 | 2 of 7 |
| Band 100-200 km, against land more than 300 km in | 74 | 1.365 | 126 | 1.695 | 0.805 | 0.753-0.853 | 0 of 7 |
| Band 200-300 km, against land more than 300 km in | 69 | 1.230 | 126 | 1.695 | 0.725 | 0.698-0.750 | 0 of 7 |
| **Band 0-50 km, against the band 200-300 km** | 33 | 1.722 | 69 | 1.230 | **1.400** | 1.287-1.520 | 7 of 7 |
| Band 50-100 km, against the band 200-300 km | 37 | 1.542 | 69 | 1.230 | 1.254 | 1.174-1.339 | 7 of 7 |
| Band 100-200 km, against the band 200-300 km | 74 | 1.365 | 69 | 1.230 | 1.110 | 1.067-1.147 | 7 of 7 |
| **Sea 0-50 km off the coast**, against the coast | 34 | 2.104 | 33 | 1.722 | **1.222** | 1.158-1.287 | 7 of 7 |
| Sea 50-100 km off, against the coast | 45 | 2.381 | 33 | 1.722 | 1.383 | 1.262-1.517 | 7 of 7 |
| Sea 100-200 km off, against the coast | 89 | 1.693 | 33 | 1.722 | 0.983 | 0.862-1.104 | 4 of 7 |

WGLC as a share of this grid, seven years: 0.099 on land more than 300 km in, 0.098 at 200-300 km, 0.159 on the coast (land within 50 km of the sea), 0.195 on the sea 0-50 km off, 0.212 at 50-100 km and 0.215 at 100-200 km.

**The control for the step from land to sea: made-up coasts.** At 1,000 random points of the real coast (in sea cells within 50 km of Gabon), the sea cells within 50 km of the point were compared with the land cells within 50 km. At 1,000 random places in Gabon more than 100 km from the sea, a straight line at a random angle was drawn through the place as a made-up coast, and the cells within 50 km on one side were compared with those on the other side. This shows how big a step any 50 km line inland gives by chance.

| Sea over land, 50 km either side | Network | 2.5 % | 5 % | 25 % | 50 % | 75 % | 95 % | 97.5 % | Points with sea brighter |
|---|---|---|---|---|---|---|---|---|---|
| Real coast | FLASHMAP | 0.77 | 0.80 | 0.99 | 1.09 | 1.28 | 1.57 | 1.67 | 730 of 1000 |
| Made-up coast inland (one side over the other) | FLASHMAP | 0.79 | 0.82 | 0.92 | 1.00 | 1.08 | 1.23 | 1.28 | - |
| Real coast | WGLC | 0.92 | 0.95 | 1.10 | 1.32 | 1.63 | 1.97 | 2.07 | 907 of 1000 |
| Made-up coast inland (one side over the other) | WGLC | 0.75 | 0.80 | 0.92 | 1.00 | 1.09 | 1.27 | 1.30 | - |

In this grid, 480 of the 1,000 made-up coasts are as far from 1 (on either side) as the middle real coast point (1.09). In WGLC only 49 of 1,000 are as far from 1 as its middle real point (1.32).

## Towns

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Libreville (9 km from the sea) | 1 | 14.524 | 44 | 11.331 | 1.282 | 1.110-1.456 | 6 of 7 |
| Port-Gentil (15 km from the sea) | 1 | 9.598 | 23 | 10.311 | 0.931 | 0.777-1.083 | 3 of 7 |
| Franceville (374 km from the sea) | 2 | 23.734 | 84 | 22.201 | 1.069 | 1.028-1.114 | 6 of 7 |
| Oyem (217 km from the sea) | 2 | 9.423 | 84 | 9.412 | 1.001 | 0.862-1.131 | 3 of 7 |

The same in WGLC:

| Place (WGLC) | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Libreville | 1 | 2.071 | 44 | 1.670 | 1.240 | 1.091-1.362 | 5 of 7 |
| Port-Gentil | 1 | 1.995 | 23 | 1.738 | 1.148 | 0.989-1.338 | 4 of 7 |
| Franceville | 2 | 2.641 | 84 | 2.085 | 1.267 | 1.198-1.333 | 7 of 7 |
| Oyem | 2 | 0.761 | 84 | 0.900 | 0.845 | 0.714-0.979 | 2 of 7 |

(Distance from the sea: from the town centre to the nearest sea cell centre.)

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from the land around it with no town there at all, and near the sea much more so. So the town test was run on sets of 1,000 random places, drawn evenly by area, in both networks: anywhere in Gabon; for each town, at about the same distance from the sea (within 50 km of the town's); for Franceville also in the south-east; and near the sea and far from it.

| Random places | Network | 2.5 % | 5 % | 25 % | 50 % | 75 % | 95 % | 97.5 % |
|---|---|---|---|---|---|---|---|---|
| Anywhere in Gabon | FLASHMAP | 0.66 | 0.71 | 0.86 | 0.97 | 1.10 | 1.27 | 1.32 |
| Anywhere in Gabon | WGLC | 0.66 | 0.72 | 0.87 | 0.98 | 1.10 | 1.32 | 1.40 |
| 0-59 km from the sea (for Libreville) | FLASHMAP | 0.54 | 0.57 | 0.71 | 0.86 | 1.10 | 1.66 | 1.79 |
| 0-59 km from the sea (for Libreville) | WGLC | 0.54 | 0.58 | 0.82 | 1.00 | 1.28 | 1.89 | 2.16 |
| 0-65 km from the sea (for Port-Gentil) | FLASHMAP | 0.54 | 0.58 | 0.71 | 0.85 | 1.10 | 1.67 | 1.80 |
| 0-65 km from the sea (for Port-Gentil) | WGLC | 0.55 | 0.58 | 0.80 | 1.00 | 1.28 | 1.99 | 2.24 |
| 324-424 km from the sea (for Franceville) | FLASHMAP | 0.79 | 0.83 | 0.91 | 0.98 | 1.09 | 1.23 | 1.31 |
| 324-424 km from the sea (for Franceville) | WGLC | 0.78 | 0.83 | 0.93 | 1.03 | 1.13 | 1.31 | 1.33 |
| The south-east, south of 0.5 S, east of 12.5 E (for Franceville) | FLASHMAP | 0.83 | 0.84 | 0.97 | 1.06 | 1.14 | 1.31 | 1.33 |
| The south-east, south of 0.5 S, east of 12.5 E (for Franceville) | WGLC | 0.82 | 0.84 | 0.95 | 1.09 | 1.21 | 1.34 | 1.35 |
| 167-267 km from the sea (for Oyem) | FLASHMAP | 0.80 | 0.81 | 0.89 | 0.99 | 1.12 | 1.33 | 1.41 |
| 167-267 km from the sea (for Oyem) | WGLC | 0.75 | 0.76 | 0.84 | 0.91 | 1.03 | 1.29 | 1.35 |
| Within 50 km of the sea | FLASHMAP | 0.54 | 0.56 | 0.71 | 0.86 | 1.10 | 1.72 | 1.85 |
| Within 50 km of the sea | WGLC | 0.54 | 0.58 | 0.82 | 1.00 | 1.28 | 2.01 | 2.25 |
| More than 300 km from the sea | FLASHMAP | 0.79 | 0.84 | 0.92 | 1.01 | 1.10 | 1.22 | 1.31 |
| More than 300 km from the sea | WGLC | 0.83 | 0.86 | 0.95 | 1.04 | 1.14 | 1.30 | 1.33 |

| Place | FLASHMAP | Random places as far from 1, same side: anywhere / same distance from the sea / south-east | WGLC | Random places as far from 1, same side: anywhere / same distance from the sea / south-east |
|---|---|---|---|---|
| Libreville | 1.28 | 40 / 151 / - of 1000 | 1.24 | 85 / 266 / - of 1000 |
| Port-Gentil | 0.93 | 409 / 619 / - of 1000 | 1.15 | 200 / 348 / - of 1000 |
| Franceville | 1.07 | 292 / 303 / 464 of 1000 | 1.27 | 68 / 86 / 143 of 1000 |
| Oyem | 1.00 | 421 / 485 / - of 1000 | 0.85 | 208 / 287 / - of 1000 |

**Reading:**
- **Whether the coast is darker than the inland depends on the network.** In this grid the first 50 km from the sea have 0.76 times the strokes of the land further in, below 1 in every year; 0.85 on cells wholly on land; 0.87 against the band 200-300 km. In WGLC the same coast has 1.15 times the land further in, 1.21 on cells wholly on land and 1.40 against the band 200-300 km. Random places by the sea agree with each network: their middle is 0.86 here and 1.00 in WGLC, against 1.01 and 1.04 for random places far from the sea. `quality.md` shows why: WGLC's share of this grid is 0.159 on the coast and about 0.099 inland. Which network is right cannot be told from here, so this shows nothing that can be relied on about the coast as a whole.
- **What both networks agree on:** the coast north of 1 S (Libreville, the Estuaire) is brighter than the land behind it (1.14 here, 1.80 in WGLC, every year in both), and the coast south of 1 S (Port-Gentil, the lagoons, Mayumba) is darker than the land behind it (0.50 here, 0.73 in WGLC, no year above 1 in either). And both find the far inland, more than 300 km from the sea, the brightest: that is the south-east around Franceville (see `quality.md`).
- **The sea just offshore: again the networks differ.** In this grid the sea 0-50 km off has the same as the coast (0.99) and 50-100 km off about the same (1.03); only 100-200 km off is it darker (0.72). The made-up coasts show that a step of the size seen at the real coast is common anywhere inland: 480 of 1,000 random lines do as much. So this grid shows nothing at the edge of the land. WGLC finds the sea brighter than the coast (1.22 and 1.38 in the first two bands, every year), and only 49 of 1,000 made-up coasts give a step as large as its typical one; 907 of the 1,000 real coast points have the sea brighter. WGLC's share of this grid keeps rising from the land to the sea (0.159 on the coast, 0.195 to 0.215 at sea). So whatever makes the two networks differ near the coast is stronger still over the sea.
- **No town shows anything of its own.** Libreville (1.28 here, 1.24 in WGLC) looks high against all of Gabon: only 40 and 85 of 1,000 random places are as high. But random places at the same distance from the sea do as much 151 and 266 times in 1,000: that is the bright north coast, not shown to be the town. Franceville is at 1.07 here, well inside the spread (464 of 1,000 random places in the south-east are as high); WGLC has it at 1.27, which 86 of 1,000 random places at its distance from the sea and 143 of 1,000 in the south-east reach, so not shown either. Port-Gentil (0.93, 1.15) and Oyem (1.00, 0.85) show nothing.

**What could mislead:**
- **The two networks disagree near the sea, and this test cannot say which is right.** One possible reason, not tested here: if WWLLN catches strong strokes more easily than weak ones, and strokes near and over the sea are stronger on average, WGLC would catch a larger part of them there. The FLASHMAP file holds mean peak currents per cell, which could test this; that was not done.
- **This does not show why the north coast is bright and the south coast dark.** Rain, winds from the sea, the land's height, the lagoons and the forest could all play a part; none was tested.
- **The land more than 300 km in is mostly the bright south-east**, so the bands against it mix distance from the sea with whatever makes the south-east bright. The bands against the band 200-300 km avoid that.
- **Part-sea cells.** A coast cell can be partly sea. With only the cells wholly on land the coast changes little (0.85 against 0.76 here, 1.21 against 1.15 in WGLC). One sea cell lies mostly inside land: the Gabon estuary by Libreville (0.6 N 9.6 E); it counts as sea.
- **Libreville and Port-Gentil each have only one cell** whose centre is within 25 km of the town centre and on land, and much of their ring is sea or across the border (Equatorial Guinea north of Libreville). Franceville's ring reaches into the Republic of the Congo.
- **Lac Onangué**, the only Natural Earth lake in Gabon, is smaller than a cell, so no cell has its centre on it and it was not tested. Nor were the lagoons: they are narrower than a cell, so none of them makes a sea cell of its own.
- **Seven years,** and one network for the map. The end of 2025 looks short in the source (see `quality.md`); it holds 1.9 % of the strokes, too little to change these readings.

Borders and sea: the project's borders (Natural Earth); a sea cell is one whose centre is inside no country. Lakes: Natural Earth, public domain, https://www.naturalearthdata.com . Town centres: typed in by hand, to a hundredth of a degree. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
