# Malawi: what does lightning prefer?
The data is a count per day in cells of about 28 km north-south and 26.6 to 27.4 km east-west (26.6 km in the far south, 27.4 km in the far north), so it cannot see a mast. It can see things 30 km wide or more. So the test asks: does Lake Malawi get a different amount of lightning from the land around it, the whole lake and each half? Does its shore? Do the smaller lakes Malombe and Chilwa, and the biggest cities, Lilongwe, Blantyre and Mzuzu?

**Method:** for Lake Malawi, take the cells whose centre is on it (Natural Earth's outline, about 28,975 km²; 40 cells, 30 of them inside Malawi's border) and compare strokes per km² with the land cells within 100 km. It is taken whole, with its parts in Mozambique and Tanzania, and then in two halves, north and south of 12 S, each against the land within 100 km of that half. For the shore, take the land cells whose centre is within 25 km of the lake's outline and compare with the land cells 50 to 100 km from it. Lake Malombe is in Natural Earth but only about 15 km wide (35.19-35.33 E, 14.50-14.76 S), and no cell centre falls on it; Lake Chilwa is not in Natural Earth at all. So both are tested like a city: the cells whose centre is within 25 km of the middle, against the land cells 50 to 150 km away. 1.00 means no different. Land is any cell whose centre is in Malawi or a neighbour and not on a lake. The range (95 %) comes from resampling the seven years 2,000 times. Everything is run in both networks: FLASHMAP (the map) and WGLC (WWLLN network). `test.py` does all of it, on strokes 2019-2025.

**FLASHMAP, ground strokes**

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Lake Malawi, whole** | 40 | 10.49 | 179 | 5.26 | **1.99** | 1.82-2.18 | 7 of 7 |
| Lake Malawi, north half (north of 12 S) | 21 | 12.55 | 104 | 5.40 | 2.33 | 2.09-2.53 | 7 of 7 |
| Lake Malawi, south half (south of 12 S) | 19 | 8.19 | 104 | 5.12 | 1.60 | 1.47-1.75 | 7 of 7 |
| **Shore:** land within 25 km of Lake Malawi | 46 | 6.17 | 114 | 4.80 | **1.29** | 1.19-1.39 | 7 of 7 |
| Shore, Malawian side | 26 | 5.99 | 41 | 4.24 | 1.41 | 1.26-1.59 | 7 of 7 |
| Shore, Mozambican and Tanzanian side | 20 | 6.42 | 73 | 5.11 | 1.26 | 1.15-1.37 | 7 of 7 |
| Shore: land 25-50 km from the lake, against 50-100 km | 46 | 5.35 | 114 | 4.80 | 1.12 | 1.08-1.14 | 7 of 7 |
| Lilongwe | 3 | 3.89 | 72 | 5.78 | 0.67 | 0.60-0.76 | 0 of 7 |
| Blantyre | 4 | 4.44 | 82 | 5.53 | 0.80 | 0.71-0.91 | 1 of 7 |
| Mzuzu | 4 | 4.29 | 57 | 5.47 | 0.78 | 0.69-0.86 | 0 of 7 |
| All three cities together | 11 | 4.24 | 200 | 5.63 | 0.75 | 0.68-0.81 | 0 of 7 |
| Lake Malombe (as a place) | 2 | 4.27 | 82 | 5.51 | 0.77 | 0.65-0.89 | 0 of 7 |
| Lake Chilwa (as a place) | 3 | 5.42 | 84 | 5.32 | 1.02 | 0.91-1.13 | 4 of 7 |

