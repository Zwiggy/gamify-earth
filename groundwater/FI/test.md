# Does the groundwater in Finland stand higher or lower than before?

**Not settled: there is no lasting change to see.** Since 1975 the level has moved 0.4 cm down every ten years, and chance does as well 80 % of the time. The rules were [written down and published](plan.md) before any trend was looked at.

**What stands out is wet and dry years.** In 2003 the water stood 43 cm below the average year, the lowest of all 52 years. The year before was already 24 cm below. The highest is 1975, 21 cm above, but only 30 of the 80 stations had a whole year then.

![How high the groundwater stood each year](years.png)

| What | Stations | Years | Change per ten years | How often chance does as well | Needed | |
|---|---|---|---|---|---|---|
| **Level of the whole year (main test)** | 65 | 1975-2026 | **0.4 cm lower** | **80 %** | under 5 % | **no change to see** |
| Winter, January-March | 67 | 1975-2026 | 3.2 cm higher | 9.3 % | under 1 % | no |
| Late summer, July-September | 68 | 1974-2026 | 2.5 cm lower | 10 % | under 1 % | no |
| Size of the yearly swing (usually 60 cm) | 65 | 1975-2026 | 1.5 cm smaller | 4.5 % | under 1 % | no |

Winter higher and late summer lower is what milder winters and warmer summers should bring. **But neither passes its limit,** so it is only a direction to watch.

**Described, not tested on their own**

| Level of the whole year | Stations | Change per ten years | How often chance does as well |
|---|---|---|---|
| Stations measured the whole time since 1980 | 35 | 0.5 cm higher | 75 % |
| Without the first ten years | 65 | 0.7 cm higher | 72 % |
| Without the last ten years | 65 | 1.9 cm lower | 38 % |
| Small bodies of groundwater | 37 | 0.0 cm | 99 % |
| Medium and large bodies | 13 | 1.5 cm lower | 52 % |
| South of 64 degrees | 44 | 1.7 cm lower | 22 % |
| North of 64 degrees | 21 | 1.3 cm higher | 42 % |

**How small a change could we have seen?** Made-up years with a change of 4 cm every ten years passed 73 % of the time, and 2 cm only 28 %. So a slow change of a few centimetres could still be hiding. Made-up years with no change passed 7.5 % of the time (5 % expected, 200 tries).

One cleaning rule was added after the first run, for nine newest readings that nothing confirms yet ([why](quality.md)). The run after it gave the same answer.

**Run it again:** `fetch.py`, `clean.py`, `tables.py`, `test.py`. All numbers: [result.json](result.json).
