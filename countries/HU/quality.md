# Hungary: what is missing, and what could mislead

The map is the WGLC world grid (WWLLN), monthly cells of 5 arc-minutes, all months
2010-2025, shared onto 0.1 degree cells by `grid.py`: 1,108 cells, 878,056 counted
strokes, every centre-inside cell holding strokes (the quietest holds 283, the busiest
1,622). It is not a national stroke archive, though Hungary has one of a kind.
Checked on 2026-12-30 in English and Hungarian (villám, villámlás, villámlokalizáció,
nyílt adatok): HungaroMet (HungaroMet Magyar Meteorológiai Szolgáltató Nonprofit
Zrt., met.hu), the national meteorological service, runs an 11-sensor LINET lightning
localisation network and publishes its strokes openly on the Meteorological Database
(Meteorológiai Adattár, odp.met.hu/weather/lightning/), described in Hungarian
(Leiras_LINET-hu.pdf) and English (Description_LINET-en.pdf): one zipped text file a
day with time, latitude, longitude, height, type (1 ground, 2 cloud), peak current in
kA and estimated location error in km — exactly the columns this project wants. The
general terms let the measurement data be used freely with the source named (Database:
Meteorological Database, HungaroMet Nonprofit Zrt.) and HungaroMet states a CC BY-SA
licence applies to its data. What is missing is the archive: on 2026-12-30 the daily
archive folder (alHa/) held only 2026-12-21 to 2026-12-28 and the current folder
(alha/) 2026-12-18 to 2026-12-26, a rolling window of eight or nine winter days, and
no earlier day was on the server, so not even one lightning season can be fetched.
Asking for past seasons would need an email to odp@met.hu. EUMETSAT's MTG Lightning
Imager, the GAPS clue's fallback, needs an Earth Observation Portal account and
personal API credentials. FLASHMAP ground strokes (GLD360, daily, 0.25 degrees,
2019-2025) repeat the test in a second network (`second.py`). If HungaroMet ever
publishes or grants a season archive, this country should be rebuilt from its own
LINET strokes, masts and all.

- **The numbers are too low, about three fold.** On the 174 quarter-degree cells whose
  centre is inside the outline, this data has 0.33 times FLASHMAP's ground strokes
  alone in 2019-2025 (yearly 0.25 to 0.59), the same as Romania (0.33) and below
  Bulgaria (0.39), Serbia (0.42) and North Macedonia (0.43). WGLC counts cloud and
  ground strokes together and FLASHMAP only ground strokes, so the true scale is
  lower still. Trust the pattern, not the scale: the two networks rank the cells
  alike (rank correlation 0.88) and put the busiest quarter-degree cell in the same
  place (centre 48.125 N, 20.625 E, in the Bükk). The east is busier than the west in
  both (FLASHMAP 2.06 against 1.68 strokes per km2 a year east and west of 19.5 E;
  WGLC 0.69 against 0.55); the network disagreement is in the scale, not the shape,
  and it is even across the country: WGLC/FLASHMAP is 0.35 south of 47.0 N, 0.31 from
  47.0 to 47.75 N and 0.33 north of 47.75 N, and 0.33 west of 18.5 E, 0.34 from 18.5
  to 20.5 E and 0.33 east of 20.5 E, no cliff that could manufacture the mountain,
  lake or plain results.
- **Summer is under-weighted.** The WGLC/FLASHMAP ratio by calendar month is 0.28 to
  0.34 in June to September but 0.44 to 0.70 in December to May (February's 1.76 rests
  on almost no strokes in either network). The grid's strokes are 28.5 % in July,
  25.7 % in June, 18.8 % in August and 15.5 % in May, and almost none from November to
  March; FLASHMAP puts 28.7 % in August, 28.0 % in June and 27.6 % in July. Hungary
  is a late-spring and summer lightning country in both networks, but the summer
  figures are the least exact, and the winter ratios in test.md rest on very few
  strokes. The mountain and plain leads are measured where the data is weakest and
  the second network confirms both, so neither is an artefact of the weighting.
