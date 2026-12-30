# Tunisia: what is missing, and what could mislead

The map is FLASHMAP ground strokes (Vaisala GLD360), daily cells of 0.25 degrees,
all months 2019-2025, shared onto 0.1 degree cells by `grid.py`: 1,536 cells, all
of them with strokes, and 759,474 counted strokes in `grid.csv`. It is not a
national stroke archive. The GAPS clue says EUMETSAT's MTG Lightning Imager covers
Africa, its Data Store needs an account and the licence has to be checked, and a
national ground network, if there is one, is better. Checked on 2026-12-30 in
English, French and Arabic for the Institut National de la Meteorologie (INM,
meteo.tn): it publishes forecasts, a vigilance map and warnings, and lists
synoptic, agro-meteorological, climatological, rainfall, marine and upper-air
station networks, a seismic network and a planned weather-radar network, but no
lightning detection network and no open lightning stroke archive or download was
found, on meteo.tn or on data.gov.tn, and asking would need an email. FLASHMAP is
the map source rather than WGLC, although WGLC's cells are finer (5 arc-minutes)
and its record longer (2010-2025), because Tunisia's south is Sahara: in review
Egypt and Libya were redrawn from FLASHMAP for exactly that reason, WGLC hardly
hearing the desert. WGLC (WWLLN, monthly, cloud and ground together) repeats the
test in a second network on the same quarter-degree cells and years, and on its
longer record (`second.py`).

- **The second network hears less, but here it hears the same pattern.** On the
  250 quarter-degree cells whose centre is inside the outline, WGLC has 0.62
  times FLASHMAP's ground strokes alone in 2019-2025 (yearly 0.32 to 1.01),
  although WGLC counts cloud and ground strokes together and FLASHMAP only ground
  strokes, so WGLC's true scale is lower still: 0.432 against 0.693 strokes per
  km2 a year. That is a smaller shortfall than Egypt (0.45) and the hearing is
  more even than there: by latitude the ratio is 0.66 south of 33.5 N, 0.73 at
  33.5-35.5 N and 0.54 north of 35.5 N, and by longitude 0.59 west of 9.0 E to
  0.66 east of 10.0 E, so no end of Tunisia is missing from WGLC the way Egypt's
  far south is. The two rank the cells alike (rank correlation 0.97, against
  Egypt's 0.84 and Libya's 0.77) and agree on almost every ratio in test.md;
  they disagree on the single busiest cell (FLASHMAP in the Dorsale at 35.875 N,
  9.125 E; WGLC on the east coast at 35.125 N, 10.875 E), so one bright square
  should not be read as a place. Trust the pattern in both networks; trust
  neither network's absolute scale as a stroke count for a small place.
- **Autumn dominates, and the networks split it differently.** FLASHMAP puts
  36.1 % of strokes in September and 21.8 % in August, 10.6 % in October, and
  under 1 % in each of December, January and February; WGLC puts 31.6 % in
  September and 12.7 % in August but 12.7 % in May and 8.6 % in April, where
  FLASHMAP has 6.8 % and 4.3 %. The WGLC/FLASHMAP ratio by calendar month runs
  from 0.36 in August and 0.52 in July to 1.24 in April, so the summer ranges
  and the spring coast figures rest on the season the two networks hear most
  differently, even though their seasonal ratios agree. All months are used; a
  single-season grid would miss the winter coast (coast against inland 5.70 in
  December to February) or the summer ranges (4.64 in June to August).
- **The years cannot be compared.** FLASHMAP counted strokes in the Tunisia
  cells run from 64,223 in 2022 and 79,387 in 2023 to 171,992 in 2019, with
  126,404 in 2024 and 127,331 in 2025; WGLC in the same cells runs from 44,212
  in 2021 to 115,511 in 2020 over 2019-2025, and from 9,633 in 2011 to 115,511
  in 2020 over its whole record. Some of that is weather - a few autumn storms
  hold much of a year, the ten busiest days holding 19.7 % of all FLASHMAP
  strokes and 1,490 of 2,557 days holding none in Tunisia, the busiest day
  being 2020-09-05 with 21,542 - and some is the networks growing, changing and
  being scaled. Ratios within the same years are used throughout; no
  year-on-year claim is made, and the period halves in test.md (2019-2022
  against 2023-2025) show the main ratios holding in direction, with the
  coast-against-desert size moving most (13.50 then 5.34).
- **The desert is sparse but not empty at this cell size.** No quarter-degree
  land cell is empty in seven years and none holds under 100 strokes; the median
  land cell holds 1,860, the median desert-interior cell 434 and the quietest
  cell 0.030 strokes per km2 a year in the deep south, against 2.528 in the
  busiest Dorsale cell. Odd years against even years rank the cells alike (rank
  correlation 0.87), so the wide pattern repeats; one bright or dark desert
  square alone is still mostly chance. The 0.1 degree grid.csv has no empty
  centre-inside cells either, but that is the sharing-out of quarter-degree
  counts, not finer knowledge: the map's blocks of two or three cells are one
  FLASHMAP cell, and nothing finer than 0.25 degrees should be read from it.
