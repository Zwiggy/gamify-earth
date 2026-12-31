# Does the spring flood come earlier in Finland's rivers?

**Yes, about 11 days earlier than in 1959, in rivers no dam steers.** The measure is the day when half of the water of January to June has gone by. It moved 1.6 days earlier every ten years. Chance does as well 1.6 % of the time, and the limit was 5 %. The rules were [written down and published](plan.md) before any trend was looked at.

**It is not a landslide result.** Without the last ten years chance reaches it 5.8 % of the time, just over the limit.

![The middle of the spring water, each year](spring.png)

| What, at 36 unregulated places | Usual | Years | Change per ten years | How often chance does as well | Needed | |
|---|---|---|---|---|---|---|
| **Half of January-June's water gone by (main test)** | 10 May | 1959-2026 | **1.6 days earlier** | **1.6 %** | under 5 % | **yes** |
| Day of the highest flow | 9 May | 1959-2026 | 1.7 days earlier | 1.7 % | under 1 % | not quite |
| Size of the highest flow | 100 % | 1959-2026 | -1.3 points | 18 % | under 1 % | no |
| Winter flow, December-February | 100 % | 1960-2026 | +5.6 points | 1.3 % | under 1 % | not quite |
| Lowest week of the summer | 100 % | 1959-2026 | +0.1 points | 97 % | under 1 % | no change to see |
| Water of the whole year | 100 % | 1959-2026 | +2.2 points | 8 % | under 1 % | no |

**What this could mean:** milder winters melt some snow early, so more water runs in winter and less waits for spring. The winter figure points that way, but does not pass its own limit.

**Described, not tested on its own**
- **The oldest unregulated record,** the Tornio river at Karunki, 1911-2026: 0.7 days earlier every ten years, 8 days in all. Chance reaches that 0.2 % of the time.
- South of 64 degrees (10 places, from 1973) 4.2 days earlier every ten years, north of it (28 places, from 1941) 1.0 day.
- Places that may be regulated (461, from 1901): 1.5 days earlier. Dams have their part in that, so it proves nothing about the weather.

## The same question in small brooks
**Yes there too, about 16 days earlier than in 1958, and more firmly than in the rivers.** Rivers need power stations and dams to be steered, and brooks this small have no power station. The rule was [written down and published](plan.md) before any trend in them was looked at.

| What | Places | Years | Change per ten years | How often chance does as well |
|---|---|---|---|---|
| **Half of January-June's water gone by, brooks** | 59 | 1958-2025 | **2.4 days earlier** | **0.03 %** (needed: under 5 %) |
| without the first ten years | 59 | 1968-2025 | 2.9 days earlier | 0.14 % |
| without the last ten years | 59 | 1958-2015 | 2.1 days earlier | 0.49 % |
| Brooks, the years both have | 59 | 1959-2025 | 2.3 days earlier | 0.51 % |
| The 36 unregulated rivers, the same years | 36 | 1959-2025 | 1.5 days earlier | 2.0 % |

- **This is not a wholly separate proof.** Brooks and rivers live under the same weather, and their early and late years mostly match (correlation 0.83).
- Ditches dug in forests and fields make water run off sooner, so they may explain a part.
- Made-up years with no change passed 3 % of the time (5 % expected). A change of 2 days every ten years was found 88 % of the time.
- All numbers: [brooks/result.json](brooks/result.json).

**Checks on the river test**
- Made-up years with no change passed 4 % of the time (5 % expected).
- A change of 1 day every ten years was found half the time, 2 days nearly always (98 %).
- Without the first ten years: 2.1 days earlier (chance 0.9 %). Without the last ten: 1.6 days (5.8 %).
- **Changed after the first results:** filled-in stretches of over 30 days were left out. The main result stayed at 1.6 days.

**Run it again:** `fetch.py flow`, `clean.py flow`, `test.py flow`. For the brooks `fetch.py brook`, `clean.py brook`, `brooks.py`. All numbers: [result.json](result.json).
