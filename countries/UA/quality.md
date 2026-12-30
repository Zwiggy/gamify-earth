# Ukraine: what is missing, and what could mislead

The map is the WGLC world grid (WWLLN), monthly cells of 5 arc-minutes, all months
2010-2025, shared onto 0.1 degree cells by `grid.py`: 7,063 cells, 4,292,917 counted
strokes, every centre-inside cell holding strokes (the quietest holds 258, the
busiest 1,615). It is not a national stroke archive. Checked on 2026-12-30 in
English and Ukrainian (lightning, блискавки, грозові розряди, грозопеленгація,
відкриті дані): Ukraine has a national lightning detection system, installed in
2016 by the Ukrainian Hydrometeorological Institute (UHMI) and the Ukrainian
Hydrometeorological Centre (Ukrhydromet), 12 sensors as the Ukrainian segment of
the Earth Networks Total Lightning Network, and UHMI studies publish its
cloud-to-ground results in summary (May to September 2017-2021: about 539,000
ground strokes a year, 0.89 per km2, highest in Odesa, Zaporizhzhia and Mykolaiv
oblasts, lowest in Sumy, Kharkiv and Chernihiv), but no open stroke archive and
no open licence to share those strokes were found on the national weather
service pages or the national open-data portal (data.gov.ua), so they cannot be
used here. EUMETSAT's MTG Lightning Imager, the GAPS clue's fallback, needs an
account. FLASHMAP ground strokes (GLD360, daily, 0.25 degrees, 2019-2025) repeat
the test in a second network (`second.py`), which also compares both networks on
the Romanian, Moldovan, Slovak, Hungarian, Polish and Belarusian cells inside
the bounding box. If the UHMI archive is ever published openly, this country
should be rebuilt from its own strokes, masts and all.

- **War and data quality, stated plainly.** This country has been at war since
  2022, and that is a data-quality question here, nothing else. Explosions and
  artillery are unlikely to mimic the electromagnetic signatures of
  cloud-to-ground strokes, so false positives from them are not expected; but
  sensor, power, coverage and detection-efficiency changes since 2022 are
  possible in any ground network that hears Ukraine, so every headline result
  in test.md is also shown split 2010-2021 against 2022-2025 (and, in the
  second network, 2019-2021 against 2022-2025), with the counted strokes by
  year and region, and a quiet east or south in the later years is not read as
  climate alone. The split matters: in FLASHMAP the whole country falls from
  2.23 ground strokes per km2 a year in 2019-2021 to 1.14 in 2022-2025, the
  south (south of 47 N) from 2.66 to 0.88, the east (east of 35 E) from 2.03
  to 1.06 and the centre and north-west from 2.25 to 1.20; WGLC falls the same
  way (0.59 to 0.36 counted strokes per km2 a year overall, 0.55 to 0.24 in
  the south, 0.51 to 0.39 in the east). Some of that is weather and some may
  be coverage; these grids cannot separate the two, which is why the ratios
  that flip across the split (steppe, Polissia, north against south) are
  marked not settled in test.md, and why the Carpathian lead, which holds in
  both halves in both networks, is stated with its size in each half rather
  than one size for all years. The Kakhovka reservoir box is a special case of
  the same kind: the reservoir drained in June 2023 after its dam was
  breached, so its cells are water and shore in the first years and mostly
  dry bed and river in the last, and its figure is not read as a reservoir
  effect alone.
