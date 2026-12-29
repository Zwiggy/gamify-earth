# Norway: what does lightning prefer?
Strokes to the ground in and around Norway, all months, 2015-2026, stated error 1 km or less: 736,997 strokes.

**Method:** count strokes near each thing, then move the same strokes 3-8 km at random and count again, 200 times. 1.00 means no different from chance. The ranges (95 %) come from resampling storm days. `test.py` does it, using the counting from [Denmark's test](../DK/test.py) by martinwelen.

| Near | Sites | Strokes | By chance | Times chance | Range |
|---|---|---|---|---|---|
| **Masts and towers of 150 m or more, within 300 m** | 21 | 212 | 12.5 | **17.0** | 11.9-23.6 |
| The same without the Hovdefjell mast | 20 | 121 | 11.5 | 10.5 | 7.5-14.4 |
| The same, ring from 300 m to 1 km, all 21 | 21 | 294 | 126.9 | 2.3 | 1.8-3.0 |
| Structures of 100 to 150 m, within 300 m | 57 | 384 | 28.2 | 13.6 | 10.1-18.1 |
| Structures of 50 to 100 m, within 300 m | 490 | 603 | 210.1 | 2.9 | 2.3-3.6 |
| Wind turbines, within 300 m | 1,293 | 1,169 | 346.5 | 3.4 | 2.9-4.0 |

**Reading:** the method sees tall masts at once. One mast, Hovdefjell, has 91 of the 212 strokes. Without it the result is 10.5, close to Finland (8.3) and Denmark (8.7). Unlike in Denmark, structures of 100 to 150 m stand out just as clearly.

**With the most exact positions only** (0.3 km or less, 120,763 strokes) the tall masts give 14.8 times chance, but from 20 strokes, so the range is wide: 2.6-43.7.

**What could mislead:**
- **Hills.** Norwegian masts stand on hills, and hills may be struck more anyway. The ring around the masts is struck 2.3 times chance. Part of that is strokes to the mast placed a little wrong, part may be the hill. So some of the 17 may belong to the hill and not the mast. This test cannot separate them; comparing with equally high hills without a mast would.
- The lists of structures and turbines are today's. Some were not there in 2015, which weakens the result.
- Several of the sites had one stroke or none within 300 m. A few strokes at a few masts carry much of the result.
- Things within 300 m of each other count as one site. Lower structures and turbines within 2 km of a taller one were left out.
- Nothing was tested about the ground itself (rock, faults, fjords). That is still open for Norway.

**Picture:** `close-up.png` shows Hovdefjell in southern Norway, a 250 m mast, with 91 strokes within 300 m, on 26 different days in twelve years.

Masts, towers and wind turbines: OpenStreetMap contributors, ODbL, https://www.openstreetmap.org/copyright , fetched 2026-12-29. Swedish comparison data: SMHI, CC BY 4.0.
