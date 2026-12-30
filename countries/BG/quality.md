# Bulgaria: what is missing, and what could mislead

The map is the WGLC world grid (WWLLN), monthly cells of 5 arc-minutes, all months
2010-2025, shared onto 0.1 degree cells by `grid.py`: 1,241 cells, 1,779,617 counted
strokes, every centre-inside cell holding strokes (the quietest holds 454, the busiest
3,613). It is not a national stroke archive. Checked on 2026-12-30 in English and
Bulgarian (мълнии, светкавици, отворени данни): the National Institute of Meteorology
and Hydrology (NIMH, Национален институт по метеорология и хидрология, meteo.bg)
publishes forecasts, warnings and an open-data portal (info.meteo.bg/openData) whose
published sets are river flow, precipitation, snow cover and synoptic station data,
with no lightning set among them; Bulgarian lightning studies use the Met Office's
ATDnet system, which NIMH uses operationally, and the commercial LINET network. No
open stroke archive was found, and asking would need an email. EUMETSAT's MTG
Lightning Imager, the GAPS clue's fallback, needs an Earth Observation Portal account
and personal API credentials. FLASHMAP ground strokes (GLD360, daily, 0.25 degrees,
2019-2025) repeat the test in a second network (`second.py`).

- **The numbers are too low, about two and a half fold.** On the 196 quarter-degree
  cells whose centre is inside the outline, this data has 0.39 times FLASHMAP's ground
  strokes alone in 2019-2025 (yearly 0.29 to 0.54), close to Serbia (0.42) and North
  Macedonia (0.43), below Croatia (0.46), Bosnia and Herzegovina (0.49), Albania and
  Greece (0.54) and Montenegro (0.57), and far above the Caucasus countries (0.18 to
  0.23). WGLC counts cloud and ground strokes together and FLASHMAP only ground
  strokes, so the true scale is lower still. Trust the pattern, not the scale: the two
  networks rank the cells alike (rank correlation 0.98) and put the busiest
  quarter-degree cell in the same place (centre 41.625 N, 24.125 E, in the Rhodopes).
  The west is busier than the east in both (FLASHMAP 2.87 against 1.82 strokes per
  km2 a year west and east of 25.5 E; WGLC 1.18 against 0.66); the network
  disagreement is in the scale, not the shape, and it is even across the country:
  WGLC/FLASHMAP is 0.41 south of 42.5 N, 0.39 from 42.5 to 43.5 N and 0.36 north of
  43.5 N, and 0.43 west of 24 E, 0.39 from 24 to 26 E and 0.36 east of 26 E, a gentle
  eastward and northward fade, not a cliff that could manufacture the mountain or
  coast results.
- **Summer is under-weighted.** The WGLC/FLASHMAP ratio by calendar month is 0.31 to
  0.43 in June to October but 0.69 to 0.82 in December to April. The grid's strokes
  are 30.4 % in June, 21.2 % in May, 18.3 % in July and 13.3 % in August, and almost
  none from November to March; FLASHMAP puts 30.7 % in June and 21.8 % in August.
  Bulgaria is a late-spring and summer lightning country in both networks, with the
  coast's autumn peak on top, but the summer figures are the least exact, and the
  winter ratios in test.md rest on very few strokes. The mountain lead is measured
  where the data is weakest and the coast's autumn lead where it is stronger, and the
  second network confirms both, so neither is an artefact of the weighting.
- **The years cannot be compared.** Counted strokes in the grid run from 11,189 in
  2011 and 22,052 in 2010 to 247,286 in 2014 and 222,059 in 2017, with a step up in
  2014 and dips in 2021 (71,948) and 2024 (72,504). That is the WWLLN network growing
  and changing, not the weather. Ratios within the same years are used throughout; no
  year-on-year claim is made, and the period halves in test.md show the ratios holding
  across the step — the high-ground lead is if anything stronger in the second half
  (2.05 against 1.59), and the coast quiet in both (0.56 against 0.69).
- **The border is simplified, and taken as drawn.** The repo outline is one ring of
  179 points, spanning 22.34-28.59 E and 41.24-44.24 N. Cells are kept whose centre
  is inside it; no cell was added by hand, and none of the 1,241 centre-inside cells
  is empty, so no missing-cell border fault is hiding here. Edge cells along the
  Romanian, Serbian, North Macedonian, Greek and Turkish borders and the Black Sea
  coast hold some strokes from outside, because a cell is about 8 by 11 km and the
  outline is simplified; 24 cells have land share under 99 % in `elevation.csv` and
  one under 50 %, the coast and border cells. Romania across the Danube is still
  dark, so the quiet northern plain's continuation is untested.
- **The counts are not whole strokes.** Every stroke the network heard counts as more
  than one after the authors' scaling-up. `fetch.py` rounds each cell and month to a
  whole number; `grid.py` shares source cells among the 0.1 degree cells they overlap
  and rounds at the end, which differs by 8 counted strokes against the unrounded
  total (1,779,625 in test.py against 1,779,617 in grid.csv). No cell-month in the box
  is anywhere near a truncation limit: the largest holds about 647 counted strokes,
  the 192 months from January 2010 to December 2025 are all present, and there are no
  duplicate rows in the sample. The sample is synthetic in the same way: 1,000 rows
  taken evenly through the 1,770,321 counted strokes inside the outline, at cell
  centres, timed at the start of their month, kind unknown, spread from May 2010 to
  November 2025 with every year represented. It shows the shape of the data; it is not
  1,000 real strokes.
- **Position is a cell, not a strike.** Source cells are about 9 km and grid cells
  about 8 by 11 km. Nothing here can see a mast, a peak or a slope, and nothing was
  tested about masts, towers or the ground itself. The minimum feature these cells
  can show is a mountain range or a coastline. Elevation is a cell mean from sampled
  DEM points: the highest sampled point is 2,894 m and the highest cell mean 2,254 m,
  while Musala is 2,925 m and falls between samples.
- **Cloud and ground are not separated.** `count_label` says "strokes in clouds and
  to the ground" and every sample row is kind unknown, because WWLLN does not
  separate them. FLASHMAP, the second network, is ground strokes only.

Reproducibility: `fetch.py` for 2025 alone writes 157,488 rows in the box; `grid.py`
rebuilds grid.csv from the same file, `sample.py` the sample, `test.py` every figure
in test.md and `second.py` every figure from the second network. FLASHMAP's lat and
lon are the south-west corners of its cells; `second.py` reads them that way.

Licence: WGLC CC BY-SA 4.0 followed (the Zenodo record's licence field says CC BY 4.0,
its text and README say CC BY-SA 4.0; the stricter one is followed, as in countries/VE,
CY, ME, GR, AM, GE, AZ, LB, IL, AL, BA, HR, RS and MK). FLASHMAP CC BY 4.0 in its record and
file, CC BY-SA in its README. Elevation: Copernicus DEM GLO-90, European Space Agency,
free to use with attribution. Borders: Natural Earth, public domain.
