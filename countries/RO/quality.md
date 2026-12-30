# Romania: what is missing, and what could mislead

The map is the WGLC world grid (WWLLN), monthly cells of 5 arc-minutes, all months
2010-2025, shared onto 0.1 degree cells by `grid.py`: 2,734 cells, 2,568,592 counted
strokes, every centre-inside cell holding strokes (the quietest holds 274, the busiest
2,697). It is not a national stroke archive. Checked on 2026-12-30 in English and
Romanian (fulgere, descărcări electrice, date deschise): the National Meteorological
Administration (Administrația Națională de Meteorologie, ANM, meteoromania.ro) publishes
forecasts and warnings and an open data portal (odp.meteoromania.ro) whose daily station
climate series and gridded sets carry temperature, precipitation, wind and pressure, with
no lightning set among them; ANM runs a LINET lightning network operationally and is
modernising its lightning detection, earlier Romanian studies used the national SAFIR
detection network, and a recent thunderstorm climatology used the Met Office's ATDnet
system. No open stroke archive was found, and asking would need an email. EUMETSAT's MTG
Lightning Imager, the GAPS clue's fallback, needs an Earth Observation Portal account and
personal API credentials. FLASHMAP ground strokes (GLD360, daily, 0.25 degrees,
2019-2025) repeat the test in a second network (`second.py`).

- **The numbers are too low, about three fold.** On the 438 quarter-degree cells whose
  centre is inside the outline, this data has 0.33 times FLASHMAP's ground strokes alone
  in 2019-2025 (yearly 0.23 to 0.52), below Bulgaria (0.39), Serbia (0.42), North
  Macedonia (0.43) and Croatia (0.46), continuing the eastward fade those countries show.
  WGLC counts cloud and ground strokes together and FLASHMAP only ground strokes, so the
  true scale is lower still. Trust the pattern, not the scale: the two networks rank the
  cells alike (rank correlation 0.95) and put the busiest quarter-degree cell in the same
  place (centre 44.875 N, 21.625 E, in the south-west). The west is busier than the east
  in both (FLASHMAP 2.36 against 1.64 strokes per km2 a year west and east of 25.0 E;
  WGLC 0.84 against 0.50); the network disagreement is in the scale, not the shape, and
  it is even across the country: WGLC/FLASHMAP is 0.33 south of 45.0 N, 0.34 from 45.0 to
  46.5 N and 0.32 north of 46.5 N, and 0.36 west of 23.5 E, 0.33 from 23.5 to 26.0 E and
  0.29 east of 26.0 E, a gentle eastward fade, not a cliff that could manufacture the
  mountain, plain, delta or coast results — if anything it works against the quiet east.
- **Summer is under-weighted.** The WGLC/FLASHMAP ratio by calendar month is 0.29 to
  0.47 in May to September but 0.63 to 0.76 in December to April. The grid's strokes are
  29.0 % in July, 28.1 % in June, 16.2 % in May and 15.2 % in August, and almost none
  from November to March; FLASHMAP puts 32.4 % in July and 29.3 % in June. Romania is a
  late-spring and summer lightning country in both networks, with the coast's autumn peak
  on top, but the summer figures are the least exact, and the winter ratios in test.md
  rest on very few strokes. The mountain lead is measured where the data is weakest and
  the coast's autumn lead where it is stronger, and the second network confirms both, so
  neither is an artefact of the weighting.
- **The years cannot be compared.** Counted strokes in the grid run from 14,311 in 2011
  and 25,991 in 2010 to 372,023 in 2017 and 270,749 in 2014, with a step up in 2014 and
  dips in 2021 (131,409) and 2024 (111,500). That is the WWLLN network growing and
  changing, not the weather. Ratios within the same years are used throughout; no
  year-on-year claim is made, and the period halves in test.md show the ratios holding
  across the step — the high-ground lead is a little weaker in the second half (1.41
  against 1.50), the pooled Carpathians likewise (1.36 against 1.45), and the coast and
  delta quiet in both halves.
- **The border is simplified, and taken as drawn.** The repo outline is one ring of 274
  points, spanning 20.24-29.71 E and 43.67-48.26 N. Cells are kept whose centre is inside
  it; no cell was added by hand, and none of the 2,734 centre-inside cells is empty, so
  no missing-cell border fault is hiding here. Edge cells along the Hungarian, Ukrainian,
  Moldovan, Bulgarian and Serbian borders and the Black Sea coast hold some strokes from
  outside, because a cell is about 8 by 11 km and the outline is simplified; 59 cells
  have land share under 99 % in `elevation.csv` and seven under 50 %, the coast, delta
  and border cells. Hungary, Ukraine and Moldova are still dark, so whether the quiet
  north-east and the busy south-west continue across those borders is untested.
- **The counts are not whole strokes.** Every stroke the network heard counts as more
  than one after the authors' scaling-up. `fetch.py` rounds each cell and month to a
  whole number; `grid.py` shares source cells among the 0.1 degree cells they overlap
  and rounds at the end, which differs by 1 counted stroke against the unrounded total
  (2,568,591 in test.py against 2,568,592 in grid.csv). No cell-month in the box is
  anywhere near a truncation limit: the largest holds about 453 counted strokes, the 192
  months from January 2010 to December 2025 are all present, and there are no duplicate
  rows in the sample. The sample is synthetic in the same way: 1,000 rows taken evenly
  through the 2,566,886 counted strokes inside the outline, at cell centres, timed at the
  start of their month, kind unknown, spread from May 2010 to September 2025 with every
  year represented. It shows the shape of the data; it is not 1,000 real strokes.
- **Position is a cell, not a strike.** Source cells are about 9 km and grid cells about
  8 by 11 km. Nothing here can see a mast, a peak or a slope, and nothing was tested
  about masts, towers or the ground itself. The minimum feature these cells can show is
  a mountain range, a plain, a delta or a coastline. Elevation is a cell mean from
  sampled DEM points: the highest sampled point is 2,467 m and the highest cell mean
  1,909 m, while Moldoveanu is 2,544 m and falls between samples.
- **Cloud and ground are not separated.** `count_label` says "strokes in clouds and to
  the ground" and every sample row is kind unknown, because WWLLN does not separate
  them. FLASHMAP, the second network, is ground strokes only.

Reproducibility: `fetch.py` for 2025 alone writes 270,968 rows in the box; `grid.py`
rebuilds grid.csv from the same file, `sample.py` the sample, `test.py` every figure in
test.md and `second.py` every figure from the second network. FLASHMAP's lat and lon are
the south-west corners of its cells; `second.py` reads them that way.

Licence: WGLC CC BY-SA 4.0 followed (the Zenodo record's licence field says CC BY 4.0,
its text and README say CC BY-SA 4.0; the stricter one is followed, as in countries/VE,
CY, ME, GR, AM, GE, AZ, LB, IL, AL, BA, HR, RS, MK and BG). FLASHMAP CC BY 4.0 in its
record and file, CC BY-SA in its README. Elevation: Copernicus DEM GLO-90, European Space
Agency, free to use with attribution. Borders: Natural Earth, public domain.
