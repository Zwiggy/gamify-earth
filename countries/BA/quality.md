# Bosnia and Herzegovina: what is missing, and what could mislead

The map is the WGLC world grid (WWLLN), monthly cells of 5 arc-minutes, all months
2010-2025, shared onto 0.1 degree cells by `grid.py`: 582 cells, 1,480,588 counted
strokes. It is not a national stroke archive. Checked on 2026-12-30 in English, Bosnian,
Croatian and Serbian: the Federal Hydrometeorological Institute (FHMZ) and the Republic
Hydrometeorological Service (RHMZ RS) publish forecasts, warnings and bulletins;
lightning over the country is located by the SCALAR system, part of EUCLID, whose data
are commercial and processed in Vienna. No open stroke archive was found, and asking
would need an email. EUMETSAT's MTG Lightning Imager, the GAPS clue's fallback, needs an
account and terms. FLASHMAP ground strokes (GLD360, daily, 0.25 degrees, 2019-2025)
repeat the test in a second network (`second.py`).

- **The numbers are too low, about twofold.** On the 92 quarter-degree cells whose centre
  is inside the outline, this data has 0.49 times FLASHMAP's ground strokes alone in
  2019-2025 (yearly 0.37 to 0.65), close to Albania (0.54), Greece (0.54) and Montenegro
  (0.57), and far above the Caucasus countries (0.18 to 0.23). WGLC counts cloud and
  ground strokes together and FLASHMAP only ground strokes, so the true scale is lower
  still. Trust the pattern, not the scale: the two networks rank the 92 cells alike
  (rank correlation 0.98) and put the busiest quarter-degree cell in the same place
  (centre 42.625 N, 18.375 E, in the south near the coast). Both networks agree the east
  is busier than the west: east of 17.5 E against west of it is 2.56 against 1.49 strokes
  per km2 a year in WGLC and 5.27 against 2.99 in FLASHMAP.
- **Summer is under-weighted.** The WGLC/FLASHMAP ratio by calendar month is 0.41 to 0.46
  in June to September but 0.83 to 0.95 in December to February. The grid's strokes are
  23.6 % in July, 21.6 % in June, 19.4 % in August and 16.4 % in May; FLASHMAP puts
  28.9 % in August and 25.3 % in July. The seasonal turn in test.md (coast ahead in
  autumn and winter, level in summer) is in both networks, but the summer figures are
  the least exact.
- **The years cannot be compared.** Counted strokes in the grid run from 3,567 in 2011
  and 7,045 in 2010 to 185,561 in 2018, with a step up in 2014 (116,030). That is the
  WWLLN network growing, not the weather. Ratios within the same years are used
  throughout; no year-on-year claim is made.
- **The border is simplified.** The repo outline is one ring of 146 points. Cells are
  kept whose centre is inside it; no cell was added by hand. Edge cells along the
  Croatian, Serbian and Montenegrin borders hold some strokes from outside, and the
  20 km Neum coast is only 4 cells, so the coast test rests on few cells and is read
  with its ranges and power framing in test.md.
- **The counts are not whole strokes.** Every stroke the network heard counts as more
  than one after the authors' scaling-up. `fetch.py` rounds each cell and month to a
  whole number; `grid.py` shares source cells among the 0.1 degree cells they overlap
  and rounds at the end, which loses 4 counted strokes against the unrounded total
  (1,480,584 in test.py against 1,480,588 in grid.csv, a difference of 4). The sample
  is synthetic in the same way: 1,000 rows taken evenly through the counted strokes
  inside the outline, at cell centres, timed at the start of their month, kind unknown.
  It shows the shape of the data; it is not 1,000 real strokes.
- **Position is a cell, not a strike.** Source cells are about 9 km and grid cells about
  8 by 11 km. Nothing here can see a mast, a peak or a slope, and nothing was tested
  about masts, towers or the ground itself. The minimum feature these cells can show
  is a mountain range or a coastline.
- **Cloud and ground are not separated.** `count_label` says "strokes in clouds and to
  the ground" and every sample row is kind unknown, because WWLLN does not separate
  them. FLASHMAP, the second network, is ground strokes only.

Reproducibility: `fetch.py` for 2025 alone writes 201,000 rows in the box; `grid.py`
rebuilds grid.csv from the same file, `sample.py` the sample, `test.py` every figure in
test.md and `second.py` every figure from the second network. FLASHMAP's lat and lon
are the south-west corners of its cells; `second.py` reads them that way.

Licence: WGLC CC BY-SA 4.0 followed (the Zenodo record's licence field says CC BY 4.0,
its text and README say CC BY-SA 4.0; the stricter one is followed, as in countries/VE,
CY, ME, GR, AM, GE, AZ, LB, IL and AL). FLASHMAP CC BY 4.0 in its record and file,
CC BY-SA in its README. Elevation: Copernicus DEM GLO-90, European Space Agency, free
to use with attribution. Borders: Natural Earth, public domain.
