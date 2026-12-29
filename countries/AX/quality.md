# Åland: how good is the data?
Checked 2026-12-29.

The grid is ground strokes in May to September, 2005-2026: 6,860 strokes
in 19 cells of 0.1 degrees whose centre is inside Åland. In the same
period 5,134 ground strokes and 2,552 cloud strokes were located inside
Åland's land polygon itself, out of 99,346 strokes in the bounding box
(which is mostly sea, with edges of Sweden and mainland Finland). The
grid count is larger than the in-Åland count because archipelago cells
are mostly water: a cell whose centre lands on an island also collects
the sea strokes around it. That is the project's cell rule, stated
plainly; the map is an archipelago map, not a land-only map. One further
centre-inside cell in the south-east (59.9 N, 20.9 E, 610 strokes) is
dropped from the grid because the repo's simplified Åland border in
`data/borders.json` does not reach it and the validator rejects cells
outside that border's bounding box; the strokes are still in the sample
and the counts above.

**Why the grid starts in 2005.** The FMI archive reaches back to 1998,
but July probes in the Åland box show the early years are a different
instrument: median stated error for ground strokes inside Åland was
15.8 km in July 1998, 20.4 km in 2000, 13.0 km in 2002 and 18.6 km in
2004, with no cloud strokes separated at all. During 2004 that changes
(June 2004 still 13.6 km median in the box, August 2004 0.8 km with
cloud strokes appearing), and July 2005 is 0.5 km. Finland's own grid
starts in 2004, when cloud/ground separation begins; here the first
full season after the change, 2005, is used so no season mixes the two
regimes.

- **Not cut short.** The three busiest days for ground strokes in Åland
  (29 May 2007, 17 Aug 2008, 28 Aug 2011) were fetched again one day at
  a time instead of in five-day pieces. The counts for the whole
  bounding box matched exactly: 3,911, 2,652 and 1,971 strokes. Exact
  duplicate rows are 12 in 99,346.
- **Quiet days are real, and frequent.** On 3,124 of the 3,366 season
  days no ground stroke was located in Åland; on 464 of those days the
  network still recorded strokes elsewhere in the box, so it was awake.
  The whole 2016 season produced no ground stroke inside Åland at all
  (one cloud stroke), and 2017 only two. Åland lightning is episodic:
  the busiest season, 2007, has 883 in-Åland ground strokes, the
  quietest full seasons a few dozen. One season means little; the map
  is a 22-season average.
- **Positions are good and got better.** Median stated location error
  for ground strokes inside Åland is 0.4 km over 2005-2026, 0.4 km in
  2005-2010, 0.6 km in 2011-2016 (with a long tail: 90th percentile
  7.7 km, driven by 2011-2014) and 0.2 km in 2017-2026, when 62% of
  strokes state an error of 0.2 km or less. Across the box there is no
  east-west falloff worth naming (0.4 km median in every half-degree
  longitude band): Åland sits inside the network, unlike the network
  edges in Estonia or Lithuania.
- **Cloud and ground separation changed over time.** Cloud strokes are
  5% of located strokes in Åland in 2005, 24% in 2008-2011, 46% in
  2015, 62% in 2025 and 90% in the quiet 2026 season. That is the
  network and its classification changing, not the weather; one year's
  count cannot be compared directly with another's.
- **Counting unit.** Rows are strokes, not flashes. A
  multiplicity-preserving refetch of May-September 2023 and 2025 gives
  679 ground strokes and 307 first strokes inside Åland, about
  **2.2 ground strokes per ground flash**. Cloud rows are all first
  strokes.
- **Season.** May to September held all 181 in-Åland ground strokes of
  2024 and all 333 of 2025 in full-year fetches; the only out-of-season
  strokes in the box were three in January 2024, none inside Åland.
  August is the peak month (2,514 of 5,134 in-Åland ground strokes),
  then July (1,407).
- **Licence.** FMI publishes this data in its open data service under
  CC BY 4.0, and that is the licence relied on here, with attribution
  to FMI and the NORDLIS network. Åland has no separate lightning
  archive of its own; it is covered as part of Finland.
- **Not possible with this data:** the exact point struck, and any
  land-versus-sea distinction finer than the stated error. With 20
  cells for an archipelago, the map shows where storms pass, not which
  island they prefer.
