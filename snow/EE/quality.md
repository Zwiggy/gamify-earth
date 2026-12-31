# Estonia's snow: what is good and what could mislead

- **How much there is:** 264,576 rows fetched from 21 stations, 1991-01-01 to 2026-12-30;
  264,431 station days kept after cleaning, 64,033 of them with at least 1 cm. Whole
  centimetres, measured once a day at 06:00 UTC (08:00 Estonian winter time) at three snow
  stakes by the station, by the agency's own description (*lumikatte mõõtmine*); some stations
  also have automatic ultrasonic sensors, and the service does not say which station changed
  when, so a method change cannot be split out here. That is why the test also counts days
  over 10 and 20 cm, where a centimetre of ruler or sensor error cannot make the result.
- **"No snow" here really is no snow, as far as the trap can be checked.** Finland's rule —
  a zero between two real depths of 10 cm or more at most 6 days apart — finds **none** in
  Estonia, and none within 10 days either. Looser patterns exist (53 zeros between depths of
  5 cm or more within 3 days), which is what a thaw and fresh snow look like; they are kept.
  So the false-zero sensitivity in the plan is identical to the main result: nothing was
  taken out by that rule.
- **Duplicates:** 63 exact duplicate rows, all on three days in 2026 (10 September, 12 October,
  10 December, every station twice). One copy kept. No station day is given twice with
  different depths. 82 rows are null (missing), never read as zero.
- **Nothing impossible:** no negative depths, no June-August snow at all, no one-day spike of
  30 cm, no station winter unlike all its neighbours by Finland's rule. The deepest is 82 cm
  at Jõhvi on 12 March 2011. The largest one-day rise is 38 cm at Väike-Maarja on
  10 December 2010, in a storm that raised every station. Estonia's official record, 104 cm
  at Lasnamäe in February 1924, is from before this series and is not in it.
- **Gaps are station breaks, not quiet weeks:** Narva has nothing 2000-11-01 to 2013-11-30,
  Pärnu nothing 2005-01-01 to 2018-08-31, Sõrve nothing 1993-05-01 to 1994-12-31, Tooma
  nothing 2018-01-01 to 2020-09-30, Vilsandi missing July-October 1991, Võru missing
  February-April 2019. Every other station is complete but for the 82 nulls. The test
  compares each station only with itself, so a station that is away for a decade cannot
  fake a change; it only makes those years thinner (19 stations in 2005-2012, 21 again
  from 2020).
- **Two stations moved a little:** the service's own metadata gives Narva and Pärnu a second
  place a few hundred metres away after their long gaps (Pärnu also 3.0 m to 1.5 m height).
  The test without both is in test.md and changes nothing.
- **Depth is not amount.** 40 cm of fresh snow can hold less water than 20 cm of old snow.
  Estonia's route measurements weigh it (*lume veevaru*), but no open daily series for them
  was found, so there is no second opinion here like Finland's snow walks. ECA&D and GHCN
  carry these same stations under non-commercial terms; using them would break the licence
  rule and still not be independent.
- **"Usual" means 1991-2026,** all 21 stations, from `snow/make_normals.py`. It is not the
  official 30-year average. The squares are worked out between the stations
  (`make_squares.py`, inverse distance squared), not measured in the squares; the islands
  and the south-east corner are the thinnest covered.
- **The live reading is yesterday's.** A day's 06:00 UTC depth is published the next day
  (about 03:01 UTC), so the live entry asks for the newest three days and shows each
  station's newest reading with its date, never as if it were this morning's.
