# Does more rain fall in Finland than before? The plan, written before any trend was looked at
31 December 2026.

**Data:** rain and melted snow, measured once a day at the stations of the Finnish Meteorological Institute, 1844-2026. When this was written, only counts, codes and the largest single days had been seen, for the years up to 1954.

**The trap: the gauge changed.** Finland measured with the Wild gauge from 1909 and with the Tretjakov gauge from 1981-1982. The new one catches more, above all snow: about 33 mm a year more over the whole country ([Tuomenvirta 2004](https://hdl.handle.net/10138/23161)). A plain line through all the years would call that rain. So:
- Years before 1909 are not used in the test.
- 1981 and 1982 are left out.
- **A year is only ever compared with years measured with the same type of gauge.** The slope is the middle of all slopes between pairs of years inside 1909-1980 and inside 1983-2026, never across.

**Main test: summer, June to August.** Rain is caught better than snow, so summer is the season the gauges harm least. A station's summer counts if at most 3 days are missing. A fit splits the totals into "what this station usually gets" and "what that summer was like". Stations with at least 10 summers, summers with at least 30 stations. The slope is tested against 10,000 shuffles that move blocks of five years inside each gauge period. Two-sided, 5 %.

**Second,** each needing under 1 %: the same for winter (December to February), spring (March to May), autumn (September to November); and for summer, the number of days with 1 mm or more, and the number of days with 20 mm or more.

**Checks:** made-up years without a trend should pass about 5 % of the time; the largest single days are looked at one by one; and each gauge period is described on its own.

**Added after looking for faults, still before any trend:**
- Some stations share their exact coordinates with another one, and the service's answer does not say which is which. Days where such a pair disagrees go out.
- A single day goes out if at least 5 stations within 60 km measured that day and none of them got a tenth of its amount: from May to September for days of 80 mm or more, in other months for days of 30 mm or more. Real cloudbursts are small, so the summer limit is high on purpose.
- A station's whole year goes out if its total is under half or over double the middle one of the stations within 150 km (at least 3 of them).
