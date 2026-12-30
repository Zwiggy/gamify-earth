# Algeria: what is missing, and what could mislead

The map is FLASHMAP ground strokes (Vaisala GLD360), daily cells of 0.25 degrees,
all months 2019-2025, shared onto 0.1 degree cells by `grid.py`: 21,364 cells, all
of them with strokes, and 4,061,362 counted strokes in `grid.csv`. It is not a
national stroke archive. The GAPS clue says EUMETSAT's MTG Lightning Imager covers
Africa, its Data Store needs an account and the licence has to be checked, and a
national ground network, if there is one, is better. Checked on 2026-12-30 in
English, French and Arabic for the Office National de la Meteorologie (ONM, Meteo
Algerie, meteo.dz): it publishes forecasts, a vigilance map and warnings, and its
observation network is described as surface, radiosonde, climatological and coastal
stations and weather radars, but no lightning detection network and no open
lightning stroke archive or download was found, on meteo.dz or elsewhere, and
asking would need an email. FLASHMAP is the map source rather than WGLC, although
WGLC's cells are finer (5 arc-minutes) and its record longer (2010-2025), because
most of Algeria is Sahara: in review Egypt and Libya were redrawn from FLASHMAP for
exactly that reason, WGLC hardly hearing the desert. WGLC (WWLLN, monthly, cloud
and ground together) repeats the test in a second network on the same
quarter-degree cells and years, and on its longer record (`second.py`).

