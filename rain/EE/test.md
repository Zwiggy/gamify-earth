# Does more rain fall in Estonia than before?

**In short: nothing is settled.** Summer precipitation changed by +15.6 %
every ten years inside the two gauge stretches, 1991-2002 and 2012-2026, and
chance does as well 39 % of the time (usual summer 211 mm). That slope is
large because the stretches are short and Estonian summers swing hard: the
shuffle range runs from -10 % to +26 % every ten years, so this test cannot
tell a real change of any plausible size from the weather. The rules were
[written down](plan.md) before any trend was looked at, and the changeover
years 2003-2011 are left out, because Estonia changed its rain gauges then
and a new gauge can look like a change in the weather.

![Each summer against the average one](summers.png)

**Why the picture cannot answer it.** One summer can bring twice the rain of
the next: 1998 was 65 % above the average summer and 1992 was 42 % below it.
With only 12 manual-gauge summers and 15 automatic ones, and no fair way to
compare across the gap between them, the year-to-year swing swamps any trend
a climate change would make in that time.

**What a careless test would have said.** Ignoring the gauges and using all
36 summers, summer precipitation "grows" 3.7 % every ten years, and chance
does as well 31 % of the time. Even the careless test settles nothing here;
the gauge change is not hiding a firm result, the record is simply short.

| What | Usual | Stations | Change per ten years | How often chance does as well | Needed | |
|---|---|---|---|---|---|---|
| **Summer, June-August (main test)** | 211 mm | 25 | **+15.6 %** | **39 %** | under 5 % | **no** |
| Winter, December-February | 141 mm | 25 | -6.1 % | 75 % | under 1 % | no |
| Spring, March-May | 108 mm | 25 | -27.5 % | 8.4 % | under 1 % | no |
| Autumn, September-November | 186 mm | 25 | -5.8 % | 81 % | under 1 % | no |
| Whole year | 646 mm | 25 | +5.4 % | 61 % | under 1 % | no |
| Summer days with 1 mm or more | 28.6 days | 25 | +5.4 % | 53 % | under 1 % | no |
| Summer days with 20 mm or more | 1.9 days | 25 | +16.6 % | 30 % | under 1 % | no |

**Each gauge alone, summer (described):** 1991-2002 +13.6 % every ten years,
chance 17 %; 2012-2026 +20.1 %, chance 50 %. Neither stretch settles
anything on its own, and they must not be compared with each other. Without
Tallinn-Harku and Tartu-Tõravere, whose daily source switched late, summer is
+15.0 % (chance 39 %), the same answer. West of 25.5 degrees east summer
leans up more (+18.0 %, chance 22 %) than east (+9.1 %, chance 36 %); neither
side is settled, so no west-east claim is made.

**Checks**

- Made-up years with no change passed 5.0 % of the time, as they should.
- Made-up years with 2 %, 3 % or even 5 % more rain every ten years were
  found only 2 %, 3 % and 5.5 % of the time. **So this test would miss even a
  large change.** Finland's test, with 72 and 44 summers in its two gauge
  stretches, finds 3 % every ten years 88 % of the time; Estonia's 12 and 15
  summers cannot. A longer open record, or a homogenised series that can be
  compared across the gauge change, is what would settle this.
- The monthly series of the same service, which is the same gauges and not a
  second network, agrees with the daily sums before 2026, and the station
  means match the agency yearbooks' national years. That checks the
  arithmetic; it does not settle the trend.

**What this does not settle.** Whether Estonian summers, winters or years are
getting wetter or drier. The honest answer from these gauges, compared fairly,
is that 27 summers in two stretches are too few to tell.

**Run it again:** `fetch.py`, `clean.py`, then `test.py`. All numbers:
[result.json](result.json).
