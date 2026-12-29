# Kenya: what does lightning prefer?
The data is a count per day in cells of about 28 km north-south and 27.7 to 27.8 km east-west, so it cannot see a mast. It can see things 30 km wide or more. So the test asks: do Lakes Victoria and Turkana get a different amount of lightning from the land around them? Does Lake Victoria's shore? Is the west, the Lake Victoria basin, brighter than the rest of Kenya? Is the coast darker or brighter than the inland? Mount Kenya, Kakamega and the biggest cities? Every split was chosen before its result was seen; the one added afterwards is marked as a follow-up.

**Method:** for a lake, take the cells whose centre is on it (Natural Earth's outline) and compare strokes per km² with the land cells within 100 km. Lake Victoria is taken whole, with its parts in Uganda and Tanzania, and also with only the 4 lake cells inside Kenya's border (the Winam Gulf side), against the land within 100 km of them. Lake Turkana is taken whole; all its 10 cells are inside Kenya's border. For Lake Victoria's shore, the land cells whose centre is within 25 km of the outline against the land cells 50 to 100 km from it, for the whole lake and for Kenya's land alone. **The west** is Kenya's land west of 35.5 E and south of 1.5 N, a box drawn by hand with straight lines (the same as in `quality.md`); it is compared with the rest of Kenya's land, and, without a control, with the dry north and east (Kenya's land north of 1.5 N and west of 38 E, and east of 38 E and north of 1 S, also drawn by hand). For the coast, Kenya's land cells within 50 km of a sea cell against its land 50 to 150 km from the sea, north and south of 3 S, and the sea within 50 km of the coast against that coast. Mount Kenya (the Batian summit), Kakamega and five cities (Nairobi, Mombasa, Kisumu, Nakuru, Eldoret): the cells whose centre is within 25 km, against the land cells 50 to 150 km away. 1.00 means no different. Land is any cell whose centre is inside a country's border and not on a lake; sea cells are never land. The range (95 %) comes from resampling the seven years 2,000 times. Everything is run in both networks: FLASHMAP (the map) and WGLC (WWLLN network). `test.py` does all of it, on strokes 2019-2025.

**FLASHMAP, ground strokes**

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times what is around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Lake Victoria, whole** | 88 | 12.17 | 156 | 5.15 | **2.36** | 2.21-2.53 | 7 of 7 |
| Lake Victoria, Kenya's part | 4 | 6.73 | 43 | 7.50 | 0.90 | 0.81-0.99 | 2 of 7 |
| Lake Turkana, whole | 10 | 0.62 | 84 | 0.73 | 0.85 | 0.65-1.10 | 2 of 7 |
| Shore: land within 25 km of Lake Victoria | 62 | 5.21 | 110 | 4.42 | 1.18 | 1.15-1.21 | 7 of 7 |
| Shore, Kenyan side | 12 | 7.52 | 24 | 5.88 | 1.28 | 1.24-1.32 | 7 of 7 |
| **The west, against the rest of Kenya's land** | 58 | 6.03 | 695 | 0.85 | **7.14** | 6.13-8.59 | 7 of 7 |
| The west, against the dry north and east (no control) | 58 | 6.03 | 396 | 0.66 | 9.15 | 7.61-11.52 | 7 of 7 |
| **Coast: Kenya's land within 50 km of the sea, against 50-150 km** | 21 | 0.46 | 69 | 1.20 | **0.38** | 0.31-0.47 | 0 of 7 |
| Coast, north of 3 S | 11 | 0.54 | 46 | 1.26 | 0.43 | 0.33-0.53 | 0 of 7 |
| Coast, south of 3 S | 10 | 0.36 | 23 | 1.08 | 0.34 | 0.27-0.42 | 0 of 7 |
| Coast control: land 50-100 km from the sea, against 100-200 km | 30 | 1.28 | 73 | 0.98 | 1.30 | 1.19-1.38 | 6 of 7 |
| Sea within 50 km of the coast, against the land within 50 km of the sea | 23 | 0.32 | 21 | 0.46 | 0.69 | 0.62-0.78 | 0 of 7 |
| **Kakamega** | 4 | 11.05 | 66 | 4.78 | **2.31** | 2.14-2.46 | 7 of 7 |
| Mount Kenya (Batian summit) | 2 | 0.91 | 84 | 1.03 | 0.89 | 0.85-0.93 | 0 of 7 |
| Nairobi | 3 | 1.25 | 82 | 1.34 | 0.94 | 0.75-1.10 | 3 of 7 |
| Mombasa | 2 | 0.31 | 41 | 0.98 | 0.32 | 0.19-0.44 | 0 of 7 |
| Kisumu | 1 | 7.54 | 69 | 5.51 | 1.37 | 1.28-1.44 | 7 of 7 |
| Nakuru | 3 | 2.46 | 83 | 2.71 | 0.91 | 0.77-1.02 | 3 of 7 |
| Eldoret | 4 | 3.61 | 74 | 4.32 | 0.84 | 0.75-0.91 | 0 of 7 |
| All five cities together | 13 | 2.60 | 231 | 2.75 | 0.95 | 0.86-1.02 | 3 of 7 |

