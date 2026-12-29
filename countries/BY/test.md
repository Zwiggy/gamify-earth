# Belarus: what does lightning prefer?
The map's source is a grid of 28 km cells and cannot see a mast. But Finland's open service locates single strokes over Belarus. It hears the north-west much better than the south-east (quality.md), which rules it out for the map, but not for this test: here each stroke is compared only with itself, moved a few kilometres.

**Method:** take the structures of 100 m or more that have a height in OpenStreetMap (`osm-sites.csv`, 70 of them). Those within 300 m of each other count as one site. Count the ground strokes near them, move every stroke 3-8 km in a random direction and count again, 100 times. 1.00 means no different from chance. The ranges (95 %) come from resampling whole storm days 2,000 times. Strokes: 2,328,363 in the box around Belarus, May to September 2014-2026. `masts.py` does it, `fmi.py` fetches the strokes.

| Near | Sites | Strokes | By chance | Times chance | Range |
|---|---|---|---|---|---|
| 150 m or more, within 300 m | 45 | 208 | 101.1 | 2.06 | 1.69-2.44 |
| 150 m or more, 300 m to 1 km away | 45 | 773 | 618.6 | 1.25 | 1.12-1.37 |
| 150 m or more, 1 to 2 km away | 45 | 1875 | 1754.6 | 1.07 | 0.98-1.15 |
| 150 m or more, 2 to 3 km away | 45 | 2813 | 2798.3 | 1.01 | 0.94-1.06 |
| 300 m or more, within 300 m | 8 | 84 | 17.9 | 4.68 | 3.17-6.62 |
| 150 to 300 m, within 300 m | 22 | 74 | 45.5 | 1.63 | 1.23-2.09 |
| 100 to 150 m, within 300 m | 13 | 19 | 22.8 | 0.84 | 0.44-1.27 |
| the antenna field at Vileyka, within 300 m | 18 | 56 | 46.7 | 1.20 | 0.77-1.69 |
| 150 m or more without Vileyka, within 300 m | 27 | 152 | 57.3 | 2.65 | 2.10-3.24 |
| 150 m or more without Vileyka, 1 to 2 km away | 27 | 1734 | 1597.2 | 1.09 | 1.00-1.17 |
| 150 m or more, north of 53.7 N, within 300 m | 33 | 187 | 89.5 | 2.09 | 1.67-2.55 |
| 150 m or more, south of 53.7 N, within 300 m | 12 | 21 | 13.1 | 1.61 | 0.97-2.36 |
| 150 m or more, stated error 2 km or less, within 300 m | 45 | 119 | 58.2 | 2.04 | 1.50-2.65 |
| 150 m or more, 2014-2019, within 300 m | 45 | 105 | 47.3 | 2.22 | 1.60-2.87 |
| 150 m or more, 2020-2026, within 300 m | 45 | 103 | 57.1 | 1.81 | 1.37-2.28 |

**Reading:**
- **Tall masts draw lightning in Belarus, and the taller the more.** Masts of 300 m or more get 4.7 times chance, 150 to 300 m 1.6 times, and 100 to 150 m nothing that can be seen.
- **It is the mast, not the place.** The extra is strongest within 300 m, weaker out to 1 km and gone by 2 to 3 km. A hill, a town or a storm path would light up the outer rings too.
- **It holds in both halves of the period,** and in the north. In the south there are only 12 sites and 21 strokes, and the range includes 1.
- **The antenna field at Vileyka is a case of its own.** Its 18 masts of 270 and 305 m stand together over a few square kilometres. They get only 1.2 times chance, and the range includes 1. One reason may be the method: moved strokes often land by another mast of the same field. Without it the other 27 sites give 2.65.

**What could mislead:**
- **The strokes are not exact here.** The middle stated error is 2.2 km, against 0.5 km in Latvia. So most strokes that hit a mast are placed somewhere else, and these numbers are too low, not too high. Latvia, with the same network, gives 5.0 for masts of 150 m or more. Too few strokes over Belarus have a stated error of 0.5 km or less to repeat the test with those only; with 2 km or less the result is the same (2.04).
- **The list has gaps.** Only structures with a height in OpenStreetMap are in it, and only today's: a mast built after 2014 was not there the whole time.
- **Strokes, not flashes.** One flash can give several strokes at the same spot. Resampling whole days allows for that in the ranges.
- Nothing was tested about the ground itself: rivers, bogs or rock.

Structures: OpenStreetMap contributors, ODbL 1.0, https://www.openstreetmap.org/copyright , fetched 2026-12-29. Strokes: Finnish Meteorological Institute, CC BY 4.0, processed.
