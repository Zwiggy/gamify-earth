# Does the spring flood come earlier in Estonia's rivers?

**Yes, about 26 days earlier than in 1925, and winter carries more of the water.** In 20 unregulated rivers, the middle of January–June's water comes 2.6 days earlier every ten years since 1925, about 26 days earlier in all, usual 1 April. Chance does as well 0.01 % of the time, and the limit was 5 %. The rest is not settled: summer low flow and the whole year's flow show no settled change. Rules were [written down](plan.md) before any trend was looked at; literature already pointed this way for the Baltic, so the direction is not new — the size on Estonia's own gauges is the result.

![The middle of the spring water, each year](spring.png)

| What, at 20 unregulated places | Usual | Years | Change per ten years | How often chance does as well | Needed | |
|---|---|---|---|---|---|---|
| **Half of January–June's water gone by (main test)** | 1 April | 1925–2025 | **2.6 days earlier** | **0.01 %** | under 5 % | **yes** |
| Day of the highest flow | 25 March | 1925–2025 | 3.1 days earlier | 0.03 % | under 1 % | yes |
| April's share of the year's flow | 20.9 % | 1925–2025 | −1.1 points | 0.51 % | under 1 % | yes |
| Winter flow, December–February | 100 % | 1925–2025 | +8.9 points | 0.01 % | under 1 % | yes |
| Lowest week of the summer | 100 % | 1925–2025 | +0.9 points | 51 % | under 1 % | not settled |
| Water of the whole year | 100 % | 1925–2025 | +1.5 points | 13 % | under 1 % | not settled |

**What this could mean:** milder winters melt snow early and rain falls instead of snow, so more water runs in winter (+8.9 % of a usual winter every ten years), April's share shrinks, and the flood is over sooner. It is a change of timing, not a settled change in how much water the year carries.

**Described, not tested on their own**
- Places kept apart (regulated, lake-fed, nested, mining-affected; 24 places, 1928–2025): 2.3 days earlier every ten years, chance 0.01 %. Dams and lakes have their part in that, so it proves nothing about the weather on its own — but it does not contradict the unregulated result.
- West lowland and islands (6 places): 3.1 days earlier. North coast (5, one of them Roostoja, see below): 3.3 days. Pandivere karst and north (4): 3.0 days. South-east upland (2 long records): 3.7 days, chance 8.6 % — too few places to settle alone. The shift is not one region speaking.
- Finland's unregulated rivers, same test: 1.6 days earlier every ten years since 1959. Estonia's shift is larger and starts from an earlier usual day (1 April against 10 May).

**Checks**
- Made-up years with no change passed 3 % of the time (5 % expected). A change of 1 day every ten years was found 44 % of the time, 2 days 98 % — so this test would usually see a Finland-sized shift, and the one it sees is bigger.
- Without the first ten years: 3.1 days earlier (chance 0.04 %). Without the last ten: 1.9 days (0.33 %). Not carried by either end.
- **Changed after looking for faults, before any trend:** negative flow at Rannu-Jõesuu kept — it is the Emajõgi flowing backwards into Võrtsjärv, 745 days. That place is kept apart from the main test either way.
- **Changed after the result, when the pull request was checked:** two rivers left the main list. The Ahja gauge lies below the Saesaare power station, and the flow at Roostoja follows the days of the week since 2020. With them, 22 places, the main result was the same: 2.6 days, 0.01 %. Leaving out nine more places picked by hand gives 3.0 days (14 places from 1934, 0.01 %).

**Run it again:** `fetch.py flow`, `clean.py flow`, `test.py flow`. All numbers: [result.json](result.json).
