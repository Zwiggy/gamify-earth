# Czechia: what is missing, and what could mislead

The map is the WGLC world grid (WWLLN), monthly cells of 5 arc-minutes, all months
2010-2025, shared onto 0.1 degree cells by `grid.py`: 985 cells, 367,800 counted
strokes, every centre-inside cell holding strokes (the quietest holds 172, the
busiest 1,398). It is not a national stroke archive, though Czechia's strokes are
archived by its weather service. Checked on 2026-12-30 in English and Czech
(lightning, blesky, bleskové výboje, detekce blesků, otevřená data): the Czech
Hydrometeorological Institute (CHMI, Český hydrometeorologický ústav) publishes
open data at opendata.chmi.cz — stations, radar, warnings and climate — but no
lightning strokes were found there. Czechia has no national lightning network of
its own: CHMI has used the Central European Lightning Detection Network (CELDN,
part of EUCLID) since 1999, operationally on a commercial basis since 2002, with
single strokes (time, latitude, longitude, peak current, cloud/ground
discrimination) archived at CHMI, some 6.4 million strokes over Czechia in
2002-2016 alone. A 2024 ALDIS/BLIDS offer to CHMI licences strokes and cloud
pulses for a yearly fee per customer and forbids reproducing or distributing the
data without prior written consent, so those strokes cannot be shared here. The
GAPS clue's DWD grid (Germany's weather service, monthly, 0.05 degrees, 2007 on,
CC BY 4.0, covering 5-15 E, 46-56 N) was not used as the map: it stops at 15 E,
leaving out the 533 grid cells east of 15 E, which hold 58.3 % of the counted
strokes on 54.2 % of the area, the busy Beskydy among them, and
countries/DE/quality.md shows its counting changed over the years so its years
cannot be compared and cloud strokes are probably counted. It is used instead as
a third network west of 15 E in `second.py`. EUMETSAT's MTG Lightning Imager, the
usual fallback, needs an account. FLASHMAP ground strokes (GLD360, daily, 0.25
degrees, 2019-2025) repeat the test in a second network (`second.py`). If CHMI
ever publishes the CELDN archive openly, this country should be rebuilt from its
own strokes, masts and all.

- **The numbers are too low, about three fold.** On the 156 quarter-degree cells
  whose centre is inside the outline, this data has 0.30 times FLASHMAP's ground
  strokes alone in 2019-2025 (yearly 0.21 to 0.41), about the same as Hungary and
  Romania (0.33) and below Switzerland (0.40), Serbia (0.42) and North Macedonia
  (0.43). WGLC counts cloud and ground strokes together and FLASHMAP only ground
  strokes, so the true scale is lower still. Trust the pattern, not the scale: the
  two networks rank the cells alike (rank correlation 0.88) and put the busiest
  quarter-degree cell in the same place (centre 49.625 N, 18.625 E, in the
  Beskydy). The east is busier than the west in both (FLASHMAP 1.58 against 0.97
  strokes per km2 a year east and west of 15.8 E; WGLC 0.45 against 0.30). The
  disagreement is fairly even across the country: WGLC/FLASHMAP is 0.30 south of
  49.3 N, 0.29 from 49.3 to 50.0 N and 0.31 north of 50.0 N, and 0.33 west of
  14.5 E, 0.28 from 14.5 to 16.5 E and 0.29 east of 16.5 E, so WGLC under-hears
  the middle a little most. That gradient is too small to manufacture the
  Beskydy or east results, which is why test.md gives the second network's figure
  beside every claim.
