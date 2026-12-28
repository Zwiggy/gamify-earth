# Guatemala: what does lightning prefer?
The data is a count per day in cells of about 28 km north-south and 27 km east-west, so it cannot see a mast. It can see things 30 km wide or more. So the test asks: does the Pacific slope get more lightning than the highlands behind it and the Petén lowland in the north? Do Lake Izabal, the place of Lake Atitlán, Guatemala City and five other cities differ from the land around them?

**Method:** land is a cell whose centre is in Guatemala, Mexico, Belize, El Salvador or Honduras and not on a lake; sea is every other cell. Sea cells are never land. 1.00 means no different. The range (95 %) comes from resampling the seven years 2,000 times. Everything is run again in the second network, WGLC (WWLLN), on the same cells and years. `test.py` does all of it, on ground strokes 2019-2025.
- **The Pacific, drawn by hand:** sea cells south of 16.3 N, leaving out the corner east of 89.5 W and north of 15 N, which is the Gulf of Honduras on the Caribbean side. These are straight lines I chose. The Caribbean sea cell nearest to this Pacific, among those near Guatemala, is 283 km from it, so the line does not cut through the wrong sea.
- **Bands:** Guatemalan land cells by the distance of their centre from the nearest Pacific sea cell's centre.
- **Set before looking:** the Pacific side (Guatemalan land within 50 km of the Pacific, 13 cells) against the land 50 to 150 km away (44 cells).
- **Set after looking at the bands:** the bands showed the brightest land 0 to 100 km from the sea and the darkest 100 to 150 km, so I also compared the Pacific slope (land within 100 km, 37 cells) with the land 100 to 200 km away (the highlands and the Verapaces, 40 cells) and with the northern lowland (land 250 km or more away, 51 cells: all 45 cells north of 16 N, which is Petén, and six in northern Izabal at 15.6 to 15.9 N). A test set after seeing the data proves less than one set before.
- A coast cell can be partly sea, so the slope is tested again with only the cells whose four corners are inside Guatemala.
- **Lake Izabal** is in Natural Earth's lakes, but it is about 730 km², less than one cell, and no cell centre falls on it. So the lake cells are the two cells whose area is at least a quarter lake (15.4 N and 15.6 N, both 89.1 W), against the land cells within 100 km. These cells are mostly land, so this test is weak.
- **Lake Atitlán** is not in Natural Earth's lakes, so it cannot be tested as a water. Its place is tested like a city.
- **Cities:** the land cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away.

**Bands by distance from the Pacific** (strokes per km² a year):

| Distance from the Pacific | Cells | FLASHMAP | WGLC | WGLC share | FLASHMAP 2019, 2025 | WGLC 2019, 2025 |
|---|---|---|---|---|---|---|
| 0 to 50 km | 13 | 37.89 | 17.65 | 0.466 | 40.24, 31.08 | 15.32, 20.05 |
| 50 to 100 km | 24 | 29.00 | 12.43 | 0.429 | 30.90, 25.62 | 10.83, 13.60 |
| 100 to 150 km | 20 | 6.23 | 2.85 | 0.457 | 6.57, 3.23 | 2.16, 1.83 |
| 150 to 200 km | 20 | 10.62 | 5.22 | 0.491 | 10.89, 6.57 | 4.01, 4.46 |
| 200 to 250 km | 14 | 15.41 | 8.39 | 0.544 | 14.59, 10.04 | 6.54, 7.16 |
| 250 km or more | 51 | 15.75 | 7.05 | 0.448 | 15.17, 11.53 | 6.01, 6.60 |

Both networks draw the same profile: bright on the slope, a deep trough 100 to 150 km in, where the highlands are, then rising again towards Petén. WGLC's share is about the same in every band (0.429 to 0.544). FLASHMAP falls from 2019 to 2025 in every band; WGLC does not (see `quality.md`).

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the area around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Pacific side (within 50 km) against the land 50-150 km away (set before looking) | 13 | 37.89 | 44 | 18.66 | 2.03 | 1.80-2.27 | 7 of 7 |
| Pacific side, cells wholly on land, against the land 50-150 km away | 6 | 47.39 | 44 | 18.66 | 2.54 | 2.29-2.81 | 7 of 7 |
| **Pacific slope (within 100 km) against the land 100-200 km away** (set after looking) | 37 | 32.13 | 40 | 8.42 | **3.81** | 3.35-4.41 | 7 of 7 |
| Pacific slope, cells wholly on land, against the land 100-200 km away | 27 | 35.46 | 40 | 8.42 | 4.21 | 3.77-4.85 | 7 of 7 |
| **Pacific slope against the northern lowland** (250 km or more) | 37 | 32.13 | 51 | 15.75 | **2.04** | 1.73-2.37 | 7 of 7 |
| Northern lowland against the land 100-200 km from the Pacific | 51 | 15.75 | 40 | 8.42 | 1.87 | 1.63-2.16 | 7 of 7 |
| Guatemala City | 2 | 5.66 | 72 | 20.37 | 0.28 | 0.24-0.31 | 0 of 7 |
| Quetzaltenango | 2 | 9.88 | 61 | 20.84 | 0.47 | 0.42-0.54 | 0 of 7 |
| Escuintla | 3 | 61.87 | 54 | 17.74 | 3.49 | 3.28-3.74 | 7 of 7 |
| Cobán | 2 | 11.24 | 85 | 14.71 | 0.76 | 0.60-0.90 | 0 of 7 |
| Puerto Barrios | 1 | 15.35 | 68 | 13.22 | 1.16 | 0.93-1.39 | 6 of 7 |
| Flores | 2 | 17.77 | 86 | 13.97 | 1.27 | 1.09-1.48 | 6 of 7 |
| All six cities together | 12 | 24.21 | 219 | 15.94 | 1.52 | 1.44-1.60 | 7 of 7 |
| The place of Lake Atitlán | 3 | 30.50 | 61 | 17.20 | 1.77 | 1.61-1.91 | 7 of 7 |
| Lake Izabal (cells at least a quarter lake) | 2 | 16.31 | 46 | 14.26 | 1.14 | 1.02-1.26 | 5 of 7 |