**WGLC, same cells and years**

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times what is around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Lake Victoria, whole** | 88 | 1.01 | 156 | 0.31 | **3.24** | 3.01-3.45 | 7 of 7 |
| Lake Victoria, Kenya's part | 4 | 0.60 | 43 | 0.45 | 1.33 | 1.05-1.55 | 5 of 7 |
| Lake Turkana, whole | 10 | 0.06 | 84 | 0.06 | 1.05 | 0.80-1.32 | 3 of 7 |
| Shore: land within 25 km of Lake Victoria | 62 | 0.34 | 110 | 0.24 | 1.43 | 1.38-1.48 | 7 of 7 |
| Shore, Kenyan side | 12 | 0.59 | 24 | 0.28 | 2.12 | 1.94-2.30 | 7 of 7 |
| **The west, against the rest of Kenya's land** | 58 | 0.35 | 695 | 0.06 | **6.04** | 5.30-7.46 | 7 of 7 |
| The west, against the dry north and east (no control) | 58 | 0.35 | 396 | 0.06 | 5.97 | 5.05-7.88 | 7 of 7 |
| **Coast: Kenya's land within 50 km of the sea, against 50-150 km** | 21 | 0.05 | 69 | 0.10 | **0.53** | 0.38-0.65 | 0 of 7 |
| Coast, north of 3 S | 11 | 0.07 | 46 | 0.12 | 0.57 | 0.40-0.74 | 0 of 7 |
| Coast, south of 3 S | 10 | 0.03 | 23 | 0.05 | 0.60 | 0.45-0.73 | 0 of 7 |
| Coast control: land 50-100 km from the sea, against 100-200 km | 30 | 0.10 | 73 | 0.08 | 1.29 | 1.17-1.38 | 6 of 7 |
| Sea within 50 km of the coast, against the land within 50 km of the sea | 23 | 0.05 | 21 | 0.05 | 0.91 | 0.85-0.98 | 2 of 7 |
| **Kakamega** | 4 | 0.73 | 66 | 0.29 | **2.54** | 2.18-2.96 | 7 of 7 |
| Mount Kenya (Batian summit) | 2 | 0.03 | 84 | 0.04 | 0.71 | 0.56-1.00 | 2 of 7 |
| Nairobi | 3 | 0.04 | 82 | 0.04 | 0.88 | 0.73-0.98 | 1 of 7 |
| Mombasa | 2 | 0.03 | 41 | 0.05 | 0.61 | 0.21-1.00 | 1 of 7 |
| Kisumu | 1 | 0.54 | 69 | 0.30 | 1.77 | 1.52-1.99 | 7 of 7 |
| Nakuru | 3 | 0.05 | 83 | 0.11 | 0.45 | 0.33-0.55 | 0 of 7 |
| Eldoret | 4 | 0.15 | 74 | 0.25 | 0.61 | 0.48-0.77 | 0 of 7 |
| All five cities together | 13 | 0.11 | 231 | 0.14 | 0.79 | 0.67-0.89 | 0 of 7 |

**Kenya's land by distance from the sea** (strokes per km² a year; no land cell centre is within 25 km of a sea cell centre):

| Distance from the sea | Cells | FLASHMAP | WGLC |
|---|---|---|---|
| 25-50 km | 21 | 0.46 | 0.051 |
| 50-100 km | 30 | 1.28 | 0.105 |
| 100-150 km | 39 | 1.13 | 0.092 |
| 150-200 km | 34 | 0.81 | 0.069 |
| 200-300 km | 85 | 0.71 | 0.065 |
| 300-450 km | 154 | 0.68 | 0.050 |