- **The numbers are too low, about three and a half fold.** On the 1,127
  quarter-degree cells whose centre is inside the outline, this data has 0.28
  times FLASHMAP's ground strokes alone in 2019-2025 (yearly 0.17 to 0.43,
  with 2022 the outlier at 0.56, when FLASHMAP's counted ground strokes fall
  to 474,887 from 1,384,826 in 2021 while WGLC's fall less), close to Poland
  (0.28 on 77 cells inside the box), Romania (0.33), Hungary (0.31) and
  Slovakia (0.33 on 4 cells), and a little above Moldova and Belarus (0.24
  each). WGLC counts cloud and ground strokes together and FLASHMAP only
  ground strokes, so the true scale is lower still: 0.46 strokes per km2 a
  year here against FLASHMAP's 1.61 ground strokes, and against the UHMI
  national system's 0.89 cloud-to-ground strokes per km2 for May to September
  2017-2021. Trust the pattern, not the scale, and only up to a point: the
  two networks rank the cells alike (rank correlation 0.81, weaker than
  Slovenia's 0.96 and Moldova's 0.85) and do not put their busiest
  quarter-degree cell in the same place, though both put it in the
  Carpathians (FLASHMAP centre 49.125 N, 23.375 E; WGLC 48.625 N, 24.375 E).
  The disagreement has a geography: WGLC/FLASHMAP is 0.23 south of 47 N, 0.28
  from 47 to 49 N, 0.30 from 49 to 51 N and 0.26 north of 51 N, and 0.29 west
  of 27 E, 0.27 from 27 to 31 E, 0.28 from 31 to 35 E and 0.30 east of 35 E,
  so the south is where WGLC hears relatively least, and test.md gives the
  second network's figure beside every claim. Ukraine is not a sparse or
  desert country where WGLC hears almost nothing, as in the southern Sahara
  that made Egypt and Libya FLASHMAP-primary: FLASHMAP counts a normal
  temperate density here (1.61 ground strokes per km2 a year, like Moldova's
  1.57 and Poland's strip at 1.56) and WGLC hears the same pattern at a lower
  scale, as in Romania across the border, so the longer WGLC record stays the
  map source and FLASHMAP repeats the test.
- **Summer is under-weighted.** The WGLC/FLASHMAP ratio by calendar month is
  0.24 to 0.32 in June to August but 0.36 to 0.79 in September to May (and
  near zero strokes in December to February in both). The grid's strokes are
  29.7 % in June, 24.9 % in July, 19.5 % in May, 15.9 % in August and 5.9 %
  in September, and almost none from November to March; FLASHMAP puts 35.2 %
  in June, 28.5 % in July, 17.6 % in August, 11.5 % in May and 4.4 % in
  September. Ukraine is a late-spring and summer lightning country in both
  networks, with an autumn season on the Black Sea coast, but the summer
  figures are the least exact, and the winter ratios in test.md rest on very
  few strokes and are shown for completeness, not read as results.
- **The years cannot be compared.** Counted strokes in the grid run from
  42,352 in 2011 and 58,752 in 2010 to 490,994 in 2016 and 409,958 in 2019,
  with 2022 to 2025 (267,619, 248,467, 128,555 and 174,793) standing low after
  2019 to 2021. That is the WWLLN network growing and changing, and since 2022
  possibly coverage changing too, not the weather. Ratios within the same
  years are used throughout; no year-on-year claim is made. The period halves
  in test.md show several ratios moving across the network's growth and the
  war split — the north against the south from 0.83 to 0.95 across the halves
  and 0.80 to 1.45 across the war split, the steppe from 1.05 to 0.91 and
  1.07 to 0.65, Polissia from 0.87 to 0.82 and 0.81 to 1.00 — while the
  Carpathians (1.71 and 1.82 across the halves, 1.68 and 2.15 across the war
  split), the coast against its paired sea (1.29 and 1.28; 1.29 and 1.27) and
  the Dnipro corridor (0.93 and 1.06; 1.01 and 0.95) hold their direction in
  both. Where a pooled figure and the mean of yearly ratios differ, both are
  shown, because the busy years carry the pooled figure.
- **The border is simplified, and taken as drawn.** The repo outline is two
  rings, 623 points and 10 points, spanning 22.13-40.13 E and 45.23-52.35 N,
  and it is taken whole: the main ring runs east to 40.13 E, including the
  Donbas, and its southern edge in the 33-35 E stretch stops at the Crimean
  isthmus at about 45.7-46.2 N, so the Crimean peninsula south of that line
  is not inside the outline as drawn; the small second ring is the Tendra and
  Kinburn spit coast. No cell was added or removed by hand, and none of the
  7,063 centre-inside cells is empty, so no missing-cell border fault is
  hiding here. Edge cells hold some strokes from across the border, because a
  cell is about 8 by 11 km and the outline is simplified. 191 cells have a
  land share under 0.99 in `elevation.csv`, almost all of them on the Black
  Sea and Sea of Azov coast and the Danube delta; the reservoir and lake
  surfaces count as land in the DEM, so land share says nothing about their
  water. Across the borders, Romania and Hungary to the west are lit from
  this same world grid (Romania's high ground at least 700 m gets 1.45 times
  its lower land and its Danube delta 0.51 times the rest, countries/RO;
  Hungary's high ground at least 300 m gets 1.25 times, countries/HU), Poland
  and Belarus to the north are lit from other networks, and Moldova and
  Slovakia are not on the board yet; on the cells inside the bounding box the
  two networks disagree by a similar amount in all of them (WGLC/FLASHMAP
  0.24 to 0.33) at similar densities (FLASHMAP 1.53 to 2.55 ground strokes
  per km2 a year, the high end on Slovakia's 4 cells), so nothing at the
  border looks like a network edge, except the south, where Ukraine's own
  ratio (0.23) is the lowest of any band.
- **The counts are not whole strokes.** Every stroke the network heard counts
  as more than one after the authors' scaling-up. `fetch.py` rounds each cell
  and month to a whole number; `grid.py` shares source cells among the 0.1
  degree cells they overlap and rounds at the end, which differs by 17 counted
  strokes against the unrounded total (4,292,900 in test.py against 4,292,917
  in grid.csv). No cell-month in the box is anywhere near a truncation limit:
  the largest holds about 420 counted strokes, the 192 months from January
  2010 to December 2025 are all present, and there are no duplicate rows in
  the sample. The sample is synthetic in the same way: 1,000 rows taken evenly
  through the 4,267,158 counted strokes whose source cell centre is inside the
  outline, at cell centres, timed at the start of their month, kind unknown,
  spread from May 2010 to October 2025. It shows the shape of the data; it is
  not 1,000 real strokes.
- **Position is a cell, not a strike.** Source cells are about 9 km and grid
  cells about 8 by 11 km. Nothing here can see a mast, a peak, a slope or a
  reservoir shore, and nothing was tested about masts, towers or the ground
  itself; Poland's and Germany's mast results show what single strokes could
  test here if Ukraine's were open. The minimum feature these cells can show
  is a mountain range, a coast, a wide river corridor, a large reservoir or
  lake, a steppe or a forest lowland. Elevation is a cell mean from sampled
  DEM points: the highest sampled point is 1,972 m and the highest cell mean
  1,432 m, below Hoverla's 2,061 m, so the top band is high Carpathian cells,
  not summits.
- **Cloud and ground are not separated.** `count_label` says "strokes in
  clouds and to the ground" and every sample row is kind unknown, because
  WWLLN does not separate them. FLASHMAP, the second network, is ground
  strokes only, which is part of why the scale comparison above is a lower
  bound on what WGLC misses.

Reproducibility: `fetch.py` for 2025 alone writes 431,015 rows in the box;
`grid.py` rebuilds grid.csv from the same file, `sample.py` the sample,
`test.py` every figure in test.md and `second.py` every figure from the second
network and the neighbour strips. FLASHMAP's lat and lon are the south-west
corners of its cells; `second.py` reads them that way.

Licence: WGLC CC BY-SA 4.0 followed (the Zenodo record's licence field says
CC BY 4.0, its text and README say CC BY-SA 4.0; the stricter one is followed,
as in countries/VE, CY, ME, GR, AM, GE, AZ, LB, IL, AL, BA, HR, RS, MK, BG, RO,
HU, SI and MD). FLASHMAP CC BY 4.0 in its record and file, CC BY-SA in its
README. Elevation: Copernicus DEM GLO-90, European Space Agency, free to use
with attribution. Borders: Natural Earth, public domain.
