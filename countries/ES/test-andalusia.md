# Spain: what does lightning prefer?
**This test covers Andalusia only**, a sixth of Spain. So Spain stands at level 4: its map is checked, but the country as a whole is not tested. The country map is a coarse grid and cannot see a mast. Andalusia publishes single flashes from Spain's own network (`andalusia.py`), and has 2,045 wind turbines, at 1,191 sites when turbines within 300 m of each other count as one. Flashes to ground, all months: 331,530 in 2018-2026, when each flash has a stated position error (median 0.3 to 0.6 km), and 1,422,772 in 2000-2017, with no stated error.

**Method:** count flashes within a radius of each thing. Then move every flash 3 to 8 km in a random direction and count again, 200 times. 1.00 means no different from chance. The ranges (95 %) come from resampling the 3,765 storm days 2,000 times. `test.py` does all of it.

| Near | Sites | Flashes | By chance | Times chance | Range |
|---|---|---|---|---|---|
| **Wind turbines, within 300 m, 2018-2026** | 1,191 | 1,604 | 1,079 | **1.49** | 1.37-1.63 |
| The same, within 500 m | 1,191 | 2,734 | 2,104 | 1.30 | 1.22-1.39 |
| The same, within 1 km | 1,191 | 5,003 | 4,289 | 1.17 | 1.11-1.22 |
| Within 300 m, only flashes with an error axis of 1 km or less | 1,191 | 1,342 | 848 | 1.58 | 1.44-1.76 |
| **Within 300 m, November to March** | 1,191 | 598 | 295 | **2.03** | 1.69-2.67 |
| Within 300 m, April to October | 1,191 | 1,006 | 786 | 1.28 | 1.15-1.41 |
| Within 300 m, 2000-2017 | 1,191 | 2,755 | 2,342 | 1.18 | 1.10-1.25 |
| Whole wind farms, within 3 km of the centre, 2018-2026 | 184 | 11,956 | 11,148 | 1.07 | 1.04-1.11 |
| **Communication towers, height not given, within 300 m, 2018-2026** | 666 | 1,051 | 599 | **1.76** | 1.55-1.99 |
| The same, within 1 km | 666 | 7,520 | 6,097 | 1.23 | 1.17-1.30 |
| The same, within 300 m, 2000-2017 | 666 | 1,768 | 1,349 | 1.31 | 1.21-1.42 |
| Structures of 100 m or more, within 300 m, 2018-2026 | 4 | 4 | 2.7 | 1.5 | 0.0-3.4 |

**Reading:** the ground within 300 m of a wind turbine is struck about one and a half times as often as chance, and the effect fades with distance, as around masts in Finland and Denmark. Denmark's turbines on land showed 1.25. The effect is twice as strong in winter as in summer. With the older positions it shrinks to 1.18, as old data did in Denmark: a weak result from old data says more about the positions than about the lightning. Communication towers show more, 1.76. Only four structures have a height of 100 m or more in OpenStreetMap here, far too few to say anything.

**What could mislead, and it matters here:**
- **Turbines and towers stand on ridges and summits.** High ground may be struck more with or without anything on it, and a flash moved 3 to 8 km away often lands in a valley. This test cannot separate the two. That applies most to the towers, which are put on the highest point around. The winter result speaks a little for the turbines themselves, since tall turbines are reported to start upward lightning in winter storms, but a ridge could matter more in winter too. Height data, or flashes from before each turbine was built, would be needed to tell.
- **The turbine list is today's.** Many were built after 2000, so the 2000-2017 row includes years when some were not there. Build years are not in OpenStreetMap for most.
- **Tower heights are unknown.** The 666 are towers tagged for communication with no height; things within 2 km of a turbine were left out, and things within 300 m of each other count as one site.
- Each record is a flash, placed where the network put it; AEMET does not say which stroke of the flash that is. From 2021 cloud flashes are marked and left out; before 2018 all records are taken as ground flashes, as the data model says.
- Nothing was tested for the rest of Spain, and nothing about the ground itself.

Turbines and towers: OpenStreetMap contributors, ODbL, https://www.openstreetmap.org/copyright , fetched 2026-12-28. Flashes: AEMET and Junta de Andalucía (REDIAM), CC BY 4.0.