- **Summer is under-weighted.** The WGLC/FLASHMAP ratio by calendar month is 0.27
  to 0.28 in June to September but 0.44 to 1.33 in October to May (November's 0.0
  and February's 1.33 rest on almost no strokes in either network). The grid's
  strokes are 29.9 % in July, 29.0 % in June, 16.7 % in August and 15.8 % in May,
  and almost none from November to March; FLASHMAP puts 38.4 % in June, 30.7 % in
  July and 20.9 % in August. Czechia is a late-spring and summer lightning country
  in both networks, but the summer figures are the least exact, and the winter
  ratios in test.md rest on very few strokes.
- **The years cannot be compared.** Counted strokes in the grid run from 953 in
  2011 and 1,795 in 2010 to 47,223 in 2014 and 36,729 in 2024, with 2012 and 2014
  standing out from their neighbours. That is the WWLLN network growing and
  changing, not the weather. Ratios within the same years are used throughout; no
  year-on-year claim is made. The period halves in test.md show some ratios moving
  across the network's growth — the west-against-east figure flipping from level
  in the first half to an east lead in the second (1.00 against 0.68), the
  Krušné hory lead fading (1.60 against 0.92), the south Moravian lowland flipping
  (0.56 against 1.08) — while the high ground (1.19 and 1.14), the pooled ranges
  (1.39 and 1.22) and the Beskydy (2.98 and 2.34) hold in both halves. Where a
  pooled figure and the mean of yearly ratios differ, both are shown, because the
  busy years carry the pooled figure.
- **The border is simplified, and taken as drawn.** The repo outline is one ring
  of 240 points, spanning 12.09-18.83 E and 48.58-51.04 N. Cells are kept whose
  centre is inside it; no cell was added by hand, and none of the 985
  centre-inside cells is empty, so no missing-cell border fault is hiding here.
  Edge cells along the German, Polish, Slovak and Austrian borders hold some
  strokes from outside, because a cell is about 7 by 11 km and the outline is
  simplified; the Beskydy cells on the Slovak and Polish borders are the ones to
  watch, and the second network's Beskydy cells are border cells too, so a
  cross-border spill would appear in both. Czechia is landlocked and every sampled
  DEM point in every cell is above sea level, so `elevation.csv` land share is
  1.000 throughout and says nothing about the reservoirs' water. Austria across
  the southern border is lit (its high ground gets 1.42 times the low land in
  hours with lightning, countries/AT), Germany is lit from the DWD grid, and
  Hungary, lit from this same world grid, has high ground at 1.25 and Lake Balaton
  level at 0.93; Poland and Slovakia are still dark, so whether the busy Beskydy
  and quiet Krkonoše continue across those borders is untested from this side.
- **The counts are not whole strokes.** Every stroke the network heard counts as
  more than one after the authors' scaling-up. `fetch.py` rounds each cell and
  month to a whole number; `grid.py` shares source cells among the 0.1 degree
  cells they overlap and rounds at the end, which differs by 9 counted strokes
  against the unrounded total (367,809 in test.py against 367,800 in grid.csv).
  No cell-month in the box is anywhere near a truncation limit: the largest holds
  about 528 counted strokes, the 192 months from January 2010 to December 2025
  are all present, and there are no duplicate rows in the sample. The sample is
  synthetic in the same way: 1,000 rows taken evenly through the 363,951 counted
  strokes inside the outline, at cell centres, timed at the start of their month,
  kind unknown, spread from June 2010 to September 2025. It shows the shape of
  the data; it is not 1,000 real strokes.
- **Position is a cell, not a strike.** Source cells are about 9 km and grid cells
  about 7 by 11 km. Nothing here can see a mast, a peak, a slope or a reservoir
  shore, and nothing was tested about masts, towers or the ground itself. The
  minimum feature these cells can show is a mountain range, a large reservoir or
  a plain. Elevation is a cell mean from sampled DEM points: the highest sampled
  point is 1,472 m and the highest cell mean 1,070 m, while Sněžka is 1,603 m and
  falls between samples.
- **Cloud and ground are not separated.** `count_label` says "strokes in clouds
  and to the ground" and every sample row is kind unknown, because WWLLN does not
  separate them. FLASHMAP, the second network, is ground strokes only, and the DWD
  grid probably counts cloud strokes too (countries/DE/quality.md). CHMI's CELDN
  strokes would separate them, which is one more reason a rebuild from those
  would be better if the archive is ever published openly.

Reproducibility: `fetch.py` for 2025 alone writes 38,017 rows in the box;
`grid.py` rebuilds grid.csv from the same file, `sample.py` the sample, `test.py`
every figure in test.md and `second.py` every figure from the second and third
networks. FLASHMAP's lat and lon are the south-west corners of its cells;
`second.py` reads them that way. The DWD part of `second.py` reads the monthly
LInumsum files for 2019-2025 from a folder given as its third argument and
compares them with WGLC on the same quarter-degree cells west of 15 E, the DWD
grid's edge.

Licence: WGLC CC BY-SA 4.0 followed (the Zenodo record's licence field says CC BY
4.0, its text and README say CC BY-SA 4.0; the stricter one is followed, as in
countries/VE, CY, ME, GR, AM, GE, AZ, LB, IL, AL, BA, HR, RS, MK, BG, RO, HU and
CH). FLASHMAP CC BY 4.0 in its record and file, CC BY-SA in its README. DWD CC BY
4.0. Elevation: Copernicus DEM GLO-90, European Space Agency, free to use with
attribution. Borders: Natural Earth, public domain.
