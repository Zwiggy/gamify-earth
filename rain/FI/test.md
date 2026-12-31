# Does more rain fall in Finland than before?

**We cannot say that it does.** Summer rain changed by +0.3 % every ten years between 1909 and 2026, and chance does as well 72 % of the time. The rules were [written down and published](plan.md) before any trend was looked at.

![Each summer against the average one](summers.png)

**Why the picture seems to show more.** The bars after 1982 are higher, but Finland changed its rain gauges in 1981-1982, and the new ones catch more, above all snow: about 33 mm a year ([Tuomenvirta 2004](https://hdl.handle.net/10138/23161)). So this test only compares years measured with the same type of gauge.

**What a careless test would have said.** Ignoring the gauges, summer rain "grows" 1.4 % every ten years (chance 1.0 %) and winter rain and snow 3.5 % (chance 0.03 %). Both would look like firm results. Some of the step around 1982 may be real, but these numbers cannot tell it apart from the new gauge.

| What | Usual | Stations | Change per ten years | How often chance does as well | Needed | |
|---|---|---|---|---|---|---|
| **Summer rain, June-August (main test)** | 198 mm | 916 | **+0.3 %** | **72 %** | under 5 % | **no** |
| Winter, December-February | 114 mm | 902 | +1.0 % | 42 % | under 1 % | no |
| Spring, March-May | 99 mm | 913 | -1.1 % | 45 % | under 1 % | no |
| Autumn, September-November | 172 mm | 912 | +0.1 % | 94 % | under 1 % | no |
| Summer days with 1 mm or more | 29 days | 916 | -0.4 % | 70 % | under 1 % | no |
| Summer days with 20 mm or more | 1.4 days | 916 | +0.7 % | 67 % | under 1 % | no |

**Each gauge alone, summer (described):** 1909-1980 no change (0.0 % per ten years); 1983-2026 +1.6 %, which chance matches half of the time.

**Checks**
- Made-up years with no change passed 5.0 % of the time, as they should.
- Made-up years with 3 % more rain every ten years were found 88 % of the time, and with 2 % less than half of the time (47 %). **So a big change would have shown. A small one could be hiding.**

**What this does not settle.** Rain swings a lot: one summer can bring twice the rain of the next. Researchers who correct each gauge for its losses, station by station, can see smaller changes than this test can.

**Run it again:** `fetch.py`, `clean.py`, then `test.py`. All numbers: [result.json](result.json).
