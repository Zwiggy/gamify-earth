# Sweden: what does lightning prefer?
Strokes to the ground, all months, 2015-2026, stated error 1 km or less: 1,567,791 strokes.

**Method:** count strokes near each thing, then move the same strokes 3-8 km at random and count again, 200 times. 1.00 means no different from chance. The ranges (95 %) come from resampling storm days. `test.py` does it, using the counting from [Denmark's test](../DK/test.py) by martinwelen.

| Near | Sites | Strokes | By chance | Times chance | Range |
|---|---|---|---|---|---|
| **Masts of 300 m or more, within 300 m** | 35 | 512 | 38.0 | **13.5** | 10.4-17.1 |
| The same, ring from 300 m to 1 km | 35 | 724 | 379.7 | 1.9 | 1.6-2.2 |
| Structures of 150 to 300 m, within 300 m | 24 | 125 | 22.2 | 5.6 | 3.8-7.9 |
| Structures of 100 to 150 m, within 300 m | 56 | 94 | 61.1 | 1.5 | 1.2-2.0 |
| Structures of 50 to 100 m, within 300 m | 160 | 188 | 167.8 | 1.1 | 0.9-1.3 |
| Wind turbines, within 300 m, 2025-2026 | 5,565 | 1,354 | 636.2 | 2.1 | 1.9-2.4 |

**Reading:** the taller the structure, the stronger the effect, step by step. All 35 of the tallest masts have been struck, from 2 to 56 strokes each, so no single mast makes the result. Under 100 m no effect was found.

**Is it the mast or the hill it stands on?** Mostly the mast. If the hill drew the lightning, the ring around the mast should be struck more too. With only the most exact strokes (2025-2026, error 0.3 km or less: 175,657 strokes):

| Near | Strokes | By chance | Times chance | Range |
|---|---|---|---|---|
| Masts of 300 m or more, within 300 m | 67 | 3.5 | 18.9 | 10.6-32.8 |
| The same, ring from 300 m to 1 km | 41 | 36.9 | 1.1 | 0.6-1.7 |

The ring is no different from chance. The 1.9 in the first table is then probably strokes to the mast placed a little wrong. A small effect of the hill, or one within 300 m of the mast, is still possible.

**Older data agrees.** 2012-2014, tested separately: 9.3 times chance (6.1-13.3) from 112 strokes, weaker as expected from rougher positions.

**What could mislead:**
- Heights come from OpenStreetMap. Five bridge towers were left out because their height cannot be right (404 m and 492 m are probably feet).
- The lists of structures and turbines are today's. Some were not there for the whole period, which weakens the result.
- Things within 300 m of each other count as one site. Structures and turbines within 2 km of a taller group were left out.
- Some cloud lightning is counted as ground, most in 2021-2024 (see `quality.md`).
- Nothing was tested about the ground itself (rock, faults, lakes). That is still open for Sweden.

**Picture:** `close-up.png` shows the Klockarhöjden mast, 330 m, with 56 strokes within 300 m, on 15 different days in twelve years.

Masts, towers and wind turbines: OpenStreetMap contributors, ODbL, https://www.openstreetmap.org/copyright , fetched 2026-12-29. Norwegian comparison data: MET Norway, CC BY 4.0.
