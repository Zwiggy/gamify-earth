# Is there less snow in Estonia than before?

**In short: nothing here is settled.** Mid-March snow depth changed by -0.2 cm every ten
years between 1991 and 2026 (shuffle range -1.7 to 1.6, chance does as well 76 % of the
time), and days with at least 1 cm of snow by -4.5 days every ten years (range -9.1 to 9.1,
chance 43 %). Both lean the way Finland's results lean (there the loss of snow days is settled, the March
depth is not), but neither passes its limit, and the deeper-snow counts lean the other way. The rules were
[written down](plan.md) before any yearly figure was looked at.

![Snow depth in the middle of March, each year](march.png)

| What | Usual | Years | Places | Change per ten years | Shuffle range | How often chance does as well | Needed | |
|---|---|---|---|---|---|---|---|---|
| **Snow depth in the middle of March (main test)** | 8.9 cm | 1991-2026 | 21 | **-0.2 cm** | -1.7 to 1.6 | **76 %** | under 5 % | **not settled** |
| Days with at least 1 cm of snow, October-May | 89.5 | 1992-2026 | 21 | -4.5 days | -9.1 to 9.1 | 43 % | under 1 % | not settled |
| Days with at least 10 cm | 42.5 | 1992-2026 | 21 | +0.7 days | -5.6 to 7.1 | 89 % | under 1 % | not settled |
| Days with at least 20 cm | 19.1 | 1992-2026 | 21 | +1.4 days | -2.0 to 2.7 | 26 % | under 1 % | not settled |
| Mid-January depth | 8.6 cm | 1991-2026 | 21 | +1.3 cm | -2.1 to 1.7 | 22 % | under 1 % | not settled |
| Mid-February depth | 11.3 cm | 1991-2026 | 21 | +0.5 cm | -2.3 to 2.0 | 70 % | under 1 % | not settled |
| Mid-April depth | 0.5 cm | 1991-2026 | 21 | -0.01 cm | -0.05 to 0.03 | 29 % | under 1 % | not settled |

**Why so weak:** Estonia's March snow is either there or not. The usual mid-March depth is
8.9 cm, but the year-to-year spread is 11.4 cm: March 2010 averaged 44.8 cm across the
stations and March 2015 and 2020 averaged nothing. Made-up years with the real ups and
downs pass the main test 6.5 % of the time with no change, 14 % of the time with a real
loss of 2 cm every ten years — about Finland's size — and only 29 % of the time with a
loss of 4 cm. **This record cannot settle a change of the size its neighbour found.**
It does not rule one out either: "not settled" here does not mean "no change". A second check
in review, with the real years reordered in blocks of five and a loss that cannot go below bare
ground, says the same: 4.5 % pass with no change, 10 % with a loss of 2 cm and 26 % with 4 cm.

**Described, not tested on its own**
- West of 25.5°E (11 stations, usual 6.9 cm) -0.1 cm every ten years; east of it
  (10 stations, usual 11.0 cm) -0.1 cm. The east is snowier; neither side settles.
- Without Narva and Pärnu, the two stations that moved after long gaps: -0.1 cm,
  chance 77 %. The moves do not drive anything.
- Without the first ten years (2001-2026): -2.1 cm, chance 17 %. Without the last ten
  (1991-2016): +3.6 cm, chance 9 %. The deep Marches of 2010-2013 sit in the middle and
  the bare Marches at both ends, so the answer turns on which end is cut — another way
  of saying 36 winters is too few here.
- The false-zero check removed nothing (quality.md), so leaving those days in is the
  same result, not a second one.

**Run it again:** `fetch.py DAYS.csv`, `clean.py DAYS.csv CLEAN.csv`, then
`test.py CLEAN.csv`. Stations and normals: `python3 snow/make_normals.py EE CLEAN.csv`.
Squares: `make_squares.py`. All numbers: [result.json](result.json).
