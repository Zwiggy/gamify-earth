# Denmark: what does lightning prefer?
Flashes to ground, all months, in 54-58 N, 7-16 E. Main test: 2022-2026, 183,956 flashes, when positions agree with Sweden's network to 0.2-0.6 km. Older years (2007-2021, 1,257,307 flashes) are shown for the masts only; their positions are about 1-2 km off.

**Method:** count flashes near each thing, then move the same flashes 3-8 km at random and count again, 200 times. 1.00 means no different from chance. The ranges (95 %) come from resampling storm days. `test.py` does all of it.

| Near | Sites | Flashes | By chance | Times chance | Range |
|---|---|---|---|---|---|
| **Masts, chimneys and bridge pylons of 150 m or more, within 300 m** | 31 | 54 | 6.2 | **8.7** | 5.6-12.7 |
| The same, within 1 km | 31 | 123 | 71.0 | 1.7 | 1.4-2.2 |
| The same, within 300 m, 2007-2021 | 31 | 88 | 47.3 | 1.9 | 1.5-2.3 |
| Wind turbines at sea, within 300 m | 420 | 205 | 75.9 | 2.7 | 1.9-3.8 |
| Wind turbines on land, within 300 m | 4,367 | 856 | 684.5 | 1.25 | 1.16-1.37 |
| Structures of 100 to 150 m, within 300 m | 26 | 7 | 5.8 | 1.2 | 0.4-2.1 |
| Structures of 50 to 100 m, within 300 m | 84 | 15 | 18.1 | 0.8 | 0.4-1.3 |

**Reading:** the method sees tall masts at once, and about as strongly as in Finland (8.3). The effect stays within a few hundred metres: at 1 km it is mostly gone. With the older, coarser positions it shrinks to 1.9, so a weak result from old data says more about the positions than about the lightning. Wind turbines draw flashes too, clearly at sea and a little on land. For structures under 150 m no effect was found, but with 7 and 15 flashes the test could not have seen a small one.

**What could mislead:**
- Each record is a flash, placed where its first or strongest stroke was located; DMI does not say which.
- The turbine list is today's. Turbines built after 2022 were not there for the whole period, which weakens the result a little. Turbine height was not used.
- "At sea" means tagged `offshore=yes` in OpenStreetMap, with a Danish register number or north of 55.1 N and west of 12.6 E. That leaves out Kriegers Flak and keeps out the German and Swedish farms.
- Structures and turbines within 2 km of a taller group were left out of the lower groups. Things within 300 m of each other count as one site.
- Nothing was tested about the ground itself (soil, chalk, coast). That is still open for Denmark.

**A second test, by another player.** teddy1307 tested Denmark separately in [pull request #1](https://github.com/esaruoho/gamify-earth/pull/1), opened minutes before this one: 12 guyed masts of 300 m or more, May to September 2021-2025, moving whole storm days together. Result: 1.49 times chance within 1 km (1.11-1.94) and 1.32 within 2 km (1.09-1.60). A different list of masts and a different way of shifting, and it also finds more lightning near tall masts.

**Picture:** `close-up.png` shows the 320 m Rødekro mast, with 11 flashes within 300 m in five years.

Masts, chimneys, pylons and wind turbines: OpenStreetMap contributors, ODbL, https://www.openstreetmap.org/copyright , fetched 2026-12-28. Swedish comparison data: SMHI, CC BY 4.0.