- **The years cannot be compared.** Counted strokes in the grid run from 7,299 in
  2010 and 7,699 in 2011 to 102,461 in 2017 and 98,977 in 2016, with a step up in
  2014 and a fall to 35,096 by 2025. That is the WWLLN network growing and changing,
  not the weather. Ratios within the same years are used throughout; no year-on-year
  claim is made, and the period halves in test.md show the ratios holding across the
  step — the high-ground lead a little stronger in the second half (1.28 against
  1.22), the pooled ranges stronger still (1.80 against 1.42), the pooled plains
  steady (1.19 against 1.23) and Lake Balaton level in both (0.86 against 1.00).
- **The border is simplified, and taken as drawn.** The repo outline is one ring of
  211 points, spanning 16.09-22.88 E and 45.75-48.55 N. Cells are kept whose centre
  is inside it; no cell was added by hand, and none of the 1,108 centre-inside cells
  is empty, so no missing-cell border fault is hiding here. Edge cells along the
  Austrian, Slovak, Ukrainian, Romanian, Serbian and Croatian borders hold some
  strokes from outside, because a cell is about 8 by 11 km and the outline is
  simplified. Hungary is landlocked and every sampled DEM point in every cell is
  above sea level, so `elevation.csv` land share is 1.000 throughout and says nothing
  about Lake Balaton's water. Austria, Slovakia, Ukraine, Croatia and Serbia are
  still dark, so whether the busy north-east and dark north-west continue across
  those borders is untested.
- **The counts are not whole strokes.** Every stroke the network heard counts as more
  than one after the authors' scaling-up. `fetch.py` rounds each cell and month to a
  whole number; `grid.py` shares source cells among the 0.1 degree cells they overlap
  and rounds at the end, which differs by 6 counted strokes against the unrounded
  total (878,050 in test.py against 878,056 in grid.csv). No cell-month in the box is
  anywhere near a truncation limit: the largest holds about 420 counted strokes, the
  192 months from January 2010 to December 2025 are all present, and there are no
  duplicate rows in the sample. The sample is synthetic in the same way: 1,000 rows
  taken evenly through the 872,730 counted strokes inside the outline, at cell
  centres, timed at the start of their month, kind unknown, spread from May 2010 to
  November 2025 with every year represented. It shows the shape of the data; it is
  not 1,000 real strokes.
- **Position is a cell, not a strike.** Source cells are about 9 km and grid cells
  about 8 by 11 km. Nothing here can see a mast, a peak, a slope or the Balaton
  shoreline, and nothing was tested about masts, towers or the ground itself. The
  minimum feature these cells can show is a mountain range, a large lake or a plain.
  Elevation is a cell mean from sampled DEM points: the highest sampled point is
  995 m and the highest cell mean 625 m, while Kékes is 1,014 m and falls between
  samples.
- **Cloud and ground are not separated.** `count_label` says "strokes in clouds and
  to the ground" and every sample row is kind unknown, because WWLLN does not
  separate them. FLASHMAP, the second network, is ground strokes only. HungaroMet's
  LINET files do separate them, which is one more reason a rebuild from those would
  be better if an archive appears.

Reproducibility: `fetch.py` for 2025 alone writes 144,736 rows in the box; `grid.py`
rebuilds grid.csv from the same file, `sample.py` the sample, `test.py` every figure
in test.md and `second.py` every figure from the second network. FLASHMAP's lat and
lon are the south-west corners of its cells; `second.py` reads them that way.

Licence: WGLC CC BY-SA 4.0 followed (the Zenodo record's licence field says CC BY
4.0, its text and README say CC BY-SA 4.0; the stricter one is followed, as in
countries/VE, CY, ME, GR, AM, GE, AZ, LB, IL, AL, BA, HR, RS, MK, BG and RO).
FLASHMAP CC BY 4.0 in its record and file, CC BY-SA in its README. Elevation:
Copernicus DEM GLO-90, European Space Agency, free to use with attribution. Borders:
Natural Earth, public domain.
