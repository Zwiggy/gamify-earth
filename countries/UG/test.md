# Uganda: what does lightning prefer?
The data is a count per day in cells of about 28 km (27.8 km north-south, 27.7 to 27.8 km east-west), so it cannot see a mast. It can see things 30 km wide or more. So the test asks: does Lake Victoria get a different amount of lightning from the land around it, taken whole and Uganda's part alone? Do Lakes Albert, Edward, Kyoga and George? Does the land on Lake Victoria's shore? Kampala, and four other cities?

**Method:** for a lake, take the cells whose centre is on it (Natural Earth's outline) and compare strokes per km² with the land cells within 100 km. Lake Victoria is taken whole, with its parts in Kenya and Tanzania, and with only the 39 lake cells inside Uganda's border, against the land within 100 km of them. **Uganda's border takes in its part of Lake Victoria; here the lake is tested as a lake, and on Uganda's map its cells stay in (see `quality.md`).** Lake Kyoga is taken together with Lake Kwania, its western arm, which Natural Earth draws as a lake of its own. Lake Albert has 7 cells; Lakes Edward and Kyoga only one each (Edward's is inside the Congo's border), so their tests are weak. **Lake George is not in Natural Earth's 1:10 million lakes and is smaller than a cell, so it is tested as a place: the 2 land cells whose centre is within 20 km of a point typed in by hand (0.03 N 30.20 E), against the land 50 to 150 km away.** For the shore, the land cells next to a Lake Victoria cell (centres within 30 km of a lake cell's centre) against the land cells 60 to 110 km from the lake's cells. Cities (Kampala, Jinja, Gulu, Mbarara, Mbale): the land cells whose centre is within 25 km of the city centre (typed in by hand), against the land cells 50 to 150 km away. Kampala and Jinja lie on Lake Victoria: Kampala's one lake cell within 25 km is left out, and the land around both cities holds bright shore and darker inland. 1.00 means no different. Land is any cell whose centre is inside a country's border and not on a lake; Uganda has no sea, and no cell of the box read is sea. The range (95 %) comes from resampling the seven years 2,000 times. Everything is run in both networks: FLASHMAP (the map) and WGLC (WWLLN network). `test.py` does all of it, on strokes 2019-2025.

**FLASHMAP, ground strokes**

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times what is around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Lake Victoria, whole** | 88 | 12.17 | 156 | 5.15 | **2.36** | 2.21-2.53 | 7 of 7 |
| **Lake Victoria, Uganda's part** | 39 | 14.05 | 76 | 5.58 | **2.52** | 2.29-2.82 | 7 of 7 |
| Lake Albert, whole | 7 | 8.82 | 67 | 7.34 | 1.20 | 1.08-1.31 | 6 of 7 |
| Lake Edward, whole (one cell, in the Congo) | 1 | 5.77 | 36 | 9.07 | 0.64 | 0.52-0.76 | 0 of 7 |
| Lake Kyoga with Lake Kwania (one cell) | 1 | 6.68 | 36 | 5.96 | 1.12 | 1.00-1.25 | 5 of 7 |
| Lake George (a place, 20 km around a point typed in) | 2 | 4.34 | 78 | 7.18 | 0.61 | 0.56-0.65 | 0 of 7 |
| Shore: land next to Lake Victoria, all sides | 42 | 5.25 | 88 | 5.01 | 1.05 | 1.01-1.09 | 5 of 7 |
| Shore, Ugandan side | 12 | 5.90 | 27 | 4.27 | 1.38 | 1.25-1.55 | 7 of 7 |
| Kampala | 2 | 6.08 | 54 | 4.74 | 1.28 | 1.14-1.43 | 6 of 7 |
| Jinja | 3 | 6.96 | 52 | 6.15 | 1.13 | 1.03-1.24 | 6 of 7 |
| Gulu | 3 | 10.02 | 78 | 7.95 | 1.26 | 1.15-1.34 | 7 of 7 |
| Mbarara | 1 | 3.09 | 80 | 4.11 | 0.75 | 0.68-0.81 | 0 of 7 |
| Mbale | 3 | 4.47 | 77 | 6.18 | 0.72 | 0.66-0.79 | 0 of 7 |
| All five cities together | 12 | 6.63 | 263 | 5.88 | 1.13 | 1.03-1.22 | 6 of 7 |

