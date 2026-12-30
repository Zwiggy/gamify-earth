# Moldova: what is missing, and what could mislead

The map is the WGLC world grid (WWLLN), monthly cells of 5 arc-minutes, all months
2010-2025, shared onto 0.1 degree cells by `grid.py`: 391 cells, 213,202 counted
strokes, every centre-inside cell holding strokes (the quietest holds 338, the
busiest 947). It is not a national stroke archive. Checked on 2026-12-30 in
English and Romanian (lightning, fulgere, descărcări electrice, date deschise):
the State Hydrometeorological Service (Serviciul Hidrometeorologic de Stat, SHS,
meteo.md) publishes forecasts, warnings and radar, and offers meteorological
data, climatic information and tailored products as services, on request and in
part for a fee; no lightning strokes and no open lightning archive were found
there, and none on the national open-data portal either. A lightning detection
system is part of the planned SHS modernisation: the World Bank-financed
disaster-risk project lists upgrading the weather radar and installing a
lightning detection system among its works, so there may be no national stroke
archive to publish yet. EUMETSAT's MTG Lightning Imager, the GAPS clue's fallback,
needs an account. FLASHMAP ground strokes (GLD360, daily, 0.25 degrees,
2019-2025) repeat the test in a second network (`second.py`), which also compares
both networks on the Romanian and Ukrainian border strips inside Moldova's
bounding box. If the SHS system is installed and its archive ever published
openly, this country should be rebuilt from its own strokes, masts and all.

