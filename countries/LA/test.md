# Laos: what does lightning prefer?
The data is a count per day in cells of about 28 km, so it cannot see a mast. It can see things 30 km wide or more. So the test asks three things: do Laos's larger towns get a different amount of lightning from the land around them, does the Nam Ngum reservoir, and does the Mekong lowland along the border with Thailand get a different amount from the land further east?

**Method:** for a town, take the cells whose centre is within 25 km of the town centre and compare strokes per km² with the land cells 50 to 150 km away. For the reservoir, take the cells on the water and compare with the land cells within 100 km. For the Mekong, take the rows of cells between 14 N and 17.5 N, where the border with Thailand runs north to south, mostly along the river, with Thailand to the west. Compare the cells in Laos whose centre is within 30 km of Thailand with the land cells in Laos, Vietnam or Cambodia 60 to 150 km from Thailand, in the same rows and east of the strip. The Thai bank is done the same way: cells in Thailand within 30 km of Laos, against the same land to the east. 1.00 means no different. Land is any cell whose centre is in Laos, Thailand, Vietnam, Cambodia, China or Myanmar and not on a lake, because the land around a border town lies partly in the next country. The range (95 %) comes from resampling the seven years 2,000 times. `test.py` does all of it, on ground strokes 2019-2025.

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Vientiane | 2 | 12.71 | 86 | 12.87 | 0.99 | 0.87-1.11 | 3 of 7 |
| Luang Prabang | 1 | 6.48 | 87 | 7.51 | 0.86 | 0.80-0.93 | 1 of 7 |
| Savannakhet | 4 | 12.09 | 84 | 13.92 | 0.87 | 0.82-0.92 | 0 of 7 |
| Pakse | 2 | 12.75 | 85 | 15.05 | 0.85 | 0.77-0.92 | 0 of 7 |
| All four towns together | 9 | 11.76 | 302 | 12.15 | 0.97 | 0.92-1.01 | 3 of 7 |
| Nam Ngum reservoir, cells with their centre on it | 0 | - | - | - | - | - | - |
| Nam Ngum reservoir, cells at least a quarter water | 1 | 14.62 | 44 | 12.37 | 1.18 | 1.09-1.29 | 7 of 7 |

**Nam Ngum is narrow.** It is in Natural Earth's lakes, but no cell has its centre on it. So it was also tested with the cells at least a quarter covered by it (measured on 10 by 10 points in each cell). Only one cell qualifies, and it is 52 % water.

**The control, and it decides the reading.** The ranges above only cover the difference between years. A place can differ from the land around it with no town there at all. So the town test was run on 1,000 random places in Laos (points drawn evenly over the country). The middle one is at 0.93, half are between 0.81 and 1.07; one in twenty is at 1.39 or more, one in twenty at 0.61 or less.

| Place | Random places as far from 1, same side |
|---|---|
| Vientiane (0.99) | 619 of 1000 |
| Luang Prabang (0.86) | 361 of 1000 |
| Savannakhet (0.87) | 370 of 1000 |
| Pakse (0.85) | 334 of 1000 |
| All four towns together (0.97) | 578 of 1000 |
| Nam Ngum, cells at least a quarter water (1.18) | 129 of 1000 |

**The Mekong lowland**, 14 rows of cells between 14 N and 17.5 N, in both networks:

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Lao bank: Laos within 30 km of Thailand, against land 60-150 km east | 16 | 14.51 | 49 | 15.08 | 0.96 | 0.89-1.05 | 3 of 7 |
| The same, land to the east in Laos only | 16 | 14.51 | 45 | 15.30 | 0.95 | 0.87-1.03 | 3 of 7 |
| Thai bank: Thailand within 30 km of Laos, against the same land to the east | 19 | 12.84 | 49 | 15.08 | 0.85 | 0.79-0.92 | 0 of 7 |
| WGLC: Lao bank against land 60-150 km east | 16 | 1.65 | 49 | 1.55 | 1.07 | 0.95-1.17 | 5 of 7 |
| WGLC: the same, land to the east in Laos only | 16 | 1.65 | 45 | 1.57 | 1.05 | 0.94-1.15 | 4 of 7 |
| WGLC: Thai bank against the same land to the east | 19 | 1.34 | 49 | 1.55 | 0.86 | 0.77-0.95 | 1 of 7 |