**WGLC, same cells and years**

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times what is around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Lake Victoria, whole** | 88 | 1.01 | 156 | 0.31 | **3.24** | 3.01-3.44 | 7 of 7 |
| **Lake Victoria, Uganda's part** | 39 | 1.22 | 76 | 0.38 | **3.19** | 2.81-3.50 | 7 of 7 |
| Lake Albert, whole | 7 | 0.68 | 67 | 0.48 | 1.43 | 1.23-1.63 | 7 of 7 |
| Lake Edward, whole (one cell, in the Congo) | 1 | 0.49 | 36 | 0.56 | 0.88 | 0.72-1.10 | 3 of 7 |
| Lake Kyoga with Lake Kwania (one cell) | 1 | 0.57 | 36 | 0.44 | 1.29 | 1.03-1.61 | 4 of 7 |
| Lake George (a place, 20 km around a point typed in) | 2 | 0.27 | 78 | 0.44 | 0.62 | 0.51-0.75 | 0 of 7 |
| Shore: land next to Lake Victoria, all sides | 42 | 0.38 | 88 | 0.26 | 1.44 | 1.38-1.50 | 7 of 7 |
| Shore, Ugandan side | 12 | 0.44 | 27 | 0.27 | 1.66 | 1.51-1.90 | 7 of 7 |
| Kampala | 2 | 0.30 | 54 | 0.32 | 0.95 | 0.75-1.18 | 3 of 7 |
| Jinja | 3 | 0.51 | 52 | 0.44 | 1.17 | 1.08-1.25 | 5 of 7 |
| Gulu | 3 | 0.88 | 78 | 0.62 | 1.41 | 1.28-1.55 | 7 of 7 |
| Mbarara | 1 | 0.18 | 80 | 0.27 | 0.67 | 0.58-0.78 | 0 of 7 |
| Mbale | 3 | 0.27 | 77 | 0.42 | 0.65 | 0.59-0.71 | 0 of 7 |
| All five cities together | 12 | 0.48 | 263 | 0.41 | 1.16 | 1.04-1.27 | 6 of 7 |

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from what is around it with nothing special there.
- For each lake, its own shape moved to 1,000 places: the same lake cells, with their middle put on points drawn evenly over Uganda's land, keeping the moved cells that fall on land (at least half must), against the land within 100 km. For the whole of Lake Victoria (88 cells) one moved shape in twenty is at 1.40 or more here and 1.47 or more in WGLC; for Uganda's part (39 cells) 1.31 and 1.39; for Lake Albert (7 cells) 1.24 and 1.27; for Lakes Edward and Kyoga (one cell each) 1.34 and 1.28, and 1.30 and 1.28. At the low end, one in twenty is at 0.46 to 0.67 or less here, depending on the lake.
- For the shore, the same moved shapes of Lake Victoria (whole, or Uganda's part): the land next to the moved shape against the land 60 to 110 km from it. One in twenty is at 1.27 or more here and 1.28 in WGLC (whole lake), 1.29 and 1.37 (Uganda's part, Ugandan land only). **This control is weak:** the moved shape is land, not water, so it only asks whether being next to any patch that size gives the figure.
- For the cities and Lake George, the same test on 1,000 random places on Uganda's land (points drawn evenly over it). The middle one is at 0.90 here and 0.88 in WGLC. One in twenty is at 1.36 or more (WGLC 1.44), one in twenty at 0.53 or less (WGLC 0.52). With 20 km for Lake George, almost the same (1.38 and 0.55; WGLC 1.42 and 0.49).
- For Kampala and Jinja also 1,000 random places on the land around Lake Victoria (Uganda, Kenya or Tanzania) about as far from the lake's cells as the city (Kampala 22 km, so 12 to 32 km; Jinja 36 km, so 26 to 46 km). This asks whether the city differs from other places on the same shore. For Kampala the middle one is at 1.07 here and 1.23 in WGLC; one in twenty is at 1.58 or more (WGLC 1.95). Shore places spread much more than inland ones.

| Place | FLASHMAP | Random as far, same side | WGLC | Random as far, same side |
|---|---|---|---|---|
| Lake Victoria, whole | 2.36 | 0 of 1000 | 3.24 | 0 of 1000 |
| Lake Victoria, Uganda's part | 2.52 | 0 of 1000 | 3.19 | 0 of 1000 |
| Lake Albert, whole | 1.20 | 123 of 1000 | 1.43 | 0 of 1000 |
| Lake Edward, whole | 0.64 | 63 of 1000 | 0.88 | 385 of 1000 |
| Lake Kyoga with Lake Kwania | 1.12 | 204 of 1000 | 1.29 | 47 of 1000 |
| Lake George (a place) | 0.61 | 78 of 1000 | 0.62 | 167 of 1000 |
| Shore, all sides | 1.05 | 390 of 1000 | 1.44 | 0 of 1000 |
| Shore, Ugandan side | 1.38 | 12 of 1000 | 1.66 | 1 of 1000 |
| Kampala, against places on Uganda's land | 1.28 | 122 of 1000 | 0.95 | 602 of 1000 |
| Kampala, against places on the same shore | 1.28 | 213 of 1000 | 0.95 | 194 of 1000 |
| Jinja, against places on Uganda's land | 1.13 | 239 of 1000 | 1.17 | 222 of 1000 |
| Jinja, against places on the same shore | 1.13 | 434 of 1000 | 1.17 | 479 of 1000 |
| Gulu | 1.26 | 137 of 1000 | 1.41 | 66 of 1000 |
| Mbarara | 0.75 | 278 of 1000 | 0.67 | 226 of 1000 |
| Mbale | 0.72 | 243 of 1000 | 0.65 | 191 of 1000 |
| All five cities together | 1.13 | 242 of 1000 | 1.16 | 223 of 1000 |

