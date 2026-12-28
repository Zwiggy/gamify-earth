# Myanmar: what does lightning prefer?
The data is a count per day in cells of about 28 km (25 to 27 km east-west in Myanmar), so it cannot see a mast. It can see things 30 km wide or more. So the test asks: does Myanmar's coast get a different amount of lightning from the land further in and from the sea, do its islands stand out from the sea, is the dry zone different from the land around it, and do its biggest cities get a different amount from the land around them? Natural Earth's lakes file has no lake in Myanmar (Inle and Indawgyi are not in it), so no lake could be tested.

**Method:** land is any cell whose centre is in Myanmar or a neighbour (Bangladesh, India, China, Laos, Thailand, Bhutan, Nepal, Malaysia) and not on a lake; sea is every other cell, and sea cells never count as land. The coast is Myanmar's land cells whose centre is within 50 km of a sea cell, split in three: Rakhine (west of 94.5 E), the Irrawaddy delta (94.5 to 97 E, south of 17.5 N) and Tanintharyi with Mon (east of 97 E, south of 16.75 N). Each is compared with the land cells further in (more than 50 km from the sea) within 150 km of it, and with the sea cells within 50 km. A coast cell can be partly sea, so the coasts are also tested with only the cells whose four corners are on land. Islands: the cells whose centre is on an island of Myanmar, against the sea within 100 km. The dry zone: Myanmar's cells between 94.25 and 96.5 E and 19.5 and 23 N, a box around Mandalay, Bagan and Magway (not the real edge of the dry zone), against the land within 150 km. A city: the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away. 1.00 means no different. The range (95 %) comes from resampling the seven years 2,000 times. `test.py` does all of it, on ground strokes 2019-2025.

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the area around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Rakhine coast against land further in | 25 | 5.47 | 135 | 4.74 | 1.15 | 0.94-1.41 | 4 of 7 |
| Rakhine coast, cells wholly on land, against land further in | 7 | 5.53 | 135 | 4.74 | 1.17 | 0.99-1.34 | 5 of 7 |
| Rakhine coast against sea within 50 km | 25 | 5.47 | 35 | 4.97 | 1.10 | 0.92-1.33 | 5 of 7 |
| Irrawaddy delta coast against land further in | 22 | 5.41 | 91 | 5.98 | 0.90 | 0.78-1.03 | 3 of 7 |
| Irrawaddy delta coast, cells wholly on land, against land further in | 12 | 5.52 | 91 | 5.98 | 0.92 | 0.77-1.06 | 4 of 7 |
| Irrawaddy delta coast against sea within 50 km | 22 | 5.41 | 24 | 4.80 | 1.13 | 0.97-1.28 | 5 of 7 |
| **Tanintharyi and Mon coast against land further in** | 37 | 11.69 | 134 | 8.05 | **1.45** | 1.34-1.57 | 7 of 7 |
| **Tanintharyi and Mon coast, cells wholly on land, against land further in** | 13 | 14.85 | 134 | 8.05 | **1.85** | 1.71-1.98 | 7 of 7 |
| Tanintharyi and Mon coast against sea within 50 km | 37 | 11.69 | 43 | 8.22 | 1.42 | 1.28-1.55 | 7 of 7 |
| All three coasts against land further in | 84 | 8.23 | 303 | 6.36 | 1.29 | 1.23-1.37 | 7 of 7 |
| All three coasts against sea within 50 km | 84 | 8.23 | 99 | 6.32 | 1.30 | 1.20-1.40 | 7 of 7 |
| Islands of Myanmar against sea within 100 km | 4 | 7.07 | 68 | 6.02 | 1.17 | 1.12-1.23 | 7 of 7 |
| The dry zone (box) against land within 150 km | 126 | 4.22 | 288 | 4.22 | 1.00 | 0.95-1.04 | 5 of 7 |
| Yangon | 3 | 7.72 | 55 | 6.05 | 1.27 | 1.10-1.44 | 6 of 7 |
| Mandalay | 3 | 4.49 | 84 | 4.14 | 1.09 | 0.89-1.33 | 5 of 7 |
| Naypyidaw | 2 | 5.99 | 86 | 4.19 | 1.43 | 1.21-1.64 | 6 of 7 |
| Mawlamyine | 1 | 8.74 | 57 | 8.73 | 1.00 | 0.80-1.21 | 4 of 7 |
| Taunggyi | 4 | 2.86 | 85 | 4.72 | 0.61 | 0.51-0.70 | 0 of 7 |
| All five cities together | 13 | 5.31 | 298 | 5.37 | 0.99 | 0.92-1.07 | 2 of 7 |