- **The numbers are too low, about four fold.** On the 68 quarter-degree cells
  whose centre is inside the outline, this data has 0.24 times FLASHMAP's ground
  strokes alone in 2019-2025 (yearly 0.17 to 0.43), below Romania, Hungary and
  Croatia (0.33) and Czechia (0.30), and the same as the Ukrainian strip beside
  it (0.24 on 59 cells) and close to the Romanian strip (0.28 on 63 cells).
  WGLC counts cloud and ground strokes together and FLASHMAP only ground
  strokes, so the true scale is lower still: 0.38 strokes per km2 a year here
  against FLASHMAP's 1.57 ground strokes. Trust the pattern, not the scale, and
  only up to a point: the two networks rank the cells alike (rank correlation
  0.85, weaker than Slovenia's 0.96) and do not put their busiest
  quarter-degree cell in the same place (FLASHMAP centre 46.625 N, 29.375 E in
  the south-east; WGLC 47.125 N, 28.625 E in the centre). The disagreement is
  fairly even across the country: WGLC/FLASHMAP is 0.23 south of 46.5 N, 0.24
  from 46.5 to 47.5 N and 0.25 north of 47.5 N, and 0.27 west of 28.0 E, 0.24
  from 28.0 to 29.0 E and 0.23 east of 29.0 E, so no strong gradient is
  manufacturing the north-south or river figures in test.md, which gives the
  second network's figure beside every claim all the same. Moldova is not a
  sparse or desert country where WGLC hears almost nothing, as in the southern
  Sahara that made Egypt and Libya FLASHMAP-primary: FLASHMAP counts a normal
  temperate density here and WGLC hears the same pattern at a lower scale, as
  in Romania across the Prut, so the longer WGLC record stays the map source.
- **Summer is under-weighted.** The WGLC/FLASHMAP ratio by calendar month is
  0.20 to 0.26 in June to August but 0.30 to 0.46 in September to May (and near
  zero strokes in December to February in both). The grid's strokes are 29.1 %
  in June, 25.9 % in July, 17.9 % in May, 14.7 % in August and 7.6 % in
  September, and almost none from November to March; FLASHMAP puts 37.9 % in
  June, 20.3 % in August, 19.1 % in July, 13.4 % in May and 5.6 % in
  September. Moldova is a late-spring, summer and early-autumn lightning
  country in both networks, with the south's autumn season on top, but the
  summer figures are the least exact, and the winter ratios in test.md rest on
  very few strokes.
- **The years cannot be compared.** Counted strokes in the grid run from 1,175
  in 2011 and 2,736 in 2010 to 30,628 in 2019 and 25,844 in 2014, with 2022 to
  2025 (5,963 to 7,834) standing low after 2019 to 2021. That is the WWLLN
  network growing and changing, not the weather. Ratios within the same years
  are used throughout; no year-on-year claim is made. The period halves in
  test.md show several ratios moving across the network's growth — the high
  ground from 0.83 to 1.02, the pooled hills from 0.78 to 0.99, the north
  against the south from 0.82 to 1.00, Costești-Stânca from 0.73 to 1.13 and
  Dubăsari from 1.31 to 0.97 — while the pooled rivers (1.01 and 0.96), the
  pooled reservoirs (1.07 and 1.04) and the Bugeac steppe (1.02 and 0.93) hold
  near level in both halves. Where a pooled figure and the mean of yearly
  ratios differ, both are shown, because the busy years carry the pooled
  figure.
- **The border is simplified, and taken as drawn.** The repo outline is one ring
  of 149 points, spanning 26.62-30.13 E and 45.45-48.48 N, and it is taken
  whole, including the land east of the Dniester that the outline includes; no
  cell was added or removed by hand, and none of the 391 centre-inside cells is
  empty, so no missing-cell border fault is hiding here. Edge cells along the
  Prut and Dniester hold some strokes from across the river, because a cell is
  about 8 by 11 km and the outline is simplified; the river-corridor cells are
  border cells by construction, so a cross-border spill would appear in both
  networks, and the corridor test is a test of the river valleys as drawn, not
  of the water alone. Only 3 cells have a land share under 0.99 in
  `elevation.csv`; the reservoir surfaces count as land, so land share says
  nothing about the reservoirs' water. Across the borders, Romania to the west
  is lit from this same world grid (its high ground at least 700 m gets 1.45
  times its lower land and its Danube delta 0.51 times the rest, countries/RO),
  and Ukraine to the east is still dark, so whether the centre-east brightness
  on the map continues across the Dniester is untested from this side; on the
  border strips inside the bounding box the two networks disagree by the same
  amount in all three countries (WGLC/FLASHMAP 0.28 in Romania, 0.24 in
  Moldova, 0.24 in Ukraine) at similar densities (FLASHMAP 1.61, 1.57 and 1.67
  ground strokes per km2 a year), so nothing at the border looks like a network
  edge.
- **The counts are not whole strokes.** Every stroke the network heard counts as
  more than one after the authors' scaling-up. `fetch.py` rounds each cell and
  month to a whole number; `grid.py` shares source cells among the 0.1 degree
  cells they overlap and rounds at the end, which differs by 3 counted strokes
  against the unrounded total (213,199 in test.py against 213,202 in grid.csv).
  No cell-month in the box is anywhere near a truncation limit: the largest
  holds about 344 counted strokes, the 192 months from January 2010 to December
  2025 are all present, and there are no duplicate rows in the sample. The
  sample is synthetic in the same way: 1,000 rows taken evenly through the
  214,423 counted strokes inside the outline, at cell centres, timed at the
  start of their month, kind unknown, spread from May 2010 to September 2025.
  It shows the shape of the data; it is not 1,000 real strokes.
- **Position is a cell, not a strike.** Source cells are about 9 km and grid
  cells about 8 by 11 km. Nothing here can see a mast, a peak, a slope or a
  reservoir shore, and nothing was tested about masts, towers or the ground
  itself; Poland's and Germany's mast results show what single strokes could
  test here if Moldova's were open. The minimum feature these cells can show is
  a hill range, a river corridor, a large reservoir or a steppe. Elevation is a
  cell mean from sampled DEM points: the highest sampled point is 428 m and the
  highest cell mean 276 m, in a country whose highest ground is only a little
  above that, so the elevation bands here are low hills against lowland, not
  mountains.
- **Cloud and ground are not separated.** `count_label` says "strokes in clouds
  and to the ground" and every sample row is kind unknown, because WWLLN does
  not separate them. FLASHMAP, the second network, is ground strokes only,
  which is part of why the scale comparison above is a lower bound on what
  WGLC misses.

Reproducibility: `fetch.py` for 2025 alone writes 38,830 rows in the box;
`grid.py` rebuilds grid.csv from the same file, `sample.py` the sample, `test.py`
every figure in test.md and `second.py` every figure from the second network and
the border strips. FLASHMAP's lat and lon are the south-west corners of its
cells; `second.py` reads them that way.

Licence: WGLC CC BY-SA 4.0 followed (the Zenodo record's licence field says CC BY
4.0, its text and README say CC BY-SA 4.0; the stricter one is followed, as in
countries/VE, CY, ME, GR, AM, GE, AZ, LB, IL, AL, BA, HR, RS, MK, BG, RO, HU and
SI). FLASHMAP CC BY 4.0 in its record and file, CC BY-SA in its README.
Elevation: Copernicus DEM GLO-90, European Space Agency, free to use with
attribution. Borders: Natural Earth, public domain.