- **Forensics: no truncation, no copied days, UTC days.** FLASHMAP's daily
  counts in the box hold no negative and no non-integer values, and the largest
  cell-day is 3,951 strokes, nowhere near a cap such as 65,535. Nineteen
  non-empty days repeat an earlier day's exact pattern in the Tunisia cells, but
  the most strokes on any such day is 3 - quiet days with one to three strokes
  coinciding, not duplicated storm days. WGLC holds all 192 months of 2010-2025
  with no negative densities, no cell-month at 65,535 or above (largest counted
  cell-month in the box 1,460) and a largest density of 0.6931 strokes per km2
  per day, so no cap is visible there either. FLASHMAP days are UTC days and
  sample rows are timed at the start of their UTC day; WGLC months are calendar
  months. Neither file separates strokes within a day or a month, so no
  time-of-day claim is made, and a storm crossing midnight UTC is split between
  two days in the storm-day resampling.
- **The border is simplified, and taken as drawn.** The repo outline is three
  rings of 165, 15 and 6 points, Natural Earth's: the mainland, Djerba and
  Kerkennah. Cells are kept whose centre is inside it; no cell was added by
  hand. At quarter-degree size Djerba holds one cell centre and Kerkennah none,
  which is a limit of the cells, not a finding about the islands, and test.md
  says so. Edge cells along the Algerian and Libyan borders and both coasts hold
  some strokes from outside, because a cell is about 28 by 24 km and the outline
  is simplified; the southern border in particular is a straight desert line
  that no cell can follow. Western Sahara does not touch Tunisia and no such
  question arises; the outline is used exactly as drawn, which says nothing
  about who should govern anywhere. If the border file changes, `grid.py` will
  pick the cells up by itself.
- **The counts are whole ground strokes, shared out.** FLASHMAP counts are
  whole strokes per cell and day; `grid.py` shares each quarter-degree count
  among the 0.1 degree cells it overlaps and rounds at the end, which is why
  grid.csv holds 759,474 strokes against 775,519 in the quarter-degree cells
  whose centre is inside the outline - the difference is border cells shared
  with sea and neighbours, not lost strokes. The sample is 1,000 of those
  775,519 counted strokes drawn at random, at cell centres, timed at the start
  of their UTC day, kind ground. It shows the shape of the data; it is not
  1,000 located strokes. WGLC's counts are scaled-up densities turned back into
  counted strokes in `second.py`, cloud and ground together, so its totals are
  not whole strokes and are never mixed into the map.
- **Position is a cell, not a strike.** Source cells are about 28 by 24 km and
  grid cells about 10 by 11 km showing the same counts in blocks. Nothing here
  can see a mast, a peak, a slope, a town or Kerkennah, and nothing was tested
  about masts, towers or the ground itself; the AGENTS.md mast check cannot be
  run on cells this coarse, so the test compares the things the cells can show -
  coast, ranges, desert, peninsula, salt flats - against chance by moved
  outlines, fake sets and label swaps. The minimum feature is tens of
  kilometres wide, and test.md reads every group that way.
- **Ground only, in the map.** `count_label` says "strokes to the ground" and
  every sample row is kind ground, because FLASHMAP holds ground strokes only.
  Cloud strokes are missing from the map entirely; WGLC, the second network,
  counts cloud and ground together and still hears fewer, which is the scale
  warning above.

Reproducibility: the FLASHMAP file holds all 2,557 days of 2019-2025;
`fetch.py` for 2025 alone writes 303,041 rows in the box, neighbours and sea
included. `grid.py` rebuilds grid.csv from the same file, `sample.py` the
sample, `test.py` every FLASHMAP figure in test.md and `second.py` every WGLC
figure and the comparison table. FLASHMAP's lat and lon are the south-west
corners of its cells; `fetch.py` reads them that way, and reading them as
centres would move the map half a cell.

- **Regional-totals check.** (2026-12-30, French and Arabic: impacts de foudre par gouvernorat, bilan foudre, and Arabic for lightning count by governorate): INM publishes rainfall by governorate, but no lightning totals by governorate or region, for any year, were found. With no national regional totals to judge the two world grids, the map source stays FLASHMAP for the desert reason above, and WGLC stays the second network.

Licence: FLASHMAP CC BY 4.0 in the Zenodo record and the file, CC BY-SA 4.0
badge in its README; the stricter share-alike reading is followed for anything
made from this data, as in Egypt and Libya. WGLC CC BY-SA 4.0 followed (record
field CC BY, text and README CC BY-SA, as in VE, CY, ME, GR, EG and LY).
Elevation: Copernicus DEM GLO-90, European Space Agency, free to use with
attribution. Borders: Natural Earth, public domain.
