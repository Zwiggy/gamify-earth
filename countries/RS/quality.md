# Serbia: what is missing, and what could mislead

The map is the WGLC world grid (WWLLN), monthly cells of 5 arc-minutes, all months
2010-2025, shared onto 0.1 degree cells by `grid.py`: 878 cells, 1,653,784 counted
strokes. It is not a national stroke archive. Checked on 2026-12-30 in English and
Serbian: the Republic Hydrometeorological Service of Serbia (RHMZ, hidmet.gov.rs)
publishes forecasts, warnings and radar, and lightning over Serbia is detected by the
commercial LINET network (sensors in Belgrade and Niš, data published through
HungaroMet), which studies of Serbian lightning density use. No open stroke archive was
found, and asking would need an email. EUMETSAT's MTG Lightning Imager, the GAPS clue's
fallback, needs an account and terms. FLASHMAP ground strokes (GLD360, daily, 0.25
degrees, 2019-2025) repeat the test in a second network (`second.py`).

- **The numbers are too low, about two and a half fold.** On the 145 quarter-degree
  cells whose centre is inside the outline, this data has 0.42 times FLASHMAP's ground
  strokes alone in 2019-2025 (yearly 0.28 to 0.58), close to Croatia (0.46), Bosnia and
  Herzegovina (0.49), Albania and Greece (0.54) and Montenegro (0.57), and far above the
  Caucasus countries (0.18 to 0.23). WGLC counts cloud and ground strokes together and
  FLASHMAP only ground strokes, so the true scale is lower still. Trust the pattern,
  not the scale: the two networks rank the cells alike (rank correlation 0.97) and put
  the busiest quarter-degree cell in the same place (centre 44.375 N, 19.125 E, in the
  west). The west is busier than the east in both (FLASHMAP 3.90 against 3.61 strokes
  per km2 a year west and east of 21.0 E; WGLC 1.67 against 1.43); the network
  disagreement is in the scale, not the shape.
- **Summer is under-weighted.** The WGLC/FLASHMAP ratio by calendar month is 0.33 to
  0.45 in June to September but 0.92 to 1.12 in December to March. The grid's strokes
  are 27.8 % in June, 25.7 % in July, 18.4 % in May and 18.2 % in August, and almost
  none from October to March; FLASHMAP puts 33.1 % in July and 25.7 % in June. Serbia
  is a summer-lightning country in both networks, but the summer figures are the least
  exact, and the winter ratios in test.md rest on very few strokes.
- **The years cannot be compared.** Counted strokes in the grid run from 13,001 in
  2011 and 16,564 in 2010 to 180,379 in 2022 and 177,630 in 2018, with a step up in
  2014 (158,080) and a dip in 2021 (68,676). That is the WWLLN network growing and
  changing, not the weather. Ratios within the same years are used throughout; no
  year-on-year claim is made, and the period halves in test.md show the ratios holding
  across the step.
- **The border is simplified, and taken as drawn.** The repo outline is one ring of
  267 points. Cells are kept whose centre is inside it; no cell was added by hand.
  Kosovo has its own entry in the border file (XK) and its own outline; the cells here
  are the ones inside the Serbia outline as drawn, and that says nothing about who
  should govern anywhere. Edge cells along the Hungarian, Romanian, Bulgarian, North
  Macedonian, Albanian, Montenegrin, Bosnian and Croatian borders hold some strokes
  from outside, because a cell is about 8 by 11 km and the outline is simplified.
- **The counts are not whole strokes.** Every stroke the network heard counts as more
  than one after the authors' scaling-up. `fetch.py` rounds each cell and month to a
  whole number; `grid.py` shares source cells among the 0.1 degree cells they overlap
  and rounds at the end, which differs by 5 counted strokes against the unrounded
  total (1,653,779 in test.py against 1,653,784 in grid.csv). The sample is synthetic
  in the same way: 1,000 rows taken evenly through the counted strokes inside the
  outline, at cell centres, timed at the start of their month, kind unknown. It shows
  the shape of the data; it is not 1,000 real strokes.
- **Position is a cell, not a strike.** Source cells are about 9 km and grid cells
  about 8 by 11 km. Nothing here can see a mast, a peak or a slope, and nothing was
  tested about masts, towers or the ground itself. The minimum feature these cells
  can show is a mountain range or a plain. Serbia is landlocked, so there is no coast
  or land-sea test here.
- **Cloud and ground are not separated.** `count_label` says "strokes in clouds and
  to the ground" and every sample row is kind unknown, because WWLLN does not
  separate them. FLASHMAP, the second network, is ground strokes only.

Reproducibility: `fetch.py` for 2025 alone writes 309,287 rows in the box; `grid.py`
rebuilds grid.csv from the same file, `sample.py` the sample, `test.py` every figure
in test.md and `second.py` every figure from the second network. FLASHMAP's lat and
lon are the south-west corners of its cells; `second.py` reads them that way.

Licence: WGLC CC BY-SA 4.0 followed (the Zenodo record's licence field says CC BY 4.0,
its text and README say CC BY-SA 4.0; the stricter one is followed, as in countries/VE,
CY, ME, GR, AM, GE, AZ, LB, IL, AL, BA and HR). FLASHMAP CC BY 4.0 in its record and
file, CC BY-SA in its README. Elevation: Copernicus DEM GLO-90, European Space Agency,
free to use with attribution. Borders: Natural Earth, public domain.
