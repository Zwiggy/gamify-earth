# Croatia: what is missing, and what could mislead

The map is the WGLC world grid (WWLLN), monthly cells of 5 arc-minutes, all months
2010-2025, shared onto 0.1 degree cells by `grid.py`: 633 cells, 1,095,703 counted
strokes. It is not a national stroke archive. Checked on 2026-12-30 in English and
Croatian: the Croatian Meteorological and Hydrological Service (DHMZ, meteo.hr)
publishes forecasts, warnings and a last-30-minutes lightning page (data source Met
Office), and further data is by request form; studies of Croatian lightning use the
commercial LINET network. No open stroke archive was found, and asking would need an
email. EUMETSAT's MTG Lightning Imager, the GAPS clue's fallback, needs an account and
terms. FLASHMAP ground strokes (GLD360, daily, 0.25 degrees, 2019-2025) repeat the
test in a second network (`second.py`).

- **The numbers are too low, about twofold.** On the 105 quarter-degree cells whose
  centre is inside the outline, this data has 0.46 times FLASHMAP's ground strokes
  alone in 2019-2025 (yearly 0.33 to 0.64), close to Bosnia and Herzegovina (0.49),
  Albania and Greece (0.54) and Montenegro (0.57), and far above the Caucasus
  countries (0.18 to 0.23). WGLC counts cloud and ground strokes together and
  FLASHMAP only ground strokes, so the true scale is lower still. Trust the pattern,
  not the scale: the two networks rank the cells alike (rank correlation 0.98) and
  put the busiest quarter-degree cell in the same place (centre 42.875 N, 17.625 E,
  in the south near Dubrovnik). West and east are level in FLASHMAP (2.90 against
  2.87 strokes per km2 a year west and east of 16.5 E) and close in WGLC (1.41
  against 1.23); the network disagreement is in the scale, not the shape.
- **Summer is under-weighted.** The WGLC/FLASHMAP ratio by calendar month is 0.39 to
  0.45 in June to September but 0.84 to 0.93 in December to February. The grid's
  strokes are 19.9 % in July, 19.7 % in August, 18.0 % in June and 13.4 % in
  September; FLASHMAP puts 27.9 % in August and 23.8 % in July. The seasonal turn in
  test.md (coast and islands ahead in autumn and winter, near level in summer) is in
  both networks, but the summer figures are the least exact.
- **The years cannot be compared.** Counted strokes in the grid run from 8,823 in
  2011 and 11,465 in 2010 to 130,599 in 2018, with a step up in 2014 (111,958) and a
  dip in 2021 (27,857). That is the WWLLN network growing and changing, not the
  weather. Ratios within the same years are used throughout; no year-on-year claim
  is made, and the period halves in test.md show the ratios holding across the step.
- **The border and the islands are simplified.** The repo outline is 13 rings: one
  mainland ring of 231 points and 12 small island rings of 6 to 23 points. Cells are
  kept whose centre is inside it; no cell was added by hand. Small islands narrower
  than a cell are missed or merged into sea cells, and 87 of the 633 cells have a
  sampled land share under 0.99, so edge cells along the coast, the islands and the
  Slovenian, Hungarian, Serbian, Bosnian and Montenegrin borders hold some strokes
  from outside. The island test rests on the 24 cells outside the largest connected
  land component; that is stated in test.md with its ranges.
- **The counts are not whole strokes.** Every stroke the network heard counts as more
  than one after the authors' scaling-up. `fetch.py` rounds each cell and month to a
  whole number; `grid.py` shares source cells among the 0.1 degree cells they overlap
  and rounds at the end, which differs by 5 counted strokes against the unrounded
  total (1,095,698 in test.py against 1,095,703 in grid.csv). The sample is synthetic
  in the same way: 1,000 rows taken evenly through the counted strokes inside the
  outline, at cell centres, timed at the start of their month, kind unknown. It shows
  the shape of the data; it is not 1,000 real strokes.
- **Position is a cell, not a strike.** Source cells are about 9 km and grid cells
  about 8 by 11 km. Nothing here can see a mast, a peak or a slope, and nothing was
  tested about masts, towers or the ground itself. The minimum feature these cells
  can show is a mountain range, a coastline or a large island.
- **Cloud and ground are not separated.** `count_label` says "strokes in clouds and
  to the ground" and every sample row is kind unknown, because WWLLN does not
  separate them. FLASHMAP, the second network, is ground strokes only.

Reproducibility: `fetch.py` for 2025 alone writes 412,055 rows in the box; `grid.py`
rebuilds grid.csv from the same file, `sample.py` the sample, `test.py` every figure
in test.md and `second.py` every figure from the second network. FLASHMAP's lat and
lon are the south-west corners of its cells; `second.py` reads them that way.

Licence: WGLC CC BY-SA 4.0 followed (the Zenodo record's licence field says CC BY 4.0,
its text and README say CC BY-SA 4.0; the stricter one is followed, as in countries/VE,
CY, ME, GR, AM, GE, AZ, LB, IL, AL and BA). FLASHMAP CC BY 4.0 in its record and file,
CC BY-SA in its README. Elevation: Copernicus DEM GLO-90, European Space Agency, free
to use with attribution. Borders: Natural Earth, public domain.