North and south of 3 S alike in this grid: 0.54 and 0.36 in the first band, 1.42 and 1.07 in the second.

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from what is around it with nothing special there.
- For Mount Kenya, Kakamega and the cities, the same test on 1,000 random places on Kenya's land (points drawn evenly over it). The middle one is at 0.85 here and 0.84 in WGLC. One in twenty is at 1.60 or more (WGLC 1.67), one in twenty at 0.49 or less (WGLC 0.41).
- For each lake, the same test on 1,000 random round patches of land with as many km² as the lake, centred on random points on Kenya's land. For the whole of Lake Victoria (radius 147 km) one patch in twenty is at 1.54 or more here and 1.66 or more in WGLC; for Kenya's part (31 km) 1.38 and 1.48; for Lake Turkana (50 km) 1.35 and 1.40.
- For Lake Turkana and Kenya's part of Lake Victoria also **the lake's own shape moved**: its cells shifted to 1,000 random points on Kenya's land, kept only where every moved cell is land (1,183 points were drawn for Turkana and 1,049 for Victoria's part to keep 1,000). For Turkana one in twenty is at 1.26 or more here (WGLC 1.30) and one in twenty at 0.69 or less (WGLC 0.59); for Victoria's part 1.34 and 1.42.
- For the shore, around 1,000 random round patches of land as large as the lake (radius 147 km; for the Kenyan side as large as Kenya's part, 31 km): the land 0 to 25 km outside the patch against the land 50 to 100 km outside it. One in twenty is at 1.29 or more here, 1.37 in WGLC (Kenyan side: 1.39 and 1.45). A round patch has far less edge than the lake, so this control is rough.
- For the west, 1,000 random round patches of Kenya's land as large as the west (radius 119 km), each against the rest of Kenya's land. One in twenty is at 5.18 or more here (WGLC 4.16). **This control is weak:** a patch that falls on the west is the west. Follow-up, added after the result was seen: all 15 patches as bright as the west here (22 in WGLC) are centred inside the west's own box; 82 of the 1,000 patches are centred there. So no patch anywhere else in Kenya comes near it, but the control cannot say more than that.
- For the coast, the control is the coast test moved inland (in the tables above): the land 50 to 100 km from the sea against the land 100 to 200 km from it.

| Place | FLASHMAP | Random as far, same side | WGLC | Random as far, same side |
|---|---|---|---|---|
| Lake Victoria, whole | 2.36 | 0 of 1000 | 3.24 | 0 of 1000 |
| Lake Victoria, Kenya's part | 0.90 | 458 of 1000 | 1.33 | 92 of 1000 |
| the same, own shape moved | 0.90 | 468 of 1000 | 1.33 | 83 of 1000 |
| Lake Turkana, whole | 0.85 | 397 of 1000 | 1.05 | 290 of 1000 |
| the same, own shape moved | 0.85 | 349 of 1000 | 1.05 | 243 of 1000 |
| Shore within 25 km of Lake Victoria | 1.18 | 122 of 1000 | 1.43 | 34 of 1000 |
| Shore, Kenyan side | 1.28 | 73 of 1000 | 2.12 | 7 of 1000 |
| The west, against the rest of Kenya's land | 7.14 | 15 of 1000 | 6.04 | 22 of 1000 |
| Kakamega | 2.31 | 2 of 1000 | 2.54 | 6 of 1000 |
| Mount Kenya | 0.89 | 556 of 1000 | 0.71 | 343 of 1000 |
| Nairobi | 0.94 | 619 of 1000 | 0.88 | 553 of 1000 |
| Mombasa | 0.32 | 2 of 1000 | 0.61 | 231 of 1000 |
| Kisumu | 1.37 | 91 of 1000 | 1.77 | 40 of 1000 |
| Nakuru | 0.91 | 586 of 1000 | 0.45 | 74 of 1000 |
| Eldoret | 0.84 | 477 of 1000 | 0.61 | 222 of 1000 |
| All five cities together | 0.95 | 632 of 1000 | 0.79 | 441 of 1000 |

**The coast against chance.** Added in review (`tools/moved.py`). The strip of 21 coast cells was moved to every inland place where at least 80 % of it falls on Kenyan land more than 100 km from the sea, and compared with Kenya's other land within 100 km of it. The real coast is compared that way too.

| Place | Network | Times the land around | Places tried | Middle | 95 % between | Lowest and highest | As far from 1, same side |
|---|---|---|---|---|---|---|---|
| The coast | FLASHMAP | 0.373 | 403 | 0.92 | 0.65-1.37 | 0.556-1.60 | 0 |
| The coast | WGLC | 0.519 | 403 | 0.91 | 0.60-1.40 | 0.485-1.83 | 1 |

So a strip that dark beside brighter land is rare: none of 403 places here, one in WGLC. Places overlap, so they are not 403 separate trials. It is the contrast that is rare, not the darkness: 163 of Kenya's 663 cells more than 150 km from the sea have as little lightning as the coast has on average.

**Reading:**
- **Lake Victoria, taken whole, reproduces Tanzania's figures exactly:** 88 lake cells, 156 land cells around, 2.36 times the land around here and 3.24 in WGLC (pull request #42: the same; only WGLC's range differs, by 0.01). No random patch of Kenya's land does as much in either network. So this script reads the data the same way.
- **Kenya's own part of Lake Victoria shows nothing firm.** Its 4 cells, around the Winam Gulf, have 0.90 times the land within 100 km here and 1.33 in WGLC; about half the random patches and moved shapes are as dark here, and 83 to 92 in 1,000 as bright in WGLC. The networks disagree. The land around it is bright (7.50 per km² a year), and the whole lake's brightness comes from its cells outside Kenya's border.
- **Lake Turkana shows nothing.** 0.85 here and 1.05 in WGLC; a third of the moved shapes or more are as far from 1. It lies in a dark, dry part of the country, and the moved-shape control gives the same reading as the round patches.
- **Lake Victoria's shore on the Kenyan side is brighter in WGLC, much less clearly here.** Kenya's land within 25 km of the lake has 2.12 times the land 50 to 100 km away in WGLC (7 random edges in 1,000 do as much) and 1.28 here (73 in 1,000). The whole lake's shore gives Tanzania's figures again (1.18 and 1.43). Tanzania found its own shore showing nothing, and guessed the brighter whole shore came from Uganda's and Kenya's sides; Kenya's side is indeed brighter, in WGLC above all.
- **The west is by far the brightest part of Kenya:** 7.14 times the rest of Kenya's land here and 6.04 in WGLC, in every year, and 9.15 and 5.97 against the dry north and east. Its 58 cells hold 6.03 strokes per km² a year against 0.85 for the rest. Only random patches that fall on the west itself do as much (see the follow-up above), so the control is weak; the size of the difference and its being in both networks every year are what carry it.
- **Kakamega stands out, brighter, in both networks:** 2.31 times the land 50 to 150 km around here and 2.54 in WGLC, every year, and only 2 and 6 random places in 1,000 do as much. It lies in the brightest area of the country (see `quality.md`).
- **The coast is darker than the inland, in both networks.** Kenya's land within 50 km of the sea has 0.38 times the land 50 to 150 km in here and 0.53 in WGLC, north and south of 3 S alike (0.43 and 0.34; WGLC 0.57 and 0.60), and in no year above 1; the same test moved inland goes the other way (1.30, WGLC 1.29). By distance from the sea, both networks are darkest on the coast, brightest 50 to 150 km inland, and darker again further in. The sea by the coast is darker still here (0.69 times the coast), a little in WGLC (0.91).
- **Mombasa is darker than the land around it here (0.32, 2 random places in 1,000), not clearly in WGLC (0.61, 231 in 1,000).** Its cells are coast cells, and the coast is dark in both networks, so the figure is the coast's; it is not shown to be the city's.
- **Kisumu is a little brighter** (1.37 here, 91 in 1,000; 1.77 in WGLC, 40 in 1,000): a weak sign, in the bright west south of Kakamega.
- **Nairobi, Mount Kenya, Nakuru and Eldoret show nothing in this grid.** WGLC puts Nakuru darker (0.45, 74 in 1,000), in the highlands where WGLC sees much less than this grid (see `quality.md`). All five cities together show nothing (0.95, WGLC 0.79).

