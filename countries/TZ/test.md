# Tanzania: what does lightning prefer?
The data is a count per day in cells of about 28 km north-south and 27.2 to 27.8 km east-west (27.2 km in the far south, 27.8 km in the far north), so it cannot see a mast. It can see things 30 km wide or more. So the test asks: do the big lakes, Victoria above all, get a different amount of lightning from the land around them? Does Lake Victoria's shore? The sea coast? The islands Unguja (Zanzibar), Pemba and Mafia, against the sea around them? Kilimanjaro, and the biggest cities?

**Method:** for a lake, take the cells whose centre is on it (Natural Earth's outline) and compare strokes per km² with the land cells within 100 km. Each lake is taken whole, with its parts in other countries; Lake Victoria also with only the 45 lake cells inside Tanzania's border, against the land within 100 km of them. Tanzania's border takes in its parts of Lakes Victoria and Tanganyika; the lakes are tested as lakes, and on Tanzania's map their cells stay in (see `quality.md`). For Lake Victoria's shore, the land cells whose centre is within 25 km of the outline against the land cells 50 to 100 km from it. For the coast, Tanzania's land cells within 50 km of a sea cell against its land 50 to 150 km from the sea, and the sea within 50 km of the coast against that coast. The islands are smaller than the cells (one quarter-degree centre falls on Unguja, none on Pemba or Mafia), so each is tested as a place: the cells within 25 km of the middle of its outline that are not on the mainland (two for each island, mostly sea), against the sea cells 50 to 150 km away. Kilimanjaro (the Kibo summit) and five cities (Dar es Salaam, Dodoma, Mwanza, Arusha, Mbeya): the cells whose centre is within 25 km, against the land cells 50 to 150 km away. 1.00 means no different. Land is any cell whose centre is inside a country's border and not on a lake; sea cells are never land. The range (95 %) comes from resampling the seven years 2,000 times. Everything is run in both networks: FLASHMAP (the map) and WGLC (WWLLN network). `test.py` does all of it, on strokes 2019-2025.

**FLASHMAP, ground strokes**

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times what is around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Lake Victoria, whole** | 88 | 12.17 | 156 | 5.15 | **2.36** | 2.21-2.53 | 7 of 7 |
| Lake Victoria, Tanzania's part | 45 | 11.02 | 88 | 4.24 | 2.60 | 2.38-2.82 | 7 of 7 |
| **Lake Tanganyika, whole** | 42 | 15.05 | 189 | 8.98 | **1.68** | 1.61-1.77 | 7 of 7 |
| **Lake Malawi (Nyasa), whole** | 40 | 10.49 | 179 | 5.26 | **1.99** | 1.80-2.18 | 7 of 7 |
| Lake Rukwa | 3 | 7.95 | 55 | 5.49 | 1.45 | 1.27-1.60 | 7 of 7 |
| Shore: land within 25 km of Lake Victoria | 62 | 5.21 | 110 | 4.42 | 1.18 | 1.15-1.21 | 7 of 7 |
| Shore, Tanzanian side | 34 | 4.16 | 53 | 3.94 | 1.06 | 0.99-1.11 | 6 of 7 |
| Coast: Tanzania's land within 50 km of the sea, against 50-150 km | 38 | 2.33 | 117 | 3.13 | 0.75 | 0.67-0.85 | 0 of 7 |
| Coast, north of 7 S | 16 | 1.35 | 48 | 1.90 | 0.71 | 0.61-0.81 | 0 of 7 |
| Coast, south of 7 S | 22 | 3.06 | 69 | 3.99 | 0.77 | 0.67-0.89 | 1 of 7 |
| Coast control: land 50-100 km from the sea, against 100-200 km | 62 | 3.03 | 114 | 3.28 | 0.92 | 0.85-1.00 | 2 of 7 |
| Sea within 50 km of the coast, against the land within 50 km of the sea | 41 | 1.74 | 38 | 2.33 | 0.75 | 0.64-0.88 | 1 of 7 |
| Unguja (Zanzibar) | 2 | 1.37 | 49 | 0.99 | 1.38 | 0.94-1.93 | 5 of 7 |
| Pemba | 2 | 1.06 | 57 | 0.74 | 1.42 | 1.18-1.66 | 6 of 7 |
| Mafia | 2 | 2.16 | 52 | 1.47 | 1.47 | 1.14-1.96 | 7 of 7 |
| Kilimanjaro (Kibo summit) | 2 | 0.69 | 83 | 0.91 | 0.75 | 0.61-0.88 | 0 of 7 |
| Dar es Salaam | 2 | 1.58 | 37 | 2.33 | 0.68 | 0.51-0.81 | 0 of 7 |
| Dodoma | 2 | 1.50 | 79 | 1.54 | 0.97 | 0.86-1.08 | 2 of 7 |
| Mwanza | 1 | 4.09 | 52 | 4.05 | 1.01 | 0.78-1.36 | 2 of 7 |
| Arusha | 2 | 1.37 | 82 | 1.06 | 1.29 | 1.14-1.42 | 6 of 7 |
| Mbeya | 2 | 2.13 | 81 | 4.76 | 0.45 | 0.40-0.50 | 0 of 7 |
| All five cities together | 9 | 1.92 | 331 | 2.69 | 0.71 | 0.64-0.82 | 0 of 7 |

**WGLC, same cells and years**

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times what is around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Lake Victoria, whole** | 88 | 1.01 | 156 | 0.31 | **3.24** | 3.01-3.44 | 7 of 7 |
| Lake Victoria, Tanzania's part | 45 | 0.86 | 88 | 0.23 | 3.78 | 3.40-4.20 | 7 of 7 |
| **Lake Tanganyika, whole** | 42 | 1.52 | 189 | 0.69 | **2.19** | 2.11-2.28 | 7 of 7 |
| **Lake Malawi (Nyasa), whole** | 40 | 1.13 | 179 | 0.43 | **2.66** | 2.46-2.94 | 7 of 7 |
| Lake Rukwa | 3 | 0.76 | 55 | 0.45 | 1.71 | 1.55-1.85 | 7 of 7 |
| Shore: land within 25 km of Lake Victoria | 62 | 0.34 | 110 | 0.24 | 1.43 | 1.38-1.48 | 7 of 7 |
| Shore, Tanzanian side | 34 | 0.22 | 53 | 0.21 | 1.07 | 0.97-1.17 | 5 of 7 |
| Coast: Tanzania's land within 50 km of the sea, against 50-150 km | 38 | 0.23 | 117 | 0.24 | 0.98 | 0.87-1.08 | 2 of 7 |
| Coast, north of 7 S | 16 | 0.11 | 48 | 0.11 | 1.06 | 0.82-1.29 | 4 of 7 |
| Coast, south of 7 S | 22 | 0.32 | 69 | 0.33 | 0.98 | 0.89-1.07 | 2 of 7 |
| Coast control: land 50-100 km from the sea, against 100-200 km | 62 | 0.23 | 114 | 0.26 | 0.87 | 0.79-0.98 | 1 of 7 |
| Sea within 50 km of the coast, against the land within 50 km of the sea | 41 | 0.24 | 38 | 0.23 | 1.05 | 0.90-1.26 | 3 of 7 |
| Unguja (Zanzibar) | 2 | 0.14 | 49 | 0.13 | 1.06 | 0.59-1.60 | 3 of 7 |
| Pemba | 2 | 0.11 | 57 | 0.10 | 1.12 | 0.83-1.46 | 4 of 7 |
| Mafia | 2 | 0.35 | 52 | 0.23 | 1.52 | 1.12-2.06 | 6 of 7 |
| Kilimanjaro (Kibo summit) | 2 | 0.03 | 83 | 0.04 | 0.80 | 0.59-1.07 | 3 of 7 |
| Dar es Salaam | 2 | 0.13 | 37 | 0.18 | 0.71 | 0.50-0.97 | 2 of 7 |
| Dodoma | 2 | 0.04 | 79 | 0.07 | 0.60 | 0.41-0.75 | 0 of 7 |
| Mwanza | 1 | 0.21 | 52 | 0.18 | 1.19 | 0.82-1.51 | 4 of 7 |
| Arusha | 2 | 0.05 | 82 | 0.03 | 1.41 | 1.19-1.65 | 6 of 7 |
| Mbeya | 2 | 0.13 | 81 | 0.36 | 0.36 | 0.27-0.43 | 0 of 7 |
| All five cities together | 9 | 0.10 | 331 | 0.16 | 0.62 | 0.55-0.69 | 0 of 7 |

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from what is around it with nothing special there.
- For Kilimanjaro and the cities, the same test on 1,000 random places on Tanzania's land (points drawn evenly over it). The middle one is at 0.95 here and 0.94 in WGLC. One in twenty is at 1.38 or more (WGLC 1.33), one in twenty at 0.59 or less (WGLC 0.49).
- For each lake, the same test on 1,000 random round patches of land with as many km² as the lake, centred on random points on Tanzania's land. For the whole of Lake Victoria (radius 147 km) one patch in twenty is at 1.25 or more here and 1.24 or more in WGLC; for Tanzania's part (105 km) 1.27 and 1.26; for Lake Tanganyika (101 km) 1.26 and 1.26; for Lake Malawi (98 km) 1.31 and 1.27; for Lake Rukwa (27 km) 1.32 and 1.33.
- For the shore, around 1,000 random round patches of land as large as Lake Victoria (radius 147 km): the land 0 to 25 km outside the patch against the land 50 to 100 km outside it. One in twenty is at 1.20 or more here, 1.19 or more in WGLC. A round patch has far less edge than the lake, so this control is rough.
- For the coast, the control is the coast test moved inland (in the tables above): the land 50 to 100 km from the sea against the land 100 to 200 km from it.
- For the islands, 1,000 made-up islands: random points at sea 30 to 80 km from the nearest land cell centre (the real islands' middles are 42 to 75 km from it) and not within 50 km of a real island, with the same test. The middle one is at 1.10 here and 1.12 in WGLC: sea near land is a little brighter than sea further out. One in twenty is at 1.55 or more (WGLC 1.58).

| Place | FLASHMAP | Random as far, same side | WGLC | Random as far, same side |
|---|---|---|---|---|
| Lake Victoria, whole | 2.36 | 0 of 1000 | 3.24 | 0 of 1000 |
| Lake Victoria, Tanzania's part | 2.60 | 0 of 1000 | 3.78 | 0 of 1000 |
| Lake Tanganyika, whole | 1.68 | 0 of 1000 | 2.19 | 0 of 1000 |
| Lake Malawi (Nyasa), whole | 1.99 | 0 of 1000 | 2.66 | 0 of 1000 |
| Lake Rukwa | 1.45 | 26 of 1000 | 1.71 | 7 of 1000 |
| Shore within 25 km of Lake Victoria | 1.18 | 62 of 1000 | 1.43 | 1 of 1000 |
| Shore, Tanzanian side | 1.06 | 236 of 1000 | 1.07 | 196 of 1000 |
| Unguja (Zanzibar) | 1.38 | 148 of 1000 | 1.06 | 617 of 1000 |
| Pemba | 1.42 | 126 of 1000 | 1.12 | 506 of 1000 |
| Mafia | 1.47 | 90 of 1000 | 1.52 | 77 of 1000 |
| Kilimanjaro | 0.75 | 156 of 1000 | 0.80 | 282 of 1000 |
| Dar es Salaam | 0.68 | 93 of 1000 | 0.71 | 174 of 1000 |
| Dodoma | 0.97 | 547 of 1000 | 0.60 | 90 of 1000 |
| Mwanza | 1.01 | 394 of 1000 | 1.19 | 152 of 1000 |
| Arusha | 1.29 | 94 of 1000 | 1.41 | 28 of 1000 |
| Mbeya | 0.45 | 10 of 1000 | 0.36 | 10 of 1000 |
| All five cities together | 0.71 | 117 of 1000 | 0.62 | 105 of 1000 |

**Reading:**
- **Lake Victoria gets well over twice the ground lightning of the land around it:** 2.36 times here and 3.24 in WGLC, in every one of the seven years, and no random patch of land does as much in either network. Tanzania's part alone shows it even more (2.60, WGLC 3.78), against land that is darker (4.24 per km² a year, WGLC 0.23).
- **Lakes Tanganyika and Malawi give exactly the figures of the Zambia and Malawi pull requests.** Lake Tanganyika: 42 cells, 189 land cells around, 1.68 here and 2.19 in WGLC (`countries/ZM`: the same). Lake Malawi: 40 cells, 179 land cells around, 1.99 and 2.66 (`countries/MW`: the same). Only the ranges differ by up to 0.02, because the resampling draws differ. So this script reads the data the same way. Both lakes are far above any random patch in both networks.
- **Lake Rukwa is brighter too,** 1.45 here and 1.71 in WGLC, every year, but on only three cells, and 26 random patches in 1,000 do as much here (7 in WGLC). A weak sign.
- **Lake Victoria's shore is brighter in WGLC, much less here.** The land within 25 km of the lake has 1.18 times the land 50 to 100 km away here (62 random patches' edges in 1,000 do as much) and 1.43 in WGLC (1 in 1,000). On the Tanzanian side alone it shows nothing (1.06 and 1.07; about one random patch in five does as much). So the brighter shore of the whole lake comes from its other sides, in Uganda and Kenya, which are not tested alone.
- **The coast is darker than the inland in this grid only.** Tanzania's land within 50 km of the sea has 0.75 times the land 50 to 150 km in, in the north and the south alike (0.71 and 0.77), and in no year above 1; the same test moved inland gives 0.92. In WGLC the coast shows nothing (0.98), against 0.87 for the test moved inland. The sea by the coast is darker than the coast here (0.75), not in WGLC (1.05). The networks disagree, so the coast is not shown to differ.
- **The islands show nothing firm.** All three are a little brighter than the sea around them (Unguja 1.38, Pemba 1.42, Mafia 1.47 here), but so is a typical made-up island near the coast (1.10), and one in eight or more is as bright for Unguja and Pemba; WGLC finds Unguja and Pemba no different (1.06 and 1.12). Mafia is the closest to standing out (90 of 1000 here, 77 in WGLC), not enough.
- **Kilimanjaro shows nothing.** The two cells around the summit have 0.69 strokes per km² a year here, 0.75 times the land 50 to 150 km around, but one random place in six is as dark (WGLC 0.80, more than one in four). The mountain sits in the darkest part of the country (see `quality.md`).
- **Of the cities, only Mbeya stands out, and darker, not brighter.** Mbeya's cells have 0.45 times the land around here and 0.36 in WGLC, every year, and only 10 random places in 1,000 are as dark in either network. The others show nothing: Dar es Salaam 0.68 (93 of 1000), Dodoma 0.97, Mwanza 1.01; Arusha is a little brighter than the land around it in WGLC (1.41, 28 of 1000) but not clearly here (1.29, 94 of 1000). The networks disagree on Dodoma (0.97 here, 0.60 in WGLC).

**What could mislead:**
- **The test cannot say why the lakes are bright.** The water itself, winds between lake and land by night and by day, the hills along the shores, or networks seeing water and land differently could all play a part. Both networks find it, so it is not one network's doing; but both locate strokes from radio waves, which travel differently over water and land. WGLC finds the lakes brighter than this grid does, and it sees the bright west and south relatively better than the dark north-east (see `quality.md`). Days are UTC days, so storms at night over the lake and in the afternoon over land cannot be told apart.
- **Mbeya is not shown to be the cause of its dark cells.** It lies on high ground between bright areas: the north end of Lake Malawi and the Rukwa valley are within its "land around" (4.76 strokes per km² a year there). The map shows a dark band wider than the city around it. A dark highland next to bright lowlands would give the same figure.
- **Arusha's "land around" takes in the very dark Maasai steppe and the area west of it,** where the two networks disagree most (see `quality.md`), so its small brightness could come from what is around it.
- **The islands' cells are mostly sea,** and two cells each are few. Their "sea around" lies between the island and the open ocean, partly in the channel by the mainland. The made-up islands are matched only by distance from land.
- **The coast cells hold some sea,** and the two networks see the sea and the coast differently here; the test cannot say which is right.
- **The "land around" is not plain land:** for Lake Victoria it takes in the bright Ugandan and Kenyan shores as well as the darker Tanzanian side. A different ring would give a different figure.
- **Lake cells are big.** Only the cells whose centre is on the water count, and cells by the shore hold land. `test.py` counts 69 lake cells inside Tanzania's border because it takes out every lake in Natural Earth (also Eyasi, Natron and Manyara), `check.py` 66 (only the big lakes).
- **The drift between the networks from 2022 and the late 2025 shortfall** (see `quality.md`) change both networks' totals, but each test compares places inside the same network and the same years, so they change little here.
- **Seven years,** and one network for the map.

Lakes: Natural Earth, public domain, https://www.naturalearthdata.com . City centres and Kilimanjaro's summit: typed in by hand, to a hundredth of a degree. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
