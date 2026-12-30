# Italy: what is missing, and what could mislead

The map is the WGLC world grid (WWLLN), monthly cells of 5 arc-minutes, all months
2010-2025, shared onto 0.1 degree cells by `grid.py`: 3,306 cells, 5,468,039 counted
strokes, every centre-inside cell holding strokes (the quietest holds 230, the
busiest 5,487). It is not a national stroke archive, though Italy has two national
networks. Checked on 2026-12-30 in English and Italian (lightning, fulmini, scariche
atmosferiche, rilevamento fulmini, dati aperti): the Aeronautica Militare's LAMPINET
network (15 Vaisala sensors, since 2004, processed at the CNMCA at Pratica di Mare)
feeds the Dipartimento della Protezione Civile's Radar-DPC platform, whose LTG
lightning-frequency map is published in open access under CC BY-SA with a 10-minute
update; but it is a real-time estimate of the absolute frequency of lightning, shown
for the last 24 hours, and no historical archive of strokes or of past LTG maps was
found there, so not even one lightning season can be fetched from it and a map from
it would be a day. The other network, SIRF (Sistema Italiano Rilevamento Fulmini,
since 1994, the Italian member of the European EUCLID network, with a homogeneous
archive back to 1994 and location accuracy around a kilometre), was CESI's and was
acquired by Meteorage in 2020; its strokes are sold as real-time and archive
services, ground-flash-density values from it are sold per query through CEI's
ProDis application, and no open licence to share those strokes was found, so they
cannot be used here. EUMETSAT's MTG Lightning Imager, the GAPS clue's fallback,
needs an account. FLASHMAP ground strokes (GLD360, daily, 0.25 degrees, 2019-2025)
repeat the test in a second network (`second.py`), and the DWD monthly lightning
grid (Germany's weather service, LINET, 0.05 degrees, CC BY 4.0, covering 5-15 E,
46-56 N) reaches Italy's Alpine north as a third network: 325 of the 3,306 grid
cells, holding 7.7 % of the counted strokes, have centres west of 15 E and north of
46 N, and the coast, the peninsula and the islands are outside it. If the
Aeronautica Militare, the Protezione Civile or Meteorage ever publishes a LAMPINET
or SIRF archive openly, this country should be rebuilt from its own strokes, masts
and all.