**Reading:**
- **Lake Victoria taken whole gives exactly the figures of the Tanzania pull request:** 88 cells, 156 land cells around, 12.17 against 5.15 strokes per km² a year, 2.36 times here (range 2.21-2.53) and 3.24 in WGLC (3.01-3.44), as in `countries/TZ`. So this script reads the data the same way.
- **Uganda's part of Lake Victoria gets two and a half times the ground lightning of the land around it:** 2.52 times here and 3.19 in WGLC, in every one of the seven years, and none of 1,000 moved copies of its shape does as much in either network. It is the brightest part of the country's map: Uganda's 46 lake cells (14.6 % of the area inside the border) hold 27.5 % of its strokes here and 31.6 % in WGLC.
- **Lake Albert is brighter in WGLC, not clearly here.** 1.20 times here, where 123 moved shapes in 1,000 do as much; 1.43 in WGLC, where none does. The networks disagree, so Lake Albert is not shown to differ.
- **Lakes Edward, Kyoga and George show nothing firm.** Each is one or two cells. Edward is darker than the land around it here (0.64, 63 of 1000 as far) but not in WGLC (0.88). Kyoga is a little brighter in WGLC (1.29, 47 of 1000) but not here (1.12, 204 of 1000). Lake George's place is darker in both (0.61 and 0.62), but 78 and 167 random places in 1,000 are as dark, and its cells are land, not water.
- **The shore on Uganda's side is brighter than the land further in, in both networks; around the whole lake only in WGLC.** Uganda's land next to the lake has 1.38 times the land 60 to 110 km away here (12 moved shapes in 1,000 do as much) and 1.66 in WGLC (1 in 1,000). Taken all round the lake it is 1.05 here (390 of 1000) and 1.44 in WGLC (0 of 1000). The control is weak (see above), and the networks disagree for the whole lake, so the shore is only a weak sign.
- **Kampala shows nothing.** Its two land cells have 1.28 times the land around here and 0.95 in WGLC; against other places on the same shore one in five does as much in either network. The other cities show nothing either: Jinja 1.13, Gulu 1.26 (WGLC 1.41, 66 of 1000), Mbarara 0.75, Mbale 0.72; all five together 1.13.

**What could mislead:**
- **The test cannot say why Lake Victoria is bright.** The water itself, winds between lake and land by night and by day, or networks seeing water and land differently could all play a part. Both networks find it, so it is not one network's doing; but both locate strokes from radio waves, which travel differently over water and land. WGLC finds the lake brighter than this grid does, as it makes all bright places brighter (see `quality.md`). Days are UTC days, so storms at night over the lake and in the afternoon over land cannot be told apart.
- **The shore cells hold some water,** and strokes placed a few km wrong from the bright lake would brighten the cells next to it; the land 60 to 110 km from Uganda's part of the lake takes in the darker centre and south-west (see `quality.md`). Either would give a brighter shore with nothing special about the shore.
- **Kampala sits on the shore.** Its "land around" mixes shore and inland, and its cells hold bits of the lake, so it is compared with other shore places too; neither comparison finds anything. Gulu lies inside the bright block of the north (see `quality.md`), wider than the town.
- **Lake George's place and Lake Edward's cell lie between the Rwenzori mountains and the dark south-west;** their "land around" takes in both, so a dark figure there can come from what is around them. Lake George's point was typed in by hand, not taken from an outline.
- **The moved shapes of the big lakes reach outside Uganda.** Lake Victoria's shape is several hundred km wide, so a copy centred in Uganda mostly lies in its neighbours; the "land around" may include neighbouring countries, as in the real test.
- **Lake cells are big.** Only the cells whose centre is on the water count, and cells by the shore hold land; the small lakes have one cell each.
- **The drift between the networks and the late 2025 shortfall** (see `quality.md`) change both networks' totals, but each test compares places inside the same network and the same years, so they change little here.
- **Seven years,** and one network for the map.

Lakes: Natural Earth, public domain, https://www.naturalearthdata.com . City centres and Lake George's middle: typed in by hand, to a hundredth of a degree. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
