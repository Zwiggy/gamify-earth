# Does more rain fall in Estonia than before? The plan, written before the trend was looked at
31 December 2026.

**Data:** daily precipitation, rain and melted snow together (element DPREC,
*Sademed (ööpäeva summa)*, millimetres), at the Keskkonnaagentuur (Estonian
Environment Agency) stations in its open climate data, CC BY 4.0, no key.
The research that found it had already seen the row count, the station list,
the largest day and the gaps, but no yearly figure and no trend. A day runs
from 18:00 UTC to 18:00 UTC and is named by the date it ends, checked
against the hourly series. 0.0 is a dry day or a trace too small to measure;
a missing day is null in the service and empty in fetch.py's output, never
zero.

**The trap: the gauge changed, in stages.** Daily precipitation was measured
by hand with Tretyakov gauges, four times a day until 2002. Automatic
stations came from September 2003 with tipping-bucket gauges that catch only
liquid precipitation, in the warm season at many stations. Weighing gauges
that catch snow too replaced them in September-November 2010 (Tallinn-Harku
already in February 2006), and the daily figure became the sum of the
automatic hourly values, station by station; at the two staffed stations,
Tallinn-Harku and Tartu-Tõravere, that switch shows only from 2024. A new
gauge can catch more, above all snow, and look like a change in the weather.
So:

- 2003-2011, the changeover years, are left out of every test.
- **A year is only ever compared with years measured the same way:** the
  manual years 1991-2002 and the automatic weighing-gauge years 2012-2026.
  The slope is the middle of all slopes between pairs of years inside those
  two stretches, never across.
- The winter still going on (2026/27) and the unfinished year 2026 are left
  out of the winter and year tests. Summer and autumn 2026 are complete and
  stay in.

**Main test: summer, June to August.** Rain is caught better than snow, so
summer is the season the gauges harm least. A station's summer counts if at
most 3 days are missing. A fit splits the totals into "what this station
usually gets" and "what that summer was like". Stations with at least 10
summers, summers with at least 15 stations. The slope is tested against
10,000 shuffles that move blocks of five years inside each gauge stretch.
Two-sided, under 5 % settles it.

**Second,** each needing under 1 % to be called settled:

- winter (December to February, named by its January year), spring (March
  to May) and autumn (September to November) totals, worked out like summer;
- the whole year, 1991-2002 and 2012-2025, at most 10 days missing;
- summer days with 1 mm or more, and with 20 mm or more. Days with 0.1 mm
  are not tested: a trace folds into 0.0, so that count moves with the
  gauge's smallest step, not only with the weather.

**Cleaning, following Finland's rules:** a station day given twice with
different amounts goes out both times (exact copies keep one); nulls are
missing. A single day goes out if at least 5 stations within 60 km measured
that day and none of them got a tenth of its amount: from May to September
for days of 80 mm or more, in other months for days of 30 mm or more. A
station's whole year goes out if its total is under half or over double the
middle one of the stations within 150 km (at least 3 of them, years with at
least 350 days only).

**Third, only described:** each gauge stretch on its own; the careless test
that ignores the gauge change, to show what it would have claimed; the main
test without Tallinn-Harku and Tartu-Tõravere, whose daily source switched
late; west and east of 25.5 degrees east; made-up years with no change and
with a set change, to show what this test can and cannot see. The monthly
series of the same service is used only to check the daily sums, never as a
second network: it is the same gauges.
