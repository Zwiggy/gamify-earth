# Do small earthquakes warn before a volcano erupts?

**Yes, they are more frequent the week before. But a busy week almost never means an eruption.** The rules were [written down and published](plan.md) before any earthquake was counted against an eruption.

![Earthquakes in the week before each eruption](before.png)

Every week near a volcano gets a rank among the weeks within a year of it. 100 means no week had more earthquakes, 50 is an ordinary week. The test uses 427,004 earthquakes of magnitude 1 or more since 1992, those within 20 km of each volcano, and 20 eruptions.

| Before the eruption | Eruptions | Average rank | How often chance does as well | Needed | |
|---|---|---|---|---|---|
| **7 days (main test)** | 20 | **81** | **0.01 %** | under 5 % | **yes** |
| The last full day | 20 | 77 | 0.01 % | under 1 % | yes |
| 30 days | 20 | 79 | 0.01 % | under 1 % | yes |
| 7 days, after at least a year of quiet at that volcano | 10 | 92 | 0.01 % | under 1 % | yes |
| 7 days, without the twelve on Reykjanes (check) | 8 | 92 | 0.01 % | | |

0.01 % is the smallest figure 10,000 tries can give.

**The false alarms.** Take all separate weeks at least as busy as the middle one of the eruption weeks: 1,636 of them. **Six were followed by an eruption within 7 days, or 1 in 270.** Even among the very busiest, rank 99 and up, it was 2 of 98.

**Described, not tested on their own**
- **When eruptions follow one another, the warning fades.** The eight later eruptions of Reykjanes in 2024 and 2025 have an average rank of 63. The week before 20 November 2024 was quieter than usual.
- Each eruption's own numbers are in [before.csv](before.csv).

**Checks**
- Made-up eruption dates passed 5 % of the time, as they should. Three times the usual earthquakes in the week before was found every time.
- Looked at after the result, with [extra.py](extra.py): each quake counted once, rank 81. Only quakes checked by a person, 82. Within 10 km, 68. Within 30 km, 80. Magnitude 2 or more, 73. Chance stays at 0.12 % or less in all of them.

**What this does not say**
- Not where or when the next eruption comes. The Institute also watches swelling ground, gas and tremor, and looks at minutes and hours, not only whole days.
- The comparison weeks lie on both sides of the eruption, so nobody could have made this exact ranking beforehand.
- Six volcanoes in one country. Others may behave differently.

Run it: `python3 volcanoes/IS/fetch.py volcanoes DIR`, `fetch.py quakes DIR`, then `test.py DIR`.
