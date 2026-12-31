# Does the ice leave Finland's lakes earlier than before?

**Yes.** Between 1885 and 2026 the ice left 1.06 days earlier every ten years: **about 15 days in all**. Chance did as well in none of 10,000 tries. The rules were [written down and published](plan.md) before any trend was looked at.

![The day the ice left, each spring](iceout.png)

The lakes also freeze later, by about 18 days since 1886. Together the ice-covered time is about 33 days shorter.

**Spring 2026 was the earliest of all.** At 28 of the 40 places that have at least 30 years of dates and are still watched, the ice left earlier than ever before, or as early as the earliest year.

| What | Years | Places | Change per ten years | How often chance does as well | Needed | |
|---|---|---|---|---|---|---|
| **The day the ice was gone (main test)** | 1885-2026 | 115 | **1.06 days earlier** | **0.01 %** | under 5 % | **yes** |
| The day the lake froze for the winter | 1886-2026 | 93 | 1.32 days later | 0.01 % | under 1 % | yes |
| Ice thickness at the end of March | 1961-2026 | 112 | 1.5 cm thinner | 0.8 % | under 1 % | yes |

0.01 % is the smallest number this test can give.

**Described, not tested on its own**
- Lakes south of 64 degrees: 1.09 days earlier every ten years. North of it: 0.99 days.
- **The Tornio river since 1753:** on average the ice was gone on 17 May in 1753-1799, and on 4 May in 2000-2026. The earliest spring of all 273 is 2026: 21 April. The latest is 1867: 9 June, the year of the great famine.

**Checks**
- Without the first ten years 1.10 days, without the last ten 0.98: the result does not hang on either end.
- Made-up years with no change passed 6 % of the time, about as they should (5 %). A change of half a day every ten years was found 80 % of the time, and one day every time.

**What could mislead**
- Someone decided each day whether the ice was "gone from sight", and people and viewpoints changed over 140 years.
- In 14 of 100 cases since 1961 a place has an ice-out but no freezing date for that winter. Some of these are mild winters when it never froze for good. The freezing test cannot see those, so it may show too little change.
- Many of the lakes are regulated for power, and towns warm the water near them.
- **This says that the ice season has shortened, not why.**

**Run it again:** `fetch.py`, then `test.py`. All numbers: [result.json](result.json).