**What could mislead:**
- **The test cannot say why the west is bright.** Winds from Lake Victoria meeting the hills of the west, the hills themselves (Mount Elgon and the Nandi hills are near), the moisture of the basin, or a network seeing that area better could all play a part. Both networks find it, every year. A city, a forest or a lake is not shown to be the cause of anything here.
- **Kakamega is not shown to be the cause of its bright cells.** It sits in the middle of the brightest area of the country, which is wider than the town, and its "land around" takes in darker land to the east.
- **The dark coast** could come from the sea breeze, the dry coastal belt, cells that hold some sea, or the networks seeing the coast differently; the test cannot tell which. Both networks agree on it.
- **The west, the dry north and east and the regions are boxes drawn by hand with straight lines**, and the coast bands are by distance from sea cell centres. Other lines would give somewhat different figures.
- **The "land around" is not plain land:** for Lake Victoria it takes in the bright Kenyan and Ugandan shores and the darker Tanzanian side; for Lake Turkana, parts of Ethiopia. Chew Bahir, a lake bed on the Ethiopian border, counts as lake in Natural Earth, so its cells are not land.
- **Lake cells are big.** Only the cells whose centre is on the water count, and Kenya's part of Lake Victoria has only 4 such cells, all close to shore.
- **The drift between the networks and the late-2025 question** (see `quality.md`) change both networks' totals, but each test compares places inside the same network and the same years, so they change little here.
- **Seven years,** and one network for the map.

Lakes: Natural Earth, public domain, https://www.naturalearthdata.com . City centres, Kakamega and Mount Kenya's summit: typed in by hand, to a hundredth of a degree. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