The coast has 11 more cells (river mouths and inlets further in) that fall in none of the three coasts; they are left out.

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from what is around it with nothing special there.
- **1,000 random places in Myanmar** (points drawn evenly over the country), with the city test: half come out between 0.82 and 1.23; one in twenty is at 1.57 or more, one in twenty at 0.53 or less. Lightning changes fast from place to place.
- **The dry zone's shape moved to 1,000 random places** in Myanmar (at least nine tenths of it on Myanmar's land; only 323 different places fit): the middle one is at 1.05, one in twenty at 0.67 or less, one in twenty at 1.35 or more.
- **1,000 made-up islands:** random places at sea at least 50 km from land, the sea within 25 km of the place against the sea within 100 km. The middle one is at 0.96; one in twenty is at 1.23 or more; the largest 1.84.

| Place | Times the area around | Control | As far from 1, same side |
|---|---|---|---|
| Rakhine coast, against land | 1.15 | random places | 344 of 1000 |
| Rakhine coast, wholly on land | 1.17 | random places | 322 of 1000 |
| Irrawaddy delta coast, against land | 0.90 | random places | 358 of 1000 |
| Irrawaddy delta coast, wholly on land | 0.92 | random places | 396 of 1000 |
| Tanintharyi and Mon coast, against land | 1.45 | random places | 97 of 1000 |
| Tanintharyi and Mon coast, wholly on land | 1.85 | random places | 19 of 1000 |
| All three coasts, against land | 1.29 | random places | 206 of 1000 |
| Rakhine coast, against sea | 1.10 | made-up islands | 165 of 1000 |
| Irrawaddy delta coast, against sea | 1.13 | made-up islands | 127 of 1000 |
| Tanintharyi and Mon coast, against sea | 1.42 | made-up islands | 11 of 1000 |
| All three coasts, against sea | 1.30 | made-up islands | 24 of 1000 |
| Islands of Myanmar, against sea | 1.17 | made-up islands | 90 of 1000 |
| The dry zone | 1.00 | the dry zone moved | 678 of 1000 at or above |
| Yangon | 1.27 | random places | 221 of 1000 |
| Mandalay | 1.09 | random places | 403 of 1000 |
| Naypyidaw | 1.43 | random places | 108 of 1000 |
| Mawlamyine | 1.00 | random places | 499 of 1000 |
| Taunggyi | 0.61 | random places | 80 of 1000 |
| All five cities together | 0.99 | random places | 489 of 1000 |

**The second network.** Everything was run again in WGLC (WWLLN network), on the same cells and years, with its own 1,000 random places (half between 0.77 and 1.28, one in twenty at 1.71 or more, one in twenty at 0.49 or less):

| Place (WGLC) | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the area around | Range | Years above 1 | Random places as far from 1 |
|---|---|---|---|---|---|---|---|---|
| Rakhine coast against land further in | 25 | 0.81 | 135 | 0.53 | 1.52 | 1.27-1.84 | 7 of 7 | 106 of 1000 |
| Rakhine coast, cells wholly on land | 7 | 0.80 | 135 | 0.53 | 1.51 | 1.33-1.71 | 7 of 7 | 108 of 1000 |
| Rakhine coast against sea within 50 km | 25 | 0.81 | 35 | 0.87 | 0.93 | 0.80-1.05 | 3 of 7 | |
| Irrawaddy delta coast against land further in | 22 | 0.53 | 91 | 0.57 | 0.93 | 0.81-1.05 | 4 of 7 | 405 of 1000 |
| Irrawaddy delta coast, cells wholly on land | 12 | 0.51 | 91 | 0.57 | 0.88 | 0.75-1.04 | 3 of 7 | 353 of 1000 |
| Irrawaddy delta coast against sea within 50 km | 22 | 0.53 | 24 | 0.73 | 0.73 | 0.65-0.81 | 0 of 7 | |
| **Tanintharyi and Mon coast against land further in** | 37 | 1.25 | 134 | 0.64 | **1.95** | 1.86-2.06 | 7 of 7 | 18 of 1000 |
| **Tanintharyi and Mon coast, cells wholly on land** | 13 | 1.44 | 134 | 0.64 | **2.25** | 2.17-2.32 | 7 of 7 | 9 of 1000 |
| Tanintharyi and Mon coast against sea within 50 km | 37 | 1.25 | 43 | 1.47 | 0.85 | 0.78-0.92 | 1 of 7 | |
| All three coasts against land further in | 84 | 0.93 | 303 | 0.59 | 1.59 | 1.50-1.71 | 7 of 7 | 76 of 1000 |
| All three coasts against sea within 50 km | 84 | 0.93 | 99 | 1.10 | 0.85 | 0.78-0.91 | 0 of 7 | |
| Islands of Myanmar against sea within 100 km | 4 | 1.27 | 68 | 1.17 | 1.09 | 1.01-1.18 | 6 of 7 | |
| The dry zone (box) | 126 | 0.49 | 288 | 0.51 | 0.96 | 0.88-1.01 | 3 of 7 | |
| Yangon | 3 | 0.59 | 55 | 0.61 | 0.97 | 0.73-1.22 | 2 of 7 | 453 of 1000 |
| Mandalay | 3 | 0.53 | 84 | 0.51 | 1.04 | 0.84-1.24 | 4 of 7 | 484 of 1000 |
| Naypyidaw | 2 | 0.63 | 86 | 0.43 | 1.45 | 1.20-1.75 | 6 of 7 | 128 of 1000 |
| Mawlamyine | 1 | 1.20 | 57 | 0.79 | 1.52 | 1.40-1.64 | 7 of 7 | 106 of 1000 |
| Taunggyi | 4 | 0.28 | 85 | 0.53 | 0.53 | 0.44-0.62 | 0 of 7 | 66 of 1000 |
| All five cities together | 13 | 0.54 | 298 | 0.56 | 0.96 | 0.87-1.09 | 2 of 7 | 439 of 1000 |

