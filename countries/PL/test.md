# Poland: what does lightning prefer?
The map's source is a grid of 28 km cells and cannot see a mast. But Finland's open service locates single strokes over the northern half of Poland. It hears the north-east much better than the rest (`quality.md`), which rules it out for the map, but not for this test: here each stroke is compared only with itself, moved a few kilometres.

**Method:** take the structures of 100 m or more that have a height in OpenStreetMap (`osm-sites.csv`, 379 of them, 264 of them chimneys). Those within 300 m of each other count as one site. Count the ground strokes near them, move every stroke 3-8 km in a random direction and count again, 100 times. 1.00 means no different from chance. The ranges (95 %) come from resampling whole storm days 2,000 times. Strokes: 1,276,450 in the box around Poland, May to September 2014-2026. `masts.py` does it, `fmi.py` fetches the strokes.

**Strokes with a stated error of 0.5 km or less:**

| Near | Sites | Strokes | By chance | Times chance | Range |
|---|---|---|---|---|---|
| 150 m or more, within 300 m | 111 | 64 | 9.5 | 6.72 | 3.89-10.34 |
| 150 m or more, 300 m to 1 km away | 111 | 140 | 88.0 | 1.59 | 1.23-1.95 |
| 150 m or more, 1 to 2 km away | 111 | 378 | 287.2 | 1.32 | 1.14-1.49 |
| 150 m or more, 2 to 3 km away | 111 | 574 | 485.6 | 1.18 | 1.02-1.34 |
| 300 m or more, within 300 m | 20 | 47 | 4.2 | 11.11 | 5.67-19.76 |
| 150 to 300 m, within 300 m | 88 | 16 | 4.9 | 3.25 | 1.52-5.12 |
| 100 to 150 m, within 300 m | 157 | 22 | 9.3 | 2.36 | 0.81-3.95 |
| masts and towers of 150 m or more, within 300 m | 40 | 55 | 5.5 | 9.98 | 5.42-16.77 |
| chimneys of 150 m or more, within 300 m | 67 | 9 | 3.5 | 2.59 | 0.83-4.74 |
| 150 m or more, north of 53 N, within 300 m | 24 | 60 | 7.7 | 7.78 | 4.59-11.84 |
| 150 m or more, south of 53 N, within 300 m | 87 | 4 | 1.4 | 2.92 | 0.70-6.25 |
| 150 m or more, 2014-2019, within 300 m | 111 | 22 | 5.0 | 4.44 | 2.41-6.69 |
| 150 m or more, 2020-2026, within 300 m | 111 | 42 | 3.8 | 10.91 | 4.94-20.00 |

**All strokes** (the middle stated error is 1.4 km):

| Near | Sites | Strokes | By chance | Times chance | Range |
|---|---|---|---|---|---|
| 150 m or more, within 300 m | 111 | 191 | 68.8 | 2.78 | 2.23-3.35 |
| 150 m or more, 300 m to 1 km away | 111 | 821 | 619.0 | 1.33 | 1.20-1.46 |
| 150 m or more, 1 to 2 km away | 111 | 2212 | 1983.4 | 1.12 | 1.03-1.19 |
| 150 m or more, 2 to 3 km away | 111 | 3323 | 3279.0 | 1.01 | 0.96-1.07 |
| 300 m or more, within 300 m | 20 | 102 | 16.7 | 6.11 | 4.22-8.34 |
| 150 to 300 m, within 300 m | 88 | 86 | 49.8 | 1.73 | 1.36-2.11 |
| 100 to 150 m, within 300 m | 157 | 94 | 70.6 | 1.33 | 0.99-1.72 |
| masts and towers of 150 m or more, within 300 m | 40 | 145 | 33.8 | 4.29 | 3.26-5.47 |
| chimneys of 150 m or more, within 300 m | 67 | 44 | 33.7 | 1.31 | 0.92-1.73 |
| 150 m or more, north of 53 N, within 300 m | 24 | 124 | 25.9 | 4.80 | 3.58-6.23 |
| 150 m or more, south of 53 N, within 300 m | 87 | 67 | 43.8 | 1.53 | 1.16-1.93 |
| 150 m or more, 2014-2019, within 300 m | 111 | 84 | 29.7 | 2.83 | 2.16-3.48 |
| 150 m or more, 2020-2026, within 300 m | 111 | 107 | 40.0 | 2.67 | 1.96-3.54 |

**Reading:**
- **Tall masts draw lightning in Poland, and the taller the more.** Among the well-placed strokes, structures of 150 m or more get 6.7 times chance; those of 300 m or more 11 times, 150 to 300 m 3.3 times.
- **It is mostly the mast.** The extra falls off fast: 6.7 within 300 m, 1.6 out to 1 km, 1.3 and 1.2 in the next two rings. With all strokes it is gone by 2 to 3 km (1.01). The small rest among the well-placed strokes may be strokes placed a little wrong, or storms that favour those places.
- **Masts and towers, not chimneys.** Masts and towers of 150 m or more get 10 times chance. Chimneys that tall show no clear effect: 2.6 with a range from 0.8 to 4.7, and 1.3 with all strokes. But most of them stand in the south, where Finland's network hears little, and the tallest structures are mostly masts, so this is not a fair race.
- **It is a result about the north.** 60 of the 64 well-placed strokes are north of 53 N. In the south the data is too thin to say.
- **It is not one mast or one storm.** The 64 strokes hit at least 12 sites on 35 days. The most are at Kisielice (15), Chwaszczyno (11) and Miłki (10); the busiest day, 10 July 2024, has 12.

**What could mislead:**
- **The list has gaps.** Only structures with a height in OpenStreetMap are in it, and only today's: a mast built after 2014 was not there the whole time. One tower listed at 359.3 m was left out, since that is almost certainly its height above the sea.
- **Strokes, not flashes.** One flash can give several strokes at the same spot. Resampling whole days allows for that in the ranges.
- **The well-placed strokes are a small part of all,** and they come from where the network hears best.
- Nothing was tested about the ground itself: rivers, bogs or rock.

Structures: OpenStreetMap contributors, ODbL 1.0, https://www.openstreetmap.org/copyright , fetched 2026-12-29. Strokes: Finnish Meteorological Institute, CC BY 4.0, processed.
