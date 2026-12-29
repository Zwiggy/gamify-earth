# Estonia: what does lightning prefer?
Strokes to ground, May to September, in 57.4-59.9 N, 21.5-28.4 E. Main test: 2014-2026, stated error 0.5 km or less: 555,843 strokes on 920 storm days.

**Method:** count strokes near each thing, then move the same strokes 3-8 km at random and count again, 200 times. 1.00 means no different from chance. The ranges (95 %) come from resampling storm days. `test.py` does all of it.

| Near | Sites | Strokes | By chance | Times chance | Range |
|---|---|---|---|---|---|
| **Masts, towers and chimneys of 150 m or more, within 300 m** | 9 | 59 | 13.1 | **4.5** | 2.7-6.7 |
| The same, within 500 m | 9 | 111 | 36.1 | 3.1 | 2.2-4.1 |
| The same, within 1 km | 9 | 216 | 146.1 | 1.5 | 1.2-1.9 |
| The same, within 2 km | 9 | 643 | 582.4 | 1.10 | 0.94-1.29 |
| The same, within 300 m, only error 0.2 km or less | 9 | 24 | 4.7 | 5.1 | 2.8-8.0 |
| The same, within 300 m, 2005-2013, any error | 9 | 23 | 20.4 | 1.1 | 0.5-1.9 |
| Wind turbines, within 300 m | 231 | 436 | 290.3 | 1.50 | 1.24-1.79 |
| Structures of 100 to 150 m, within 300 m | 55 | 121 | 87.4 | 1.38 | 1.02-1.78 |
| Structures of 50 to 100 m, within 300 m | 156 | 295 | 255.0 | 1.16 | 1.01-1.31 |

**Reading:** the method sees tall masts. The effect is weaker than in Finland (8.3) and Denmark (8.7) but the ranges overlap, and nine sites are few. It fades with distance and is gone by 2 km. In 2005-2013, when positions were about 1 km off, the same masts show nothing: a null result from coarse positions means little. Wind turbines and structures of 100 to 150 m draw some extra strokes; for 50 to 100 m the effect is small and its range only just clears 1.

**What could mislead:**
- These are strokes, not flashes. One flash down a mast can give several strokes at the same spot. Resampling whole storm days allows for that in the ranges, but the numbers are not "flashes per mast".
- Only strokes with a small stated error were used. If strokes to tall masts are located better than others, that would raise the result a little. With every stroke of 2014-2026 the masts give 3.2 (1.9-4.6).
- The lists are today's. A mast or turbine built after 2014 was not there for the whole period. All turbines found are on land.
- The Tallinn TV tower (314 m) was added by hand: OpenStreetMap has it, but its height tag describes the base building. Chimneys without a height tag, such as those at the Narva power plants, are missing.
- Structures and turbines within 2 km of a taller group were left out of the lower groups. Things within 300 m of each other count as one site.
- Nothing was tested about the ground itself (bedrock, bogs, the limestone coast). That is still open for Estonia.

**Picture:** `close-up.png` shows the 349 m Koeru mast, with 20 strokes within 300 m in thirteen summers.

Masts, towers, chimneys and wind turbines: OpenStreetMap contributors, ODbL, https://www.openstreetmap.org/copyright , fetched 2026-12-28.
