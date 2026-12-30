# Slovakia: what is missing, and what could mislead

The map is the WGLC world grid (WWLLN), monthly cells of 5 arc-minutes, all months
2010-2025, shared onto 0.1 degree cells by `grid.py`: 581 cells, 458,501 counted
strokes, every centre-inside cell holding strokes (the quietest holds 332, the
busiest 1,528). It is not a national stroke archive, though Slovakia's strokes are
heard by commercial networks. Checked on 2026-12-30 in English and Slovak
(lightning, blesky, bleskové výboje, detekcia bleskov, otvorené dáta): the Slovak
Hydrometeorological Institute (SHMÚ, Slovenský hydrometeorologický ústav)
publishes open data at opendata.shmu.sk — stations, radar, model forecasts,
warnings and climate — but no lightning strokes were found there. SHMÚ's own
studies use the LINET network, which has covered Slovakia since 2011 with sensors
in Slovakia since 2016, analysing strokes over 2011-2017 and 2010-2023; CELDN
(part of EUCLID), the Central European network built from German BLIDS and
Austrian ALDIS sensors plus new sensors in Czechia, Poland, Slovakia and Hungary,
is likewise commercial, and no open licence to share those strokes was found, so
they cannot be used here. The DWD monthly lightning grid used as a third network
in Czechia (Germany's weather service, 0.05 degrees, 2007 on, CC BY 4.0, covering
5-15 E, 46-56 N) holds no Slovak cells at all: Slovakia lies at about 16.8-22.6 E,
wholly east of its edge, and all 581 grid cells and all of the counted strokes are
east of 15 E. EUMETSAT's MTG Lightning Imager, the GAPS clue's fallback, needs an
account. FLASHMAP ground strokes (GLD360, daily, 0.25 degrees, 2019-2025) repeat
the test in a second network (`second.py`). If SHMÚ ever publishes the LINET or
CELDN archive openly, this country should be rebuilt from its own strokes, masts
and all.

- **The numbers are too low, about three fold.** On the 97 quarter-degree cells
  whose centre is inside the outline, this data has 0.33 times FLASHMAP's ground
  strokes alone in 2019-2025 (yearly 0.25 to 0.59), the same as Hungary and
  Romania (0.33) and Czechia (0.30), and below Bulgaria (0.39), Serbia (0.42) and
  North Macedonia (0.43). WGLC counts cloud and ground strokes together and
  FLASHMAP only ground strokes, so the true scale is lower still. Trust the
  pattern, not the scale: the two networks rank the cells alike (rank correlation
  0.95) and put their busiest quarter-degree cells next to each other in the east
  (FLASHMAP centre 48.875 N, 21.125 E; WGLC 48.875 N, 20.875 E). The east is
  busier than the west in both (FLASHMAP 2.42 against 1.76 strokes per km2 a year
  east and west of 19.7 E; WGLC 0.85 against 0.56). The disagreement is fairly even
  across the country: WGLC/FLASHMAP is 0.31 south of 48.3 N, 0.34 from 48.3 to
  49.0 N and 0.33 north of 49.0 N, and 0.30 west of 18.5 E, 0.34 from 18.5 to
  20.5 E and 0.35 east of 20.5 E, so WGLC under-hears the west a little most.
  That gradient is too small to manufacture the high-ground, Tatras or east
  results, which is why test.md gives the second network's figure beside every
  claim.
- **Summer is under-weighted.** The WGLC/FLASHMAP ratio by calendar month is 0.30
  to 0.35 in June to September but 0.50 to 1.15 in October to May (December's 0.17
  and February's 1.15 rest on almost no strokes in either network). The grid's
  strokes are 36.8 % in July, 21.5 % in August, 20.1 % in June and 12.7 % in May,
  and almost none from November to March; FLASHMAP puts 37.5 % in July, 30.6 % in
  August and 20.6 % in June. Slovakia is a late-spring and summer lightning
  country in both networks, but the summer figures are the least exact, and the
  winter ratios in test.md rest on very few strokes.
- **The years cannot be compared.** Counted strokes in the grid run from 6,544 in
  2011 and 7,061 in 2013 to 44,609 in 2014 and 44,987 in 2017, with 2014 standing
  out from its neighbours. That is the WWLLN network growing and changing, not the
  weather. Ratios within the same years are used throughout; no year-on-year claim
  is made. The period halves in test.md show some ratios moving across the
  network's growth — Liptovská Mara flipping from busy to quiet (1.13 against
  0.71), the high ground easing (1.50 against 1.29) and the west against east
  deepening (0.77 against 0.66) — while the Danube plain (0.68 and 0.69), the
  East Slovak plain (0.99 and 1.01), the pooled plains (0.73 and 0.74) and the
  pooled reservoirs (0.89 and 0.91) hold in both halves. Where a pooled figure and
  the mean of yearly ratios differ, both are shown, because the busy years carry
  the pooled figure.
