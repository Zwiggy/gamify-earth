# Do Estonia's lakes rise less in spring than before?

**In short: not settled.** The spring rise at Estonia's unregulated lake gauges has shrunk by 1.2 cm every ten years since 1922, about 12 cm in all on a usual 83 cm — but chance does as well 23 % of the time, and the limit was 5 %. Settled instead, as a secondary claim under its stricter 1 % limit: the year has become flatter, winter level standing 1.8 cm a decade higher against the whole year (chance 0.26 %). The day of the highest level is not settled either. Rules were [written down](plan.md) before any trend was looked at.

![How much the lakes rise in spring, each year](rise.png)

| What, at 4 unregulated lake places | Usual | Years | Change per ten years | How often chance does as well | Needed | |
|---|---|---|---|---|---|---|
| **Spring rise (main test)** | 83 cm | 1922–2025 | **−1.2 cm** | **23 %** | under 5 % | **not settled** |
| Day of the highest level | 12 May | 1922–2025 | 1.0 day earlier | 6.6 % | under 1 % | not settled |
| January–March against the whole year | 9 cm lower | 1922–2025 | +1.8 cm | 0.26 % | under 1 % | yes |

**Why so weak a verdict:** Estonia has essentially two big unregulated lakes in this record, Peipsi and Võrtsjärv, and both remember wet and dry years for years at a time. Four gauges over a century is a small sample against that memory. Finland, with 177 unregistered lakes, settled a similar shrinkage (−1.9 cm a decade since 1909); Estonia's figure points the same way and cannot confirm it alone.

**Described, not tested on their own**
- Peipsi counted once, not three times (with Võrtsjärv, 1922–2025): −1.4 cm a decade, chance 11 %. Each gauge alone: Mustvee −1.4, Praaga −1.3, Mehikoorma −1.5, Rannu-Jõesuu on Võrtsjärv −1.0 cm a decade — all the same direction, none settled alone.
- The regulated Narva reservoir at Kulgu: spring rise −3.8 cm a decade since 1970 on a usual 20 cm. People steer that level, so it says nothing about the weather.
- Tamula at Roosisaare has only 20 years and a weed-lifted summer level; described in [quality.md](quality.md), not tested.

**Checks**
- Made-up years with no change passed 4 % of the time (5 % expected). A shrinkage of 2 cm a decade would be found 56 % of the time, 5 cm nearly always — so a Finland-sized change could easily hide in this record, and "not settled" must not be read as "no change".
- Without the first ten years: −0.7 cm a decade (chance 52 %). Without the last ten: −1.2 cm (26 %). The lean is not carried by either end, and it settles in neither.

**Run it again:** `levels/EE/fetch.py level`, `rivers/EE/clean.py level`, `rivers/EE/test.py level`. All numbers: [result.json](result.json).
