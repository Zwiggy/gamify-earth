# Estonia's rain: what is good and what could mislead

- **How much there is:** 316,377 station days fetched from 25 stations,
  1 January 1991 to 30 December 2026; 316,030 kept after cleaning. Twenty-four
  stations start in 1991; Roomassaare starts on 5 December 2007. Narva is
  missing from November 2000 to December 2013, Sõrve through 1993-94, and
  Pakri has winter gaps in 2004-2010. The wider agency network also has
  precipitation-only stations (Altja, Kassari, Koodu, Laimjala, Otepää,
  Piigaste, Tudu, Tuulemäe in recent yearbooks), but no open daily history for
  them was found; the 25 here are what the open climate service offers. Older
  Estonian records exist (the agency's climate data reach back to 1865 and its
  yearbooks rank national years from 1922), but this service starts in 1991,
  and no longer open daily series was found: ECA&D carries older Estonian
  stations under non-commercial terms, so it is not used.
- **The gauge changed, in stages.** Manual Tretyakov gauges, read four times a
  day until 2002; automatic tipping-bucket gauges from September 2003, which
  catch only liquid precipitation and at many stations only in the warm
  season; weighing gauges that catch snow too from September-November 2010
  (Tallinn-Harku in February 2006). The daily figure then became the sum of
  the automatic hourly values, station by station; at the staffed
  Tallinn-Harku and Tartu-Tõravere that switch shows only from 2024. Each
  change can catch a different share, above all of snow. The test therefore
  compares only 1991-2002 with itself and 2012-2026 with itself, and leaves
  2003-2011 out. Stations also moved: Pärnu a few kilometres and 10 m down in
  2016, Pakri in 2003, and Kunda, Narva, Ruhnu and Valga by smaller amounts.
  Each station is compared only with itself, which removes a fixed site
  difference but not a change of catch at that station.
- **Every gauge misses some.** Wind blows drops and flakes past it, worst for
  snow. The service does not say whether its values are corrected or
  homogenised, so they are taken as measured. A usual year at the middle
  station is 655 mm, from 554 mm at Roomassaare to 741 mm at Pärnu, near the
  agency's published national norm of 662 mm.
- **0.0 means dry or a trace.** There is no trace code and no value between 0
  and 0.1 mm, so precipitation too small to measure folds into 0.0. Counts of
  days with 0.1 mm or more therefore move with the gauge's smallest step and
  are not tested; days with 1 mm or more are. A missing day is null, never
  zero: 164 nulls, mostly Pakri winters. Missing also appears as absent rows
  in the station gaps above, so completeness was checked against the
  calendar.
- **A day ends at 18:00 UTC.** The daily figure equals the sum of the hourly
  values labelled 19 UTC the day before to 18 UTC on the date given, checked
  exactly in recent station-months, including Pärnu's wettest day. That is
  20:00 to 20:00 local in winter and 21:00 to 21:00 in summer, not a calendar
  day. One study says the manual accumulation time changed to 06:00 UTC in
  2005; that does not match this service's daily-against-hourly behaviour in
  any sampled month, so it is not assumed here.
- **Left out: 347 station days** (0.1 %): 164 missing, 127 exact duplicate
  rows (the service republished some 2026 days, Vilsandi one day many times),
  and 56 rows where a station day was given twice with different amounts, all
  of them Kihnu in 2026. No single day was far above everything around it and
  no station year was unlike its neighbours, under Finland's rules. The
  largest days were looked at one by one: 122.4 mm at Pärnu on 4 September
  2026, 115.7 mm at Jõhvi on 26 August 2008 and 109.7 mm at Sõrve on 18 May
  2013, each with heavy rain at neighbouring stations the same day, so none
  reads as a lost decimal point. Every station writes dry days: 44 % of days
  at Jõhvi to 57 % at Ruhnu.
- **The monthly series agrees, until 2026.** The same service's monthly sums
  (element DPREC in the monthly table, whose name still says "daily sum")
  match the sum of the daily rows in 99.8 % of station-months before 2026.
  In 2026 they often differ, by up to 26 mm in a month, and daily rows were
  republished months later, so 2026 is provisional and the fetch date matters:
  this fetch was made on 31 December 2026. The monthly series is the same
  gauges, so agreement checks the arithmetic, not the weather. As a second
  arithmetic check, the station-mean year here is 689 mm in 2023 and 716 mm
  in 2025, against the agency yearbooks' national means of 689 and 714 mm.
- **"Usual" means 1991-2026,** for all 25 stations, each with at least 8
  years of every month. It is not the official 30-year average, and it mixes
  the manual and automatic gauges, so it describes the record as measured.
- **Squares** are worked out between the stations, not measured in them: each
  square takes the stations' usual year weighted by one over distance
  squared. The wettest square, 730 mm, is by Pärnu; the driest, 557 mm, is on
  Saaremaa by Roomassaare. A small wet hill between stations can be missing.
- **No live entry.** The climate service publishes a day the next morning,
  hourly values included, so it cannot show rain now. The agency's
  observations XML is current and covers about 154 stations, but it sends no
  CORS header, so web pages cannot read it, and it keeps no history. Its
  radar files are open too, but only from 2023 and as estimates aloft, not
  gauge amounts; the gauges are the truth on the ground.
- **Other sources found and not used,** searched in Estonian and English:
  GPCC and E-OBS_EU grids are built from these same gauges, so they would not
  be a second opinion (E-OBS_EU also needs a CDS account); ERA5 precipitation
  is a model quantity and GPM IMERG a satellite estimate, both behind
  account gates; whole-Europe E-OBS and ECA&D are non-commercial only; KESE
  holds precipitation chemistry, not amount; the Tartu climate explorer
  presents this same agency data again; TalTech and road-weather gauges have
  no open history. None of them settles anything the gauges here do not.
