# Does the ice leave Finland's lakes earlier than before? The plan, written before any trend was looked at
31 December 2026.

**Data:** the hydrology service of the Finnish Environment Institute:
1. The day the ice was gone from sight, and the day everything in sight was frozen for the winter, at 126 places on lakes and rivers. The oldest is the Tornio river, from 1753.
2. Ice thickness from a drilled hole, at 165 places, from 1910.

When this was written, only counts, the meaning of the codes, the list of places, and how many dates fall in each month had been seen.

**The yearly figure** is made as for [the lakes' warmth](../../lakes/FI/plan.md): each place is compared only with itself. A fit splits the dates into "when this place usually is" and "how early or late that year was". Places with at least 10 years, years with at least 8 places.

**Main test: the day the ice was gone** (code b4), the last such day between 1 March and 31 July. The middle of all slopes between pairs of years, against 10,000 shuffles of five-year blocks. Two-sided, 5 %.

**Second,** each needing under 1 %:
- the day everything froze for the winter (code x7), the last such day between 1 October and the end of March;
- ice thickness at the end of March: the reading nearest 30 March, at most 7 days away.

**Third, only described:** the Tornio river alone since 1753; lakes south and north of 64 degrees; the days between freezing and ice-out.

**The trap:** a winter when a lake never froze over has no dates at all. The mildest winters are therefore missing from the freezing dates, which would hide some of a change towards mild winters. They are counted.

**Checks:** without the first ten years and without the last ten; made-up years with and without a change.

**Added after looking for faults, still before any trend:**
- An ice-out date goes out if it is 25 days or more earlier or later than expected from at least 4 places within 200 km that year (18 dates, such as 5 March 1990 at Hyrynjärvi, two months before its neighbours).
- A freezing date goes out if it is 45 days or more *earlier* than the same comparison says (5 dates). Later ones stay: in a mild winter a big lake really can wait until February.
- One reading of ice thickness that differs by 25 cm or more, in the same direction, from the readings before and after, all within 20 days of each other, goes out.
- A thickness of 0 at the end of March goes out: zeros were only written down from the 2000s on (34 of them). This hides a little of any thinning.