**The same in WGLC:**

| Place (WGLC) | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the area around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Pacific side (within 50 km) against the land 50-150 km away | 13 | 17.65 | 44 | 8.08 | 2.18 | 1.98-2.40 | 7 of 7 |
| Pacific side, cells wholly on land | 6 | 21.22 | 44 | 8.08 | 2.63 | 2.38-2.90 | 7 of 7 |
| **Pacific slope against the land 100-200 km away** | 37 | 14.27 | 40 | 4.03 | **3.54** | 3.21-4.05 | 7 of 7 |
| Pacific slope, cells wholly on land | 27 | 15.37 | 40 | 4.03 | 3.81 | 3.47-4.37 | 7 of 7 |
| **Pacific slope against the northern lowland** | 37 | 14.27 | 51 | 7.05 | **2.02** | 1.74-2.31 | 7 of 7 |
| Northern lowland against the land 100-200 km away | 51 | 7.05 | 40 | 4.03 | 1.75 | 1.54-1.98 | 7 of 7 |
| Guatemala City | 2 | 2.43 | 72 | 9.58 | 0.25 | 0.21-0.30 | 0 of 7 |
| Quetzaltenango | 2 | 5.48 | 61 | 9.25 | 0.59 | 0.56-0.62 | 0 of 7 |
| Escuintla | 3 | 25.88 | 54 | 8.37 | 3.09 | 2.79-3.47 | 7 of 7 |
| Cobán | 2 | 5.06 | 85 | 7.18 | 0.71 | 0.56-0.86 | 1 of 7 |
| Puerto Barrios | 1 | 8.23 | 68 | 6.70 | 1.23 | 0.98-1.46 | 6 of 7 |
| Flores | 2 | 5.74 | 86 | 6.60 | 0.87 | 0.70-1.05 | 2 of 7 |
| All six cities together | 12 | 10.29 | 219 | 7.45 | 1.38 | 1.30-1.47 | 7 of 7 |
| The place of Lake Atitlán | 3 | 14.21 | 61 | 8.00 | 1.78 | 1.59-1.98 | 7 of 7 |
| Lake Izabal | 2 | 9.10 | 46 | 7.53 | 1.21 | 1.03-1.36 | 5 of 7 |

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from what is around it with nothing special there, and Guatemala changes fast: from 122.6 strokes per km² a year on the slope to 2.82 in the highlands (see `quality.md`).
- **Made-up Pacific coasts, for the bands.** The Pacific sea cells moved together by whole cells, every move of at least 100 km that leaves each set with five cells or more: 567 moves. The same band tests are measured from the moved sea; Guatemalan land under the moved sea is left out. This asks whether a coast-shaped band laid anywhere else over Guatemala gives as strong a contrast. The moves are not independent of each other (neighbouring moves give similar bands).
- **Round patches, a weaker control for the bands.** 1,000 round patches of Guatemalan land as large as the strip (radius 56 km for the 50 km strip, 94 km for the 100 km strip), centred on random places, each against the same comparison cells outside the patch. It is weak: a round patch is not the shape of a coast strip, and many patches fall on the slope itself.
- **1,000 random places in Guatemala** (points drawn evenly over the country), with the city test. The middle one is at 0.98; one in twenty is at 0.26 or less, one in twenty at 2.67 or more (WGLC: 0.96, 0.27 and 2.65).
- **Lake Izabal's own outline moved to 1,000 random places in Guatemala,** with the same quarter-lake rule and test. The middle one is at 0.92; one in twenty at 0.29 or less, one in twenty at 1.98 or more (WGLC: 0.90, 0.29 and 1.94).

