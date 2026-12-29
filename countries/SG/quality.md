# Singapore: how good is the data?
Checked 2026-12-28. Singapore's own network (NEA, Meteorological Service Singapore), single events with time and place, 1 January to 27 December 2026 in Singapore time. `check.py` prints the figures below.

- **Nearly everything was received.** All 361 days were fetched. A full day is 720 two-minute batches: 297 days have all 720, 64 have fewer, and the shortest has 673 (3 May). 99.7 % of all batches are there. Whether a missing batch was empty or lost cannot be told from the answer.
- **Almost all events are cloud lightning.** 10,326,653 events: 273,272 marked G (cloud to ground) and 10,053,381 marked C (cloud to cloud). Ground is 2.6 % overall and between 1.0 % and 3.4 % in every month, so the marking did not change during the year. The map counts ground only.
- **These are strokes, not flashes.** Of the first 200,000 ground events, two thirds come less than half a second after the one before. So one flash is counted several times, as in most stroke data.
- **The country is small against the grid.** The project's outline of Singapore covers 513 km² (it was made finer after this was first written, and the figures inside it were counted again) and gets three 0.1 degree cells: 4,810, 2,713 and 1,791 ground strokes from west to east. Inside the outline there are 15,658 ground strokes, 30.9 per km² per year, and 1,773,827 cloud events. `closeup.png` (from `closeup.py`) shows the same data on 2.2 km cells.
- **The service covers a rectangle,** 0.95-1.65 N, 103.25-104.5 E, about 140 by 78 km, with Singapore near the middle. Events outside are not given. Inside it no 2.2 km cell is empty, and the picture has no stripes and no ring around a sensor. There is more to the north-west (Johor) and less to the east and south-east; over one year that may be single storms.
- **One year only.** The ten busiest days hold 15 % of the ground strokes; the busiest, 14 April, has 5,687. A cell's count can rest on a few storms. The archive starts on 31 January 2025, so a second year can be added.
- **The season and the hours look right.** April (54,345 ground strokes) and November (42,654) are the busiest months, January (2,065) the quietest, which fits the two monsoon changes. Ground strokes peak from 1 to 5 in the afternoon, Singapore time.
- **Positions have four decimals** (about 11 m), but the network gives no position error and no peak current, so how exact a position is cannot be told. `test.md` gives a hint: an effect of tall things shows within 300 m, if at all.
- **No event is listed twice** (same millisecond, place and type).
- **27 December is the last day:** the year was fetched on the 28th and a day that is still going on is never kept.
- **The whole year was fetched a second time,** separately, for the review on 2026-12-29: the same 361 days, the same 10,326,653 events, the same map and the same test, to the last figure.

**Not checked:** against any other network. The world grid used elsewhere in this project ends in 2025, so it does not overlap this year; with 2025 fetched it could be compared. How many strokes the network misses is not known.

Contains information from Lightning Observation (NEA) accessed on 2026-12-28 from data.gov.sg, which is made available under the terms of the Singapore Open Data Licence version 1.0, https://data.gov.sg/open-data-licence .