- **The border is simplified, and taken as drawn.** The repo outline is one ring
  of 145 points, spanning 16.86-22.54 E and 47.76-49.6 N. Cells are kept whose
  centre is inside it; no cell was added by hand, and none of the 581
  centre-inside cells is empty, so no missing-cell border fault is hiding here.
  Edge cells along the Czech, Polish, Ukrainian, Hungarian and Austrian borders
  hold some strokes from outside, because a cell is about 7 by 11 km and the
  outline is simplified; the High Tatra cells on the Polish border are the ones to
  watch, and the second network's High Tatra cells are border cells too, so a
  cross-border spill would appear in both. Slovakia is landlocked and every sampled
  DEM point in every cell is above sea level, so `elevation.csv` land share is
  1.000 throughout and says nothing about the reservoirs' water. Across the
  borders, Austria is lit (its high ground gets 1.42 times the low land in hours
  with lightning, countries/AT), Hungary is lit from this same world grid (high
  ground 1.25, Lake Balaton level at 0.93, and its busy Bükk and Mátra continue
  the busy centre-east pattern south of the border), Czechia across the western
  border is still dark on the board (its high ground 1.16 and busy Beskydy in the
  work waiting to be submitted, against Slovakia's quiet west here), and Poland
  across the northern border is lit from a world grid and Finland's strokes,
  where tall masts draw lightning (6.7 times chance within 300 m for structures
  of 150 m or more) but height was not tested, so whether the High Tatras'
  quieter-than-Low-Tatras figure continues into the Polish Tatras is untested
  from this side. Ukraine across the eastern border is still dark.
- **The counts are not whole strokes.** Every stroke the network heard counts as
  more than one after the authors' scaling-up. `fetch.py` rounds each cell and
  month to a whole number; `grid.py` shares source cells among the 0.1 degree
  cells they overlap and rounds at the end, which differs by 2 counted strokes
  against the unrounded total (458,499 in test.py against 458,501 in grid.csv).
  No cell-month in the box is anywhere near a truncation limit: the largest holds
  about 528 counted strokes, the 192 months from January 2010 to December 2025
  are all present, and there are no duplicate rows in the sample. The sample is
  synthetic in the same way: 1,000 rows taken evenly through the 465,754 counted
  strokes inside the outline, at cell centres, timed at the start of their month,
  kind unknown, spread from May 2010 to September 2025. It shows the shape of
  the data; it is not 1,000 real strokes.
- **Position is a cell, not a strike.** Source cells are about 9 km and grid cells
  about 7 by 11 km. Nothing here can see a mast, a peak, a slope or a reservoir
  shore, and nothing was tested about masts, towers or the ground itself; Poland's
  mast result across the northern border shows what single strokes could test here
  if Slovakia's were open. The minimum feature these cells can show is a mountain
  range, a large reservoir or a plain. Elevation is a cell mean from sampled DEM
  points: the highest sampled point is 2,498 m and the highest cell mean 1,659 m,
  while Gerlachovský štít is 2,655 m and falls between samples.
- **Cloud and ground are not separated.** `count_label` says "strokes in clouds
  and to the ground" and every sample row is kind unknown, because WWLLN does not
  separate them. FLASHMAP, the second network, is ground strokes only. SHMÚ's
  LINET and CELDN strokes would separate them, which is one more reason a rebuild
  from those would be better if the archive is ever published openly.

Reproducibility: `fetch.py` for 2025 alone writes 42,018 rows in the box;
`grid.py` rebuilds grid.csv from the same file, `sample.py` the sample, `test.py`
every figure in test.md and `second.py` every figure from the second network.
FLASHMAP's lat and lon are the south-west corners of its cells; `second.py` reads
them that way. There is no third network: the DWD grid stops at 15 E, west of
Slovakia altogether.

Licence: WGLC CC BY-SA 4.0 followed (the Zenodo record's licence field says CC BY
4.0, its text and README say CC BY-SA 4.0; the stricter one is followed, as in
countries/VE, CY, ME, GR, AM, GE, AZ, LB, IL, AL, BA, HR, RS, MK, BG, RO and HU).
FLASHMAP CC BY 4.0 in its record and file, CC BY-SA in its README. Elevation:
Copernicus DEM GLO-90, European Space Agency, free to use with attribution.
Borders: Natural Earth, public domain.