Strokes per km² a year by distance from the border, in the same rows (for Laos, only cells from the strip eastward):

| Side | Distance from the border, km | Cells | FLASHMAP | WGLC |
|---|---|---|---|---|
| Thailand | 180-210 | 32 | 10.94 | 1.00 |
| Thailand | 150-180 | 29 | 10.46 | 1.00 |
| Thailand | 120-150 | 31 | 10.98 | 1.07 |
| Thailand | 90-120 | 36 | 11.43 | 1.10 |
| Thailand | 60-90 | 32 | 11.97 | 1.12 |
| Thailand | 30-60 | 26 | 12.58 | 1.21 |
| Thailand | 0-30 | 19 | 12.84 | 1.34 |
| Laos and beyond | 0-30 | 16 | 14.51 | 1.65 |
| Laos and beyond | 30-60 | 18 | 14.92 | 1.70 |
| Laos and beyond | 60-90 | 17 | 15.90 | 1.75 |
| Laos and beyond | 90-120 | 16 | 15.25 | 1.54 |
| Laos and beyond | 120-150 | 16 | 14.05 | 1.35 |
| Laos and beyond | 150-180 | 15 | 17.82 | 1.70 |
| Laos and beyond | 180-210 | 15 | 21.56 | 2.02 |

**Reading: this shows nothing for the towns, the reservoir or the Lao bank.**
- **No town stands out.** All four are at or below the land around them, but so are most random places: the middle random place is at 0.93, and a third or more of them are as low as each town. Luang Prabang, Savannakhet and Pakse are below 1 in six or seven of the seven years, yet that is what an ordinary place in Laos does in this test.
- **Vientiane, the largest town, is at 0.99**, above 1 in three of the seven years.
- **Nam Ngum (1.18) is above 1 in all seven years,** but one random place in eight does as much, and it rests on one cell that is half land. Not shown.
- **The Mekong lowland on the Lao side is not different from the land further east.** FLASHMAP finds 0.96, WGLC 1.07; both ranges cover 1, and the two networks do not even agree on the side.
- **What both networks do show is a slope from west to east.** Across Thailand strokes rise towards the Mekong, they are higher again on the Lao side, dip a little 120 to 150 km from the border and are highest 150 to 210 km east, on the Annamite range and the Vietnamese border. The Thai bank is at 0.85 and 0.86 of the land east of the strip in the two networks. So the Mekong lowland is not a dip or a peak of its own; it lies on a slope that runs across both countries.

**What could mislead:**
- **The control is for places 50 km wide,** not for strips 30 km wide and a few hundred km long. For the Mekong the check is the second network instead, as for Madagascar's coasts. It does not support a Lao bank effect.
- **The step at the border.** In both networks the first 30 km in Laos are brighter than the first 30 km in Thailand (14.51 against 12.84 here, 1.65 against 1.34 in WGLC). A cell of 28 km straddles the river, so a near cell on either side holds land from both banks; why there is a step was not tested.
- **Towns on the Mekong.** Vientiane, Savannakhet and Pakse are on the river, with the darker Thai side to the west and the brighter east beyond. Their "land around" mixes both, so a town effect could be hidden by that mix. Vientiane and Savannakhet have Thai towns just across the river (Nong Khai, Mukdahan), which can fall in the same cells.
- **One to four cells per town.** A town centre can sit near a cell's edge, and the cells also hold countryside.
- **Seven years,** and one network for the map.

Lakes and reservoirs: Natural Earth, public domain, https://www.naturalearthdata.com . Town centres: typed in by hand, to a hundredth of a degree. Borders: Natural Earth, as in `data/borders.json`. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
