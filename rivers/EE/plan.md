# Does the spring flood come earlier in Estonia's rivers? The plan, written before any trend was looked at
31 December 2026. The idea and traps came from Zwiggy ([#102](https://github.com/esaruoho/gamify-earth/issues/102)); Finland's example then set the reusable test.

**Data:** daily flow in cubic metres a second from Keskkonnaagentuur (Estonian Environment Agency), CC BY 4.0, checked daily series. The current, unchecked year is left out of the test. Hourly operational flow is not mixed in: it is a different, unrevised rating-curve product.

When this was written, station counts, names, first/last days and licence had been seen, but no yearly trend figure. Literature already reports earlier/smaller Baltic spring floods and more winter flow, so a direction is not new; this asks whether Estonia's own gauges show it under these rules.

**Regulation first.** Each station is noted in `regulated.csv`. The main test uses only stations marked `no`: no dam, lake outlet, reservoir or water-supply transfer steers the flow at the gauge (small run-of-river dams downstream of the gauge do not steer it). Narva, Emajõgi below Võrtsjärv, Pirita below the Tallinn supply diversion, Jägala tapped by supply canals, Võhandu at Räpina below its dam, and any gauge below a dam/reservoir/lake outlet stay out, described apart. Nested gauges on one river system: the main list keeps one gauge per system where a downstream gauge contains an upstream one, to avoid counting the same water twice.

**Yearly figure:** each place only with itself (place and year effects separated), places with at least 20 years, years with at least 5 places. Median pairwise slope per decade; chance from 10,000 shuffles of five-year blocks, two-sided.

**Main test (5 % limit):** the day by which half of January–June's water has gone by, as in Finland.

**Second, each needing under 1 %:** day of highest January–June flow; April's share of the whole year's flow (percentage points); winter (December–February) flow, percent of usual; lowest seven-day June–September flow, percent of usual; whole year's flow, percent of usual.

**Described only:** stations that may be regulated / kept apart; south-east upland, Pandivere karst, west lowland and north-coast groups; the longest unregulated records alone.

**What counts:** a year needs at least 90 % of days in the period. Unchecked current year out. Negative flow out. Lone impossible days at unregulated places (under a third of both neighbours or over five times both, and at least 3 m³/s off) out, counted in quality.md. Filled-in straight lines: daily checked data carry no fill flag, so exact repeated-value runs and perfectly linear runs over 30 days are audited in quality.md; if found, they are left out and the amendment dated here.

**Traps:** flow is worked out from level by a rating curve (äravoolukõver, at least 16 gaugings a year); ice lifts level without more water, so fresh winter readings can be too high until checked; weed growth, channel change and dam removals (Sindi 2018–19, Kotka 2016, Painküla 2019) can imitate change. Sensitivity without first/last ten years; made-up years with and without a change for power, wording matched to detection rate.

## Added 31 December 2026, after looking for faults and before any trend
- **Negative flow is real at Rannu-Jõesuu:** 745 days below zero, to −48.5 m³/s, the upper Emajõgi flowing backwards into Võrtsjärv. Those days stay. Negative flow anywhere else would go out; there is none.