- **The second network hears far less, and hears the desert worst.** On the 3,413
  quarter-degree cells whose centre is inside the outline, WGLC has 0.33 times
  FLASHMAP's ground strokes alone in 2019-2025 (yearly 0.16 to 0.62), although
  WGLC counts cloud and ground strokes together and FLASHMAP only ground strokes,
  so WGLC's true scale is lower still: 0.082 against 0.249 strokes per km2 a year.
  That is a larger shortfall than Tunisia (0.62) and Egypt (0.45), and the hearing
  is uneven: by latitude the ratio is 0.17 south of 25.0 N, 0.29 at 25.0-32.0 N,
  0.38 at 32.0-35.0 N and 0.47 north of 35.0 N, and by longitude 0.25 west of
  0.0 to 0.39 at 4.0-8.0 E, so WGLC's north-against-south, coast-against-desert
  and Aures figures run larger than FLASHMAP's, and its Hoggar and Tassili figures
  run at level where FLASHMAP leans busy. The two rank the cells alike (rank
  correlation 0.80, against Tunisia's 0.97, Egypt's 0.84 and Libya's 0.77) and
  agree on the busiest cell (35.375 N, 6.875 E in the Aures in both), but they
  disagree on the Hoggar, the Tassili and the size of the desert contrasts, and
  test.md marks those not settled. Trust the pattern both networks show; trust
  neither network's absolute scale as a stroke count for a small place, and do not
  read a WGLC desert figure as the desert's own.
- **Late summer dominates, and the networks split it differently.** FLASHMAP puts
  28.5 % of strokes in September and 25.1 % in August, 11.0 % in July, and under
  1 % in each of December, January and February; WGLC puts 22.3 % in September and
  15.5 % in August but 13.8 % in May and 11.0 % in April, where FLASHMAP has
  9.7 % and 3.2 %. The WGLC/FLASHMAP ratio by calendar month runs from 0.20 in
  August and 0.22 in July to 1.12 in April, so the summer Hoggar and the spring
  coast figures rest on the season the two networks hear most differently, even
  though their seasonal ratios agree in direction. All months are used; a
  single-season grid would miss the winter coast (coast against inland 28.00 in
  December to February) or the summer Hoggar (1.83 against the lower land in June
  to August, 0.06 in winter).
- **The years cannot be compared, and the last two years are far busier.**
  FLASHMAP counted strokes in the Algeria cells run from 303,313 in 2022 and
  324,375 in 2020 to 937,736 in 2024 and 982,177 in 2025, with 689,356 in 2019;
  WGLC in the same cells runs from 111,203 in 2023 to 369,624 in 2025 over
  2019-2025, and from 22,263 in 2011 to 369,624 in 2025 over its whole record.
  Some of that is weather - the ten busiest days hold 8.1 % of all FLASHMAP
  strokes and 722 of 2,557 days hold none in Algeria, the busiest day being
  2024-09-05 with 41,429 - and some is the networks growing, changing and being
  scaled, which is the likely reading of the 2024-2025 jump and of the Hoggar
  lead appearing only in 2023-2025 (0.72 in 2019-2022, 2.16 in 2023-2025). Ratios
  within the same years are used throughout; no year-on-year claim is made, and
  the period halves in test.md show the main ratios holding in direction, with
  the coast-against-desert size moving most (10.53 then 3.20) and the Hoggar
  flipping, which is why the Hoggar is not settled.
- **The desert is sparse but not empty at this cell size.** No quarter-degree
  land cell is empty in seven years and only 4 hold under 100 strokes; the median
  land cell holds 712, the median desert-interior cell 570.5 and the quietest cell
  0.015 strokes per km2 a year on the south-eastern border, against 2.124 in the
  busiest Aures cell. Odd years against even years rank the cells alike (rank
  correlation 0.70), so the wide pattern repeats; one bright or dark desert
  square alone is still mostly chance, and the dark erg patches on the map are
  regions, not single squares. The 0.1 degree grid.csv has no empty centre-inside
  cells either, but that is the sharing-out of quarter-degree counts, not finer
  knowledge: the map's blocks of two or three cells are one FLASHMAP cell, and
  nothing finer than 0.25 degrees should be read from it.
- **Forensics: no truncation, one copied-looking day, UTC days.** FLASHMAP's
  daily counts in the box hold no negative and no non-integer values, and the
  largest cell-day is 5,235 strokes, nowhere near a cap such as 65,535. Seven
  non-empty days repeat an earlier day's exact pattern in the Algeria cells: six
  hold 1 to 3 strokes, quiet days coinciding, but one, 2022-10-02 repeating
  2022-10-01 exactly across all 3,413 cells with 241 strokes, looks copied rather
  than coincidental. It is 241 strokes in 4,050,077 and moves no ratio at the
  precision shown, but it is stated here rather than smoothed over. WGLC holds all
  192 months of 2010-2025 with no negative densities, no cell-month at 65,535 or
  above (largest counted cell-month in the box 1,460) and a largest density of
  0.6931 strokes per km2 per day, so no cap is visible there either. FLASHMAP
  days are UTC days and sample rows are timed at the start of their UTC day; WGLC
  months are calendar months. Neither file separates strokes within a day or a
  month, so no time-of-day claim is made, and a storm crossing midnight UTC is
  split between two days in the storm-day resampling.
- **The border is simplified, and taken as drawn, Western Sahara included.** The
  repo outline is one ring of 381 points, Natural Earth's. Cells are kept whose
  centre is inside it; no cell was added by hand. Algeria borders Morocco and
  Western Sahara to the west and south-west, and the repo's Morocco and Western
  Sahara outlines overlap each other in that corner of the box; both are used
  exactly as drawn for the sea test, the Algeria outline alone decides which cells
  are Algeria, and none of this says anything about who should govern anywhere.
  Edge cells along every border and the coast hold some strokes from outside,
  because a cell is about 28 km across and the outline is simplified; the long
  straight desert borders in particular are lines no cell can follow. If the
  border file changes, `grid.py` will pick the cells up by itself.
- **The counts are whole ground strokes, shared out.** FLASHMAP counts are whole
  strokes per cell and day; `grid.py` shares each quarter-degree count among the
  0.1 degree cells it overlaps and rounds at the end, which is why grid.csv holds
  4,061,362 strokes against 4,050,077 in the quarter-degree cells whose centre is
  inside the outline - the difference is border cells shared with sea and
  neighbours, not invented strokes. The sample is 1,000 of those 4,050,077 counted
  strokes drawn at random, at cell centres, timed at the start of their UTC day,
  kind ground. It shows the shape of the data; it is not 1,000 located strokes.
  WGLC's counts are scaled-up densities turned back into counted strokes in
  `second.py`, cloud and ground together, so its totals are not whole strokes and
  are never mixed into the map. Elevation is averaged over the sampled DEM points
  above 0 m in each 0.1 degree cell; 46 grid cells, in the chotts and on the
  coast, have no sampled point above 0 m and carry mean elevation 0, and 175 cells
  have land share under 0.99, which is stated so the under-100 m band is read as
  coast and salt-flat cells, not as a surveyed height.
- **Position is a cell, not a strike.** Source cells are about 28 km north-south
  and 24 to 27 km east-west and grid cells about 10 by 11 km showing the same
  counts in blocks. Nothing here can see a mast, a peak, a slope, a town or an
  oasis, and nothing was tested about masts, towers or the ground itself; the
  AGENTS.md mast check cannot be run on cells this coarse, so the test compares
  the things the cells can show - coast, Atlas, Aures, Hoggar, Tassili, sand seas,
  desert - against chance by moved outlines, fake sets and label swaps. The
  minimum feature is tens of kilometres wide, and test.md reads every group that
  way.
- **Ground only, in the map.** `count_label` says "strokes to the ground" and
  every sample row is kind ground, because FLASHMAP holds ground strokes only.
  Cloud strokes are missing from the map entirely; WGLC, the second network,
  counts cloud and ground together and still hears far fewer, which is the scale
  warning above.

Reproducibility: the FLASHMAP file holds all 2,557 days of 2019-2025; `fetch.py`
for 2025 alone writes 2,394,702 rows in the box, neighbours and sea included.
`grid.py` rebuilds grid.csv from the same file, `sample.py` the sample, `test.py`
every FLASHMAP figure in test.md and `second.py` every WGLC figure and the
comparison table. FLASHMAP's lat and lon are the south-west corners of its cells;
`fetch.py` reads them that way, and reading them as centres would move the map half
a cell.

- **Regional-totals check.** (2026-12-30, French and Arabic: impacts de foudre par wilaya, bilan annuel foudre, and Arabic for lightning count by wilaya): ONM publishes thunderstorm warnings by wilaya, but no lightning totals by wilaya or region, for any year, were found. With no national regional totals to judge the two world grids, the map source stays FLASHMAP for the desert reason above, and WGLC stays the second network.

Licence: FLASHMAP CC BY 4.0 in the Zenodo record and the file, CC BY-SA 4.0 badge
in its README; the stricter share-alike reading is followed for anything made from
this data, as in Egypt, Libya and Tunisia. WGLC CC BY-SA 4.0 followed (record field
CC BY, text and README CC BY-SA). Elevation: Copernicus DEM GLO-90, European Space
Agency, free to use with attribution. Borders: Natural Earth, public domain.