**WGLC, same cells and years**

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Lake Malawi, whole** | 40 | 1.13 | 179 | 0.43 | **2.66** | 2.46-2.94 | 7 of 7 |
| Lake Malawi, north half (north of 12 S) | 21 | 1.38 | 104 | 0.46 | 2.99 | 2.80-3.28 | 7 of 7 |
| Lake Malawi, south half (south of 12 S) | 19 | 0.85 | 104 | 0.40 | 2.14 | 1.92-2.41 | 7 of 7 |
| **Shore:** land within 25 km of Lake Malawi | 46 | 0.55 | 114 | 0.37 | **1.47** | 1.37-1.57 | 7 of 7 |
| Shore, Malawian side | 26 | 0.51 | 41 | 0.28 | 1.82 | 1.61-2.05 | 7 of 7 |
| Shore, Mozambican and Tanzanian side | 20 | 0.59 | 73 | 0.42 | 1.40 | 1.31-1.52 | 7 of 7 |
| Shore: land 25-50 km from the lake, against 50-100 km | 46 | 0.42 | 114 | 0.37 | 1.13 | 1.08-1.17 | 7 of 7 |
| Lilongwe | 3 | 0.22 | 72 | 0.39 | 0.57 | 0.47-0.66 | 0 of 7 |
| Blantyre | 4 | 0.23 | 82 | 0.37 | 0.61 | 0.50-0.72 | 0 of 7 |
| Mzuzu | 4 | 0.29 | 57 | 0.44 | 0.66 | 0.59-0.72 | 0 of 7 |
| All three cities together | 11 | 0.25 | 200 | 0.40 | 0.62 | 0.56-0.66 | 0 of 7 |
| Lake Malombe (as a place) | 2 | 0.28 | 82 | 0.40 | 0.71 | 0.59-0.81 | 0 of 7 |
| Lake Chilwa (as a place) | 3 | 0.44 | 84 | 0.37 | 1.18 | 0.92-1.51 | 4 of 7 |

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from the land around it with nothing special there.
- For the cities and the two small lakes, the city test was run on 1,000 random places on Malawi's land (points drawn evenly over it). The middle one is at 0.84 here and 0.77 in WGLC: a random place in Malawi is usually darker than the land 50 to 150 km around it, which often takes in the bright lake shore. One in twenty is at 1.26 or more (WGLC 1.36), one in twenty at 0.56 or less (WGLC 0.48).
- For each water, the water test was run on 1,000 random round patches of land with as many km² as the water, centred on random points on Malawi's land. For the whole lake (radius 98 km) one patch in twenty is at 1.22 or more here and 1.36 or more in WGLC; for the north half (radius 71 km) 1.26 and 1.39; for the south half (radius 67 km) 1.37 and 1.48.
- For the shore, around 1,000 random round patches of land as large as the lake (radius 98 km): the land 0 to 25 km outside the patch against the land 50 to 100 km outside it. One in twenty is at 1.09 or more here, 1.11 or more in WGLC. A round patch has far less edge than the long lake, so this control is rough.

| Place | FLASHMAP | Random as far, same side | WGLC | Random as far, same side |
|---|---|---|---|---|
| Lake Malawi, whole | 1.99 | 0 of 1000 | 2.66 | 0 of 1000 |
| Lake Malawi, north half | 2.33 | 0 of 1000 | 2.99 | 0 of 1000 |
| Lake Malawi, south half | 1.60 | 0 of 1000 | 2.14 | 0 of 1000 |
| Shore within 25 km | 1.29 | 0 of 1000 | 1.47 | 0 of 1000 |
| Shore, Malawian side | 1.41 | 0 of 1000 | 1.82 | 0 of 1000 |
| Shore, Mozambican and Tanzanian side | 1.26 | 0 of 1000 | 1.40 | 0 of 1000 |
| Shore, 25-50 km against 50-100 km | 1.12 | 30 of 1000 | 1.13 | 37 of 1000 |
| Lilongwe | 0.67 | 198 of 1000 | 0.57 | 145 of 1000 |
| Blantyre | 0.80 | 419 of 1000 | 0.61 | 246 of 1000 |
| Mzuzu | 0.78 | 379 of 1000 | 0.66 | 326 of 1000 |
| All three cities together | 0.75 | 322 of 1000 | 0.62 | 255 of 1000 |
| Lake Malombe | 0.77 | 363 of 1000 | 0.71 | 384 of 1000 |
| Lake Chilwa | 1.02 | 166 of 1000 | 1.18 | 91 of 1000 |

