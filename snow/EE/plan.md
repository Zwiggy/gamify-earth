# Is there less snow in Estonia than before? The plan, written before the trend was looked at
31 December 2026.

**Data:** daily snow depth (element DSND, *lumikatte paksus*, centimetres at 06:00 UTC) at the
Keskkonnaagentuur (Estonian Environment Agency) stations in its open climate data, CC BY 4.0,
no key. The research that found it had already seen the row count, the station list, the largest
depth and the gaps, but no yearly figure and no trend.

**Cleaning, following Finland's rules:** a station day given twice with different depths goes
out both times (exact copies keep one); a "no snow" day between two real depths of 10 cm or more
at most 6 days apart goes out, because the stick may not have been read; a one-day spike of
30 cm up or down goes out; a whole station winter goes out if mid-March shows no snow while at
least 5 stations within 100 km all have some and the middle one has 20 cm or more, or if it is
over twice the largest of those stations plus 10 cm. Nulls are missing, never zero.

**The yearly figure:** each station is compared only with itself (place and year split apart,
one value per station and year). Stations need at least 10 years, years at least 8 stations.
The winter still going on (2026/27) is left out of every test.

**Main test: snow depth in the middle of March,** the average of 10-20 March 1991-2026 when at
least 8 of those 11 days were measured. The middle of all slopes between pairs of years,
against 10,000 shuffles of five-year blocks. Two-sided, under 5 % settles it.

**Second, each needing under 1 % to be called settled:**
- days with at least 1 cm of snow, October to May (winter named by its spring year, 1992-2026,
  at most 5 days missing);
- the same with at least 10 cm, and with at least 20 cm, so a centimetre of sensor or ruler
  error cannot make the result;
- mid-January, mid-February and mid-April depth, worked out like mid-March.

**Third, only described:** the main test west and east of 25.5 degrees east; without the first
ten years and without the last ten; with the false-zero days left in; made-up years with no
change and with a set change, to show what this test can and cannot see.