- **The numbers are too low, about two fold, and unevenly.** On the 528
  quarter-degree cells whose centre is inside the outline, this data has 0.48 times
  FLASHMAP's ground strokes alone in 2019-2025 (yearly 0.30 to 0.67), close to
  Slovenia (0.47) and above Croatia, Hungary and Romania (0.33). WGLC counts cloud
  and ground strokes together and FLASHMAP only ground strokes, so the true scale
  is lower still; the DWD LINET grid counts 2,027,738 strokes in the 50 northern
  quarter-degree cells in 2019-2025 against FLASHMAP's 603,392 ground strokes and
  WGLC's 241,611 there, which is the size of what both world grids miss. Trust the
  pattern, not the scale: the two world networks rank the cells alike (rank
  correlation 0.87, lower than Slovenia's 0.96) but put their busiest
  quarter-degree cell in different places (FLASHMAP at centre 45.875 N, 9.375 E, in
  the Como foothills; WGLC at 44.375 N, 9.375 E, on the Ligurian coast; the busiest
  0.1 degree cell is at 44.4 N, 8.7 E, mean elevation 370 m, and the quietest at
  45.6 N, 7.1 E, mean elevation 1,980 m, in the Western Alps). The disagreement is
  not even across the country, and that is this map's main weakness: WGLC/FLASHMAP
  is 0.64 south of 40.0 N, 0.51 from 40.0 to 42.0 N, 0.50 from 42.0 to 44.0 N and
  0.40 from 44.0 N northwards, and 0.41 west of 10.0 E, 0.45 from 10.0 to 13.0 E,
  0.55 from 13.0 to 16.0 E and 0.58 east of 16.0 E, so WGLC under-hears the north
  and west most. That gradient is in the direction that could deepen the Alpine,
  Po plain and north-against-south quietness and flatter Sicily, which is why
  test.md gives the second network's figure beside every claim and only calls a
  figure settled where FLASHMAP settles it too: the high ground's and named
  ranges' quietness and Sardinia's quietness survive that check, while the
  all-year coast lead (FLASHMAP 1.01), the Po plain's all-year quietness (1.02),
  the pooled islands (0.80, the other way) and the north-against-south figure
  (1.20, the other way) do not, and are marked not settled there.
- **Summer is under-weighted.** The WGLC/FLASHMAP ratio by calendar month is 0.38
  to 0.46 in June to September but 0.74 to 1.08 in October to May. The grid's
  strokes are 22.5 % in August, 16.3 % in July, 14.7 % in September, 13.1 % in
  June, 9.0 % in May and 8.4 % in October, with 1.4-1.9 % in each winter month;
  FLASHMAP puts 30.0 % in August, 22.0 % in July, 16.6 % in September and 11.8 %
  in June. Italy is a late-spring, summer and autumn lightning country in the
  north and an autumn and winter one on the coasts and islands in both networks,
  but the summer figures are the least exact, and the winter ratios in test.md
  rest on far fewer strokes than the summer ones.
- **The years cannot be compared.** Counted strokes in the grid run from 75,506 in
  2010 and 42,986 in 2011 to 529,028 in 2025 and 507,022 in 2019, with 2021
  (310,209) and 2024 (296,649) standing out low between their neighbours. That is
  the WWLLN network growing and changing, not the weather. Ratios within the same
  years are used throughout; no year-on-year claim is made. The period halves in
  test.md show some ratios moving across the network's growth — the pooled lakes
  from 0.82 to 1.08, the Po plain from 0.56 to 0.76, north against south from
  0.65 to 0.81, the coast easing from 1.39 to 1.22 — while the high ground (0.74
  and 0.76), the pooled ranges (0.68 and 0.68), Sicily (1.49 and 1.63) and
  Sardinia (0.53 and 0.66) hold in both halves. Where a pooled figure and the mean
  of yearly ratios differ, both are shown, because the busy years carry the pooled
  figure; here none of them flips.
- **The border is simplified, and taken as drawn.** The repo outline is 8 rings of
  383, 14, 8, 8, 90, 82, 7 and 9 points — mainland, Sicily, Sardinia and small
  islands — spanning 6.63-18.49 E and 36.69-47.08 N. Cells are kept whose centre
  is inside it; no cell was added by hand, and none of the 3,306 centre-inside
  cells is empty, so no missing-cell border fault is hiding here. Edge cells along
  the French, Swiss, Austrian and Slovenian borders hold some strokes from
  outside, because a cell is about 8 by 11 km and the outline is simplified; the
  Alpine range cells on those borders are the ones to watch, and the second
  network's range cells are border cells too, so a cross-border spill would appear
  in both. Seven cells inside no country outline at all are not connected to the
  edge of the box — slivers between simplified rings; `test.py` and `second.py`
  count as sea only cells inside no outline that connect to the edge of the box,
  so those slivers do not make inland cells coast cells. 355 cells have a land
  share under 0.99 in `elevation.csv` and 64 under 0.5, nearly all on the coast;
  the lake surfaces count as land, so land share says nothing about the lakes'
  water. Across the borders, Slovenia to the north-east is lit from this same
  world grid (its coast 1.68 times its inland, its high ground 1.10 and not
  settled), Switzerland to the north-west likewise (high ground 0.96 and level,
  its Alps pooled quiet at 0.69, its big lakes pooled 0.86), Austria to the north
  is lit from hours with lightning (high ground 1.42 in hours, 1.20 in FLASHMAP
  strokes), and Croatia across the Adriatic likewise from this grid (coast 1.68,
  high ground 1.22 holding in its north and not its south, islands 1.19 against
  its mainland coast). Italy's quiet Alps continue Switzerland's, its busy autumn
  and winter coast continues Slovenia's and Croatia's, and whether its busy
  Ligurian coast and quiet Western Alps continue into France is untested from this
  side, France still being dark. SIRF's own climatologies put the highest
  ground-flash densities in the north-east, on the southern flank of the Eastern
  Alps and towards Friuli, with a secondary maximum on the Ligurian coast, which
  is the shape both networks here draw at their coarser scale, the DWD grid
  included.
- **The counts are not whole strokes.** Every stroke the network heard counts as
  more than one after the authors' scaling-up. `fetch.py` rounds each cell and
  month to a whole number; `grid.py` shares source cells among the 0.1 degree
  cells they overlap and rounds at the end, which differs by 7 counted strokes
  against the unrounded total (5,468,046 in test.py against 5,468,039 in
  grid.csv). No cell-month in the box is anywhere near a truncation limit: the
  largest holds about 2,183 counted strokes, the 192 months from January 2010 to
  December 2025 are all present, and there are no duplicate rows in the sample.
  The sample is synthetic in the same way: 1,000 rows taken evenly through the
  5,477,454 counted strokes inside the outline, at cell centres, timed at the
  start of their month, kind unknown, spread from January 2010 to December 2025.
  It shows the shape of the data; it is not 1,000 real strokes.
- **Position is a cell, not a strike.** Source cells are about 9 km and grid cells
  about 8 by 11 km. Nothing here can see a mast, a peak, a slope or a lake shore,
  and nothing was tested about masts, towers or the ground itself; Poland's and
  Germany's mast results show what single strokes could test here if Italy's were
  open, and SIRF and LAMPINET locate strokes to around a kilometre. The minimum
  feature these cells can show is a mountain range, a coastline, a large island, a
  large lake or a plain. The lake rectangles hold the foothills around the water
  (mean elevation 723 m), so a lake figure here is a lake-and-foothills figure.
  Elevation is a cell mean from sampled DEM points: the highest sampled point is
  4,419 m and the highest cell mean 3,419 m, while Mont Blanc is 4,808 m and
  falls between samples.
- **Cloud and ground are not separated.** `count_label` says "strokes in clouds
  and to the ground" and every sample row is kind unknown, because WWLLN does not
  separate them. FLASHMAP, the second network, is ground strokes only, and the DWD
  grid's LINET counts cloud strokes too, which is part of why its counts are so
  much larger. SIRF and LAMPINET separate them, which is one more reason a rebuild
  from those strokes would be better if an archive is ever published openly.

Reproducibility: `fetch.py` for 2025 alone writes 1,873,719 rows in the box;
`grid.py` rebuilds grid.csv from the same file, `sample.py` the sample, `test.py`
every figure in test.md and `second.py` every figure from the second and third
networks. FLASHMAP's lat and lon are the south-west corners of its cells;
`second.py` reads them that way.

Licence: WGLC CC BY-SA 4.0 followed (the Zenodo record's licence field says CC BY
4.0, its text and README say CC BY-SA 4.0; the stricter one is followed, as in
countries/VE, CY, ME, GR, AM, GE, AZ, LB, IL, AL, BA, HR, RS, MK, BG, RO, HU, CH,
CZ, SK and SI). FLASHMAP CC BY 4.0 in its record and file, CC BY-SA in its README.
DWD CC BY 4.0. Elevation: Copernicus DEM GLO-90, European Space Agency, free to use
with attribution. Borders: Natural Earth, public domain.
