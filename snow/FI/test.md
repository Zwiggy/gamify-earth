# Is there less snow in Finland than before?

**The main test does not settle it, by a hair.** Snow depth in the middle of March went down 2.1 cm every ten years between 1959 and 2026, from a usual 46 cm. Chance does as well 5.4 % of the time, and the limit was 5 %. The rules were [written down and published](plan.md) before this trend was looked at.

**But there are fewer days with snow on the ground:** 4.3 fewer every ten years since 1960, about 28 days in all. That passes its stricter limit.

![Snow depth in the middle of March, each year](march.png)

| What | Usual | Years | Places | Change per ten years | How often chance does as well | Needed | |
|---|---|---|---|---|---|---|---|
| **Snow depth in the middle of March (main test)** | 46 cm | 1959-2026 | 706 | **-2.1 cm** | **5.4 %** | under 5 % | **not quite** |
| Days with at least 1 cm of snow, October-May | 156 | 1960-2026 | 660 | -4.3 days | 0.1 % | under 1 % | yes |
| Water in the snow, middle of March (snow walks) | 117 mm | 1952-2026 | 195 | -3.6 mm | 0.1 % | under 1 % | yes |

**Two honest notes.** While checking the codes I saw a table of how often the ground is bare, which hinted at fewer snow days. So that test was not blind. The snow walks were: people weigh the snow by hand, and the numbers come from another institute. In the years both have, the two sets go up and down together (0.81, where 1 is perfect).

**Described, not tested on its own**
- South of 64 degrees the March snow lost 2.8 cm every ten years; north of it 0.5 cm, close to nothing.
- Up to 2005 alone: -1.7 cm, which chance matches a third of the time.

**Added after the results: is it the new automatic sensors?** Many stations changed from a stick to a sensor in the 2000s, and most of the drop in snow days comes after 2005. A sensor can be a centimetre or two off, which matters when the limit is 1 cm. So the limit was raised: with 10 cm the drop is 5.3 days every ten years, and with 20 cm it is 5.4. **The sensors do not explain it.**

**Checks**
- Made-up years with no change passed 3 % of the time (5 % expected).
- A change of 2 cm every ten years was found only 58 % of the time, and 4 cm nearly always. So this test was too weak for a change of the size it saw.
- Without the first ten years -2.4 cm (chance 9 %), without the last ten -2.3 cm (11 %).

**Run it again:** `rain/FI/fetch.py` and `fetch.py`, `clean.py`, then `test.py`. All numbers: [result.json](result.json).
