# Lithuania: how good is the data?
Checked 2026-12-29.

The grid is ground strokes in May to September, 2014-2026: 658,665 strokes
in 917 cells of 0.1 degrees whose centre is inside Lithuania. In the same
period 658,857 ground strokes and 1,602,325 cloud strokes were located
inside Lithuania itself, out of 3,900,203 strokes in the bounding box
(which also covers parts of Latvia, Belarus, Poland and Kaliningrad).
The grid and in-country ground counts differ because a cell can hold
strokes from just across the border, and a stroke inside Lithuania can
fall in a cell whose centre is outside it.

**Why the grid starts in 2014.** Three Lithuanian detectors (Biržai,
Šilutė, Varėna) joined NORDLIS in March 2014 (Enno et al., Remote Sensing
2021); a fourth at Raseiniai was added later — sources differ on whether
2020, 2021 or 2023, so no single year is claimed here. July probes show
the break plainly: median stated error for ground strokes in the
Lithuania box was 3.9 km in July 2005, 2.7 km in 2010 and 2.0 km in
2013, then 0.8 km in July 2014 and 0.5 km in 2015, while the cloud
share jumped from about 9% (2013) to 42% (2014). Earlier years exist in
the archive but were located from outside the country, so they are not
in the grid.

- **Not cut short.** The three busiest days for ground strokes in
  Lithuania (25 Jul 2016, 28 Jul 2016, 30 Aug 2023) were fetched again
  one day at a time instead of in five-day pieces. The counts for the
  whole bounding box matched exactly: 32,244, 32,913 and 112,071
  strokes. Exact duplicate rows are 20 in 3.90 million.
- **Quiet days are real.** On 1,045 of the 1,989 season days no ground
  stroke was located in Lithuania. On 249 of those days the network
  still recorded strokes elsewhere in the bounding box, so it was awake.
- **Positions are worse in the south and east.** Median stated location
  error for ground strokes is 1.0 km in the southernmost band
  (53.9-54.4 N) against 0.4-0.6 km further north, and rises from 0.3 km
  in the west (21-22 E) to 0.7 km in the east (26-27 E). That is the
  expected falloff toward the Polish, Belarusian and Kaliningrad
  borders, where NORDLIS has no sensors. The tail is long: the 90th
  percentile is 3-4 km in most bands and periods.
- **Cloud and ground separation changed over time.** Cloud strokes are
  46% of located strokes in Lithuania in 2014, 74% in 2020 and 85% in
  2026. That is the network and its classification changing, not the
  weather; one year's count cannot be compared directly with another's,
  and the map is a 13-season average, not a trend.
- **Counting unit.** Rows are strokes, not flashes. A
  multiplicity-preserving refetch of May-September 2026 gives 26,020
  ground strokes and 14,679 first strokes inside Lithuania, about
  **1.8 ground strokes per ground flash**. Cloud rows are all first
  strokes. LHMT's published counts are discharges (cloud-to-ground plus
  intracloud), so they are not directly comparable with either number:
  for April-September 2025 LHMT reports about 53,000 discharges, about
  18,000 of them cloud-to-ground, while this fetch has 29,384 ground
  strokes in May-September 2025, roughly 16,000 flashes at the measured
  ratio — the right shape, given the different months. For May-August
  2024 LHMT reports 22,500 cloud-to-ground discharges against 59,608
  ground strokes here for May-September, which does not reconcile as
  neatly; the difference is flagged rather than explained away.
- **Detector artefact check.** Ground strokes within 1 km of the
  detectors, against the same strokes moved 3-8 km at random:
  Biržai 1.29x chance, Šilutė 1.65x, Varėna 1.44x, Raseiniai 0.89x
  (2021-2026). The first three are mildly above chance on small counts
  (25-43 observed), so a small artefact near detectors cannot be ruled
  out; it does not drive the country-scale map.
- **Season.** May to September held 99.7% of 2024's ground strokes in
  Lithuania but only 91.0% of 2025's, when April was active. The
  season window is a convention, not a law.
- **Licence.** FMI publishes this data in its open data service under
  CC BY 4.0, and that is the licence relied on here, with dual
  attribution to FMI and LHMT as sensor operator. LHMT's own open API
  is CC BY-SA 4.0 but covers station measurements and forecasts, with
  no lightning endpoint found; LHMT also runs a paid bespoke-services
  regime. No LHMT open licence for lightning data was found, so none
  is claimed.
- **Not possible with this data:** the exact point struck. A few
  hundred metres is the best to expect, and only for the best-located
  strokes.

**A round patch in the south with poor positions (added 2026-12-29, when the 1 km map was made).** Within 12 km of 54.25 N 24.50 E there are as many strikes as around it (about 10 per km² against 9, 2014-2026). But hardly any has a stated position error of 1 km or less: 0 to 5 % in the years 2015 to 2024 and 15 % in 2025. 20 to 30 km away it is 36 to 70 %. The middle error there was 2 to 6.5 km up to 2021 and has been 1.8 km since. Why is not known. It does not show on the 0.1 degree map. The 1 km map keeps the big squares there, 24 of them.