| Place | Here | Controls as far from 1, same side | WGLC | The same in WGLC |
|---|---|---|---|---|
| Pacific side (50 km) against land 50-150 km, set before looking | 2.03 | 68 of 567 made-up coasts; 130 of 1000 patches | 2.18 | 57 of 567; 127 of 1000 |
| **Pacific slope (100 km) against land 100-200 km, set after looking** | 3.81 | **16 of 567** made-up coasts; 81 of 1000 patches | 3.54 | **15 of 567**; 80 of 1000 |
| **Pacific slope against the northern lowland** | 2.04 | **30 of 567** made-up coasts; 77 of 1000 patches | 2.02 | **35 of 567**; 77 of 1000 |
| Northern lowland against land 100-200 km | 1.87 | 163 of 567 made-up coasts | 1.75 | 165 of 567 |
| Guatemala City | 0.28 | 71 of 1000 | 0.25 | 36 of 1000 |
| Quetzaltenango | 0.47 | 224 of 1000 | 0.59 | 278 of 1000 |
| Escuintla | 3.49 | 28 of 1000 | 3.09 | 35 of 1000 |
| Cobán | 0.76 | 350 of 1000 | 0.71 | 359 of 1000 |
| Puerto Barrios | 1.16 | 371 of 1000 | 1.23 | 281 of 1000 |
| Flores | 1.27 | 254 of 1000 | 0.87 | 457 of 1000 |
| All six cities together | 1.52 | 158 of 1000 | 1.38 | 219 of 1000 |
| The place of Lake Atitlán | 1.77 | 114 of 1000 | 1.78 | 144 of 1000 |
| Lake Izabal (moved outlines) | 1.14 | 291 of 1000 | 1.21 | 214 of 1000 |

**Reading:**
- **The land within 100 km of the Pacific gets nearly four times the ground lightning of the highlands 100 to 200 km in,** in every year and in both networks (3.81 here, 3.54 in WGLC; 4.21 and 3.81 on cells wholly on land). Only 16 of 567 made-up coasts do as much (15 in WGLC). **And about twice that of the northern lowland** (2.04 and 2.02; 30 and 35 of 567). So the bright Pacific side that Honduras and Nicaragua found shows here too, and is not one network's doing. But the 100 km split was chosen after looking at the bands, and the weaker patch control is not passed (81 and 77 of 1,000). The split set before looking, 50 km against 50 to 150 km, shows a smaller difference (2.03, 2.18) that 68 of 567 made-up coasts reach: not shown on its own, because the bright slope runs on past 50 km into its comparison land.
- **The brightest land is not at the shore but on the slope behind it.** The five busiest cells are 14.4 to 14.6 N (see `quality.md`), and cells wholly on land are brighter than the coast cells that also hold sea (47.39 against 37.89 within 50 km).
- **Petén is brighter than the highlands** (1.87 here, 1.75 in WGLC), but 163 of 567 made-up coasts give as much. Not shown.
- **Guatemala City (0.28 here, 0.25 in WGLC) is darker than the land around it in every year and in both networks.** 71 random places in 1,000 are as dark (36 in WGLC), so it does not clear the one-in-twenty line in FLASHMAP, and only just does in WGLC. The city lies in the dark highland trough, and its land 50 to 150 km away reaches down onto the bright slope, so a low figure is what its place alone would give. One of the five darkest cells of the country is just east of the city (14.6 N 90.1 W). Not shown as the city's doing.
- **Escuintla (3.49) is bright, but that is the slope, not the town.** 28 random places in 1,000 are as bright (35 in WGLC); it sits among the busiest cells of the country.
- **Lake Izabal shows nothing:** 1.14 here, 1.21 in WGLC, and 291 and 214 of 1,000 moved outlines go as far. Its two cells are mostly land.
- **The place of Lake Atitlán (1.77, 1.78)** lies at the top of the bright slope; 114 random places in 1,000 do as much. Not shown.
- **Quetzaltenango, Cobán, Puerto Barrios and Flores show nothing,** and nor do the six cities together (1.52, carried by Escuintla). The networks do not even agree on the side for Flores (1.27 here, 0.87 in WGLC).
- **Fifteen rows were tested.** At the one-in-twenty line, about one could pass by chance.

**What could mislead:**
- **This does not show that the sea is the cause of the bright slope.** The test cannot separate the sea from the steep rise to the volcanoes, the winds from the Pacific or the lowland heat. The highlands are dark and Petén middling, so height, not distance from the sea alone, may be what the bands follow. It shows only that both networks find the contrast, every year.
- **The Pacific line, the bands and the quarter-lake rule are my choices,** and the 100 km split was made after looking at the bands.
- **The made-up coasts are not independent:** 567 moves of one coastline, and neighbouring moves give nearly the same bands. Moved north they lie over the highlands and Petén, moved south mostly over sea, so few of them test the same kind of land.
- **Cells are mixed.** A coast cell whose centre is on land also holds sea, and Lake Izabal's cells are mostly land.
- **One to three cells per city,** and a city centre can sit near a cell's edge.
- **The source drifts over the years against WGLC** (see `quality.md`). Each test is a ratio inside the same years, and WGLC gives the same readings, so the drift does not change them much.
- **Seven years.**

Lakes: Natural Earth, public domain, https://www.naturalearthdata.com . City centres and the centre of Lake Atitlán: typed in by hand, to a hundredth of a degree. Borders: the project's `data/borders.json` (Natural Earth). WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
