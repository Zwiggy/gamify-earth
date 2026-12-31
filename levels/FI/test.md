# Do Finland's lakes rise less in spring than before?

**Yes, in the south.** The spring rise is how much a lake climbs from its lowest point after New Year to its highest between March and August. It has shrunk 1.9 cm every ten years since 1909, about 22 cm in all, from a usual 78 cm. Chance does as well 0.15 % of the time, and the limit was 5 %. The rules were [written down and published](plan.md) before any trend was looked at.

![How much the lakes rise in spring, each year](rise.png)

| What, in lakes outside the register of regulated lakes | Usual | Years | Places | Change per ten years | How often chance does as well | Needed | |
|---|---|---|---|---|---|---|---|
| **Spring rise (main test)** | 78 cm | 1909-2026 | 177 | **-1.9 cm** | **0.15 %** | under 5 % | **yes** |
| Day of the highest level | 16 May | 1909-2026 | 177 | 1.2 days earlier | 0.15 % | under 1 % | yes |
| January-March against the whole year | 9 cm lower | 1909-2026 | 176 | +0.8 cm | 0.01 % | under 1 % | yes |

So the year has become flatter: the winter level is higher, and the spring peak is lower and earlier.

**Is it the weather or people?** This cannot tell them fully apart. A lake outside the register can still lie below a regulated one. In the **stricter list**, lakes in waters with no regulated lake at all, the rise shrank 2.8 cm every ten years since 1953 (26 places, chance 1.6 %). That points to the weather, but the list is short.

**Described, not tested on its own**
- South of 64 degrees: -2.2 cm every ten years (125 places, chance 0.04 %). North of it: -0.3 cm (52 places, chance 59 %), nothing to see.
- Regulated lakes (317 places): -2.3 cm.
- **What regulation does:** in 57 regulated lakes with at least ten years on both sides of the start, the middle spring rise went from 81 cm to 70 cm. It grew in 20 of them: lakes emptied in winter for power rise more, not less.

**Checks**
- Made-up years with no change passed 3 % of the time (5 % expected).
- A change of 1 cm every ten years was found 44 % of the time, 2 cm nearly always (97 %).
- Without the first ten years: -2.1 cm (chance 0.1 %). Without the last ten: -1.7 cm (1.2 %).
- **Changed after the first results:** filled-in stretches of over 30 days were left out. The main result stayed at -1.9 cm.

**Run it again:** `rivers/FI/fetch.py level`, `rivers/FI/clean.py level`, `rivers/FI/test.py level`. All numbers: [result.json](result.json).