**Reading:**
- **Lake Malawi gets about twice the ground lightning of the land around it:** 1.99 times here and 2.66 in WGLC, in every one of the seven years, and no random patch of land does as much in either network. These are the same ratios as in the Mozambique pull request (`countries/MZ`), which tested the same lake with its own script: a check that this code reads the data the same way.
- **The north half is brighter than the south half,** 2.33 against 1.60 here, 2.99 against 2.14 in WGLC. Both halves are far above any random patch in both networks. The lake's busiest cells are on the north half (see `quality.md`).
- **For Malawi's map this matters a lot.** The 30 lake cells inside Malawi's border have 10.88 strokes per km² a year (WGLC 1.16), against 4.78 (0.34) on Malawi's 131 land cells. They are 18.7 % of the country's area but hold 34.5 % of its strokes here and 44.4 % in WGLC. Most of the country's brightest cells are on the water.
- **The shore is brighter too.** The land within 25 km of the lake has 1.29 times the land 50 to 100 km away here and 1.47 in WGLC, every year, and no random patch's edge does as much. The Malawian side shows it more (1.41, WGLC 1.82) than the Mozambican and Tanzanian side (1.26, 1.40). The band 25 to 50 km from the lake is still a little above the land beyond (1.12 and 1.13), and only 30 and 37 random patches in 1,000 do as much: the brightness fades away from the lake rather than stopping at the shore.
- **No city stands out.** All three are darker than the land around them in both networks (Lilongwe 0.67, Blantyre 0.80, Mzuzu 0.78; WGLC 0.57, 0.61, 0.66), but so is a typical random place in Malawi (0.84, WGLC 0.77), and one random place in seven or more is as dark. Not shown.
- **Lake Malombe and Lake Chilwa show nothing.** Malombe is at 0.77 (WGLC 0.71) and Chilwa at 1.02 (WGLC 1.18); one random place in six or more is as far from 1, except Chilwa in WGLC (91 of 1000), where this grid does not agree.

**What could mislead:**
- **The test cannot say why the lake and its shore are bright.** The water itself, the steep escarpments and high ground along much of the shore, the winds between lake and land, or networks seeing water and land differently could all play a part. Both networks find it, so it is not one network's doing; but both locate strokes from radio waves, which travel differently over water and land. WGLC finds the lake brighter than this grid does, and over Malawi it sees the north and the lake relatively better than the south (see `quality.md`).
- **The "land around" is not plain land.** The land within 100 km of the lake takes in the dark strip on the high ground west of the northern lake (see `quality.md`) as well as the bright shore. A different ring would give a different figure.
- **Lake cells are big.** Only the cells whose centre is on the water count, and cells by the shore hold land; shore cells hold some water.
- **The shore control is rough:** round patches have far less edge than a lake as long and thin as this one, so they may not show how bright the edge of a long thin shape can be by chance.
- **Lake Malombe and Lake Chilwa are smaller than a cell or about one cell.** The test sees the land and the Shire valley or the plain around them as much as the water. Lake Chilwa's centre was typed in by hand, and it lies on the border with Mozambique.
- **Mzuzu sits on the edge of the dark strip and near the bright lake; Lilongwe and Blantyre are on high ground.** Their "land around" mixes dark and bright land, so a city effect could be hidden by that mix.
- **The rise of WGLC from 2022 and the late 2025 shortfall** (see `quality.md`) change both networks' totals, but each test compares places inside the same network and the same years, so they change little here.
- **Seven years,** and one network for the map.

Lakes: Natural Earth, public domain, https://www.naturalearthdata.com . City centres and the centre of Lake Chilwa: typed in by hand, to a hundredth of a degree. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
