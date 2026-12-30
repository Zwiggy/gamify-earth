# North Macedonia: what is missing, and what could mislead

The map is the WGLC world grid (WWLLN), monthly cells of 5 arc-minutes, all months
2010-2025, shared onto 0.1 degree cells by `grid.py`: 273 cells, 498,333 counted
strokes. It is not a national stroke archive. Checked on 2026-12-30 in English and
Macedonian: the Administration for Hydrometeorological Affairs (UHMR, uhmr.gov.mk)
publishes forecasts, warnings and station readings, and its information-and-services
page offers archive data by request form under a tariff of charges. No open stroke
archive was found, and asking would need an email. EUMETSAT's MTG Lightning Imager,
the GAPS clue's fallback, needs an account and terms. FLASHMAP ground strokes
(GLD360, daily, 0.25 degrees, 2019-2025) repeat the test in a second network
(`second.py`).

- **The numbers are too low, about two and a third fold.** On the 42 quarter-degree
  cells whose centre is inside the outline, this data has 0.43 times FLASHMAP's ground
  strokes alone in 2019-2025 (yearly 0.27 to 0.60), close to Serbia (0.42), Croatia
  (0.46) and Bosnia and Herzegovina (0.49), below Albania and Greece (0.54) and
  Montenegro (0.57), and far above the Caucasus countries (0.18 to 0.23). WGLC counts
  cloud and ground strokes together and FLASHMAP only ground strokes, so the true
  scale is lower still. Trust the pattern, not the scale: the two networks rank the
  cells alike (rank correlation 0.97) and put the busiest quarter-degree cell in the
  same place (centre 41.625 N, 22.875 E, in the east). The east is busier than the
  west in both (FLASHMAP 3.68 against 2.80 strokes per km2 a year east and west of
  21.7 E; WGLC 1.58 against 1.23); the network disagreement is in the scale, not the
  shape.
- **Summer is under-weighted.** The WGLC/FLASHMAP ratio by calendar month is 0.37 to
  0.41 in June to September but 0.69 to 0.90 in December to April. The grid's strokes
  are 26.5 % in June, 22.5 % in August, 19.3 % in July and 17.1 % in May, and almost
  none from October to March; FLASHMAP puts 28.2 % in June, 26.3 % in August and
  23.1 % in July. North Macedonia is a summer-lightning country in both networks, but
  the summer figures are the least exact, and the winter ratios in test.md rest on
  very few strokes.
- **The years cannot be compared.** Counted strokes in the grid run from 4,657 in
  2011 and 5,684 in 2010 to 63,091 in 2022 and 46,336 in 2014, with a step up in 2014
  and a dip in 2021 (18,193). That is the WWLLN network growing and changing, not the
  weather. Ratios within the same years are used throughout; no year-on-year claim is
  made, and the period halves in test.md show the ratios holding across the step.
- **The border is simplified, and taken as drawn.** The repo outline is one ring of
  80 points. Cells are kept whose centre is inside it; no cell was added by hand.
  Edge cells along the Serbian, Kosovar, Albanian, Greek and Bulgarian borders, and
  the shore cells of Lakes Ohrid and Prespa, hold some strokes from outside, because
  a cell is about 8 by 11 km and the outline is simplified. If the border file
  changes, `grid.py` will pick the cells up by itself.
- **The counts are not whole strokes.** Every stroke the network heard counts as more
  than one after the authors' scaling-up. `fetch.py` rounds each cell and month to a
  whole number; `grid.py` shares source cells among the 0.1 degree cells they overlap
  and rounds at the end, which differs by 5 counted strokes against the unrounded
  total (498,328 in test.py against 498,333 in grid.csv). The sample is synthetic in
  the same way: 1,000 rows taken evenly through the counted strokes inside the
  outline, at cell centres, timed at the start of their month, kind unknown. It shows
  the shape of the data; it is not 1,000 real strokes.
- **Position is a cell, not a strike.** Source cells are about 9 km and grid cells
  about 8 by 11 km. Nothing here can see a mast, a peak or a slope, and nothing was
  tested about masts, towers or the ground itself. The minimum feature these cells
  can show is a mountain range or a large lake. North Macedonia is landlocked, so
  there is no coast or land-sea test here.
- **Cloud and ground are not separated.** `count_label` says "strokes in clouds and
  to the ground" and every sample row is kind unknown, because WWLLN does not
  separate them. FLASHMAP, the second network, is ground strokes only.

Reproducibility: `fetch.py` for 2025 alone writes 83,388 rows in the box; `grid.py`
rebuilds grid.csv from the same file, `sample.py` the sample, `test.py` every figure
in test.md and `second.py` every figure from the second network. FLASHMAP's lat and
lon are the south-west corners of its cells; `second.py` reads them that way.

Licence: WGLC CC BY-SA 4.0 followed (the Zenodo record's licence field says CC BY 4.0,
its text and README say CC BY-SA 4.0; the stricter one is followed, as in countries/VE,
CY, ME, GR, AM, GE, AZ, LB, IL, AL, BA, HR and RS). FLASHMAP CC BY 4.0 in its record and
file, CC BY-SA in its README. Elevation: Copernicus DEM GLO-90, European Space Agency,
free to use with attribution. Borders: Natural Earth, public domain.