**Reading:**
- **The Tanintharyi and Mon coast gets more lightning than the land further in, in both networks.** 1.45 times here, 1.85 on cells wholly on land, every year; WGLC finds more still, 1.95 and 2.25. Few random places do as much (97 and 19 of 1000 here, 18 and 9 in WGLC). The busiest cells of the whole country are on this coast (see `quality.md`).
- **The Rakhine coast: the networks disagree.** WGLC finds it 1.52 times the land further in, every year; this grid only 1.15, in four years of seven. In both, about one random place in ten or more does as much, so it is not shown.
- **The Irrawaddy delta coast shows nothing:** 0.90 here, 0.93 in WGLC, and a third or more of the random places are as low.
- **Coast against sea: the networks disagree.** Here the coast as a whole has 1.30 times the strokes of the sea within 50 km, and the Tanintharyi coast 1.42, more than all but 24 and 11 of 1,000 made-up islands do. WGLC finds the opposite: the coast has less than the sea next to it (0.85 for all three, 0.73 off the delta, 0.85 off Tanintharyi). So whether land beats sea here depends on the network, and this test cannot say which is right. The islands (1.17 here, 1.09 in WGLC, only four cells) are not shown: 90 of 1,000 made-up islands do as much.
- **The dry zone is no darker than the land around it:** 1.00 here and 0.96 in WGLC, and two thirds of the moved shapes are at 1.00 or more. The whole country is fairly dark in the middle; the dry zone has 4.22 strokes per km² a year, the land within 150 km of it the same.
- **No city stands out.** Yangon (1.27) and Mandalay (1.09) are above 1 here but not in WGLC (0.97, 1.04), and a fifth or more of the random places do as much. Naypyidaw is 1.43 here and 1.45 in WGLC, above 1 in six years of seven, but about one random place in eight to ten does as much: not shown. Mawlamyine is 1.00 here and 1.52 in WGLC: the networks disagree. Taunggyi is darker than the land around it in both (0.61 and 0.53, no year above 1), and 80 and 66 of 1,000 random places are as low: weak.

**What could mislead:**
- **The test does not show why the Tanintharyi coast is bright.** The narrow tail lies between the Andaman Sea and the Tenasserim hills, and much of the "land further in" is across the hills in Thailand. The hills, the sea breeze, the storms of April before the monsoon (the southern tail's busiest month in both networks, see `quality.md`) or something else could explain it.
- **The two networks see land and sea differently here.** That is a property of the networks as much as of the weather: one of them may find strokes over the sea more easily than the other.
- **Coast cells still hold some sea,** even "wholly on land" cells sit beside it, and the split into three coasts by longitude and latitude is rough.
- **Taunggyi sits high on the Shan plateau, beside lower land to the west.** Its "land around" mixes both, so the height of the land could explain the dark cells as well as anything about the town.
- **Naypyidaw is a new, spread-out capital;** its two cells hold mostly countryside.
- **The dry zone box is not the real dry zone,** and the moved shapes overlap: only 323 different places fit in Myanmar.
- **One to four cells per city.** A city centre can sit near a cell's edge, and the cells also hold countryside.
- **Seven years,** and one network for the map.

Lakes: Natural Earth, public domain, https://www.naturalearthdata.com . City centres: typed in by hand, to a hundredth of a degree. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
