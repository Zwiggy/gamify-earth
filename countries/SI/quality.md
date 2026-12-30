# Slovenia: what is missing, and what could mislead

The map is the WGLC world grid (WWLLN), monthly cells of 5 arc-minutes, all months
2010-2025, shared onto 0.1 degree cells by `grid.py`: 233 cells, 374,537 counted
strokes, every centre-inside cell holding strokes (the quietest holds 704, the
busiest 3,417). It is not a national stroke archive, though Slovenia has one of
the best national networks in Europe. Checked on 2026-12-30 in English and
Slovenian (lightning, strele, bliski, detekcija strel, odprti podatki): the
Slovenian Environment Agency (ARSO, Agencija Republike Slovenije za okolje)
publishes station observations, radar, forecasts and warnings as public
information for reuse with a source notice (meteo.arso.gov.si / meteo.si) and a
meteorological archive of station measurements, but no lightning strokes were
found there. ARSO's meteorologists do not measure lightning themselves: they
receive it in near real time from EIMV (Elektroinštitut Milan Vidmar), whose
SCALAR system (Slovenski Center za Avtomatsko Lokalizacijo Atmosferskih
Razelektritev, operating since 1997, sensors in Slovenia and across the western
Balkans, location accuracy under 150 m) is a member of the European EUCLID
network; SCALAR sells real-time and archive access, flash-density maps and
alarming as services to power companies, insurers, Telekom Slovenije, the
police and others, and no open licence to share those strokes was found, so they
cannot be used here. EUMETSAT's MTG Lightning Imager, the GAPS clue's fallback,
needs an account. FLASHMAP ground strokes (GLD360, daily, 0.25 degrees,
2019-2025) repeat the test in a second network (`second.py`), and the DWD
monthly lightning grid (Germany's weather service, LINET, 0.05 degrees, CC BY
4.0, covering 5-15 E, 46-56 N) reaches Slovenia's north-west as a third network:
73 of the 233 grid cells, holding 33.4 % of the counted strokes, have centres
west of 15 E and north of 46 N, and the coast, the south and the east are
outside it. If EIMV or ARSO ever publishes the SCALAR archive openly, this
country should be rebuilt from its own strokes, masts and all.

- **The numbers are too low, about two fold.** On the 39 quarter-degree cells
  whose centre is inside the outline, this data has 0.47 times FLASHMAP's ground
  strokes alone in 2019-2025 (yearly 0.33 to 0.69), above Croatia, Hungary and
  Romania (0.33) and Czechia (0.30) and close to North Macedonia (0.43) and
  Serbia (0.42). WGLC counts cloud and ground strokes together and FLASHMAP only
  ground strokes, so the true scale is lower still; the DWD LINET grid counts
  748,921 strokes in the 12 north-western quarter-degree cells in 2019-2025
  against FLASHMAP's 139,449 ground strokes and WGLC's 68,252 there, which is
  the size of what both world grids miss. Trust the pattern, not the scale: the
  two world networks rank the cells alike (rank correlation 0.96) and put their
  busiest quarter-degree cell in the same place (centre 46.125 N, 13.625 E).
  The west is busier than the east in both (FLASHMAP 3.51 against 2.50 strokes
  per km2 a year west and east of 14.8 E; WGLC 1.73 against 1.10). The
  disagreement is fairly even across the country: WGLC/FLASHMAP is 0.48 south of
  46.0 N, 0.47 from 46.0 to 46.4 N and 0.41 north of 46.4 N, and 0.48 west of
  14.2 E, 0.48 from 14.2 to 15.4 E and 0.39 east of 15.4 E, so WGLC under-hears
  the north-east a little most. That gradient is in the direction that could
  deepen the west-against-east and plain figures a little, which is why test.md
  gives the second network's figure beside every claim: FLASHMAP's west lead
  (1.36) is smaller than WGLC's on the same cells (1.53), and its plain
  quietness (0.58) matches WGLC's (0.51), so neither is manufactured by the
  gradient.
- **Summer is under-weighted.** The WGLC/FLASHMAP ratio by calendar month is
  0.44 to 0.45 in June to September but 0.53 to 1.03 in October to May. The
  grid's strokes are 30.3 % in July, 22.2 % in August, 20.1 % in June, 12.8 %
  in May and 7.2 % in September, and almost none from November to March;
  FLASHMAP puts 38.5 % in July, 28.8 % in August, 12.6 % in June and 9.3 % in
  September. Slovenia is a late-spring, summer and early-autumn lightning
  country in both networks, with the coast's autumn season on top, but the
  summer figures are the least exact, and the winter ratios in test.md rest on
  very few strokes.
- **The years cannot be compared.** Counted strokes in the grid run from 4,816
  in 2010 and 6,433 in 2011 to 47,392 in 2023 and 41,198 in 2017, with 2021
  (10,419) standing out low between its neighbours. That is the WWLLN network
  growing and changing, not the weather. Ratios within the same years are used
  throughout; no year-on-year claim is made. The period halves in test.md show
  some ratios moving across the network's growth — the pooled ranges easing
  from 1.16 to 1.00, Lake Bohinj flipping from busy to quiet (1.15 against
  0.86), the high ground easing (1.19 against 1.05) — while the coast (1.55 and
  1.75), the plain (0.62 and 0.54), the west against east (1.60 and 1.48) and
  Lake Bled's quietness (0.87 and 0.83) hold in both halves. Where a pooled
  figure and the mean of yearly ratios differ, both are shown, because the busy
  years carry the pooled figure.
- **The border is simplified, and taken as drawn.** The repo outline is one ring
  of 132 points, spanning 13.38-16.52 E and 45.43-46.86 N. Cells are kept whose
  centre is inside it; no cell was added by hand, and none of the 233
  centre-inside cells is empty, so no missing-cell border fault is hiding here.
  Edge cells along the Italian, Austrian, Hungarian and Croatian borders hold
  some strokes from outside, because a cell is about 8 by 11 km and the outline
  is simplified; the Julian Alps and Karawanks cells on the Italian and Austrian
  borders are the ones to watch, and the second network's range cells are border
  cells too, so a cross-border spill would appear in both. One cell inside no
  country outline at all sits inland at 46.6 N, 15.5 E, a sliver between the
  simplified Slovenian, Austrian and Hungarian rings; `test.py` and `second.py`
  count as sea only cells inside no outline that connect to the edge of the box,
  so that sliver does not make its two inland neighbours coast cells, and the
  coast group is the 4 real Adriatic cells. Only 2 cells have a land share under
  0.99 in `elevation.csv`, both on the coast; the lake surfaces count as land,
  so land share says nothing about the lakes' water. Across the borders, Croatia
  to the south is lit from this same world grid (its coast 1.68 times its
  inland, the same figure as Slovenia's coast, and its Dinaric high ground
  1.22, holding in its north and not its south), Hungary to the east is lit from
  the same grid (high ground 1.25, Lake Balaton level at 0.93, and its quiet
  west is the same Pannonian plain as Slovenia's quiet north-east), Austria to
  the north is lit from hours with lightning (high ground 1.42, 1.58 in summer,
  0.80 in April-May, countries/AT), and Italy to the west is still dark, so
  whether the busy coast and Julian Alps continue into Friuli and the Gulf of
  Trieste is untested from this side. SCALAR's own operators put the highest
  stroke density in the west, from the Julian Alps towards Primorska and the
  Gulf of Trieste, with peaks above 20 ground strokes per km2 a year on Nanos,
  Krvavec, Kum, Boč and Uršlja gora, and Prekmurje among the quietest ground,
  which is the shape all three networks here draw at their coarser scale.
- **The counts are not whole strokes.** Every stroke the network heard counts as
  more than one after the authors' scaling-up. `fetch.py` rounds each cell and
  month to a whole number; `grid.py` shares source cells among the 0.1 degree
  cells they overlap and rounds at the end, which differs by 1 counted stroke
  against the unrounded total (374,538 in test.py against 374,537 in grid.csv).
  No cell-month in the box is anywhere near a truncation limit: the largest
  holds about 684 counted strokes, the 192 months from January 2010 to December
  2025 are all present, and there are no duplicate rows in the sample. The
  sample is synthetic in the same way: 1,000 rows taken evenly through the
  371,445 counted strokes inside the outline, at cell centres, timed at the
  start of their month, kind unknown, spread from May 2010 to November 2025. It
  shows the shape of the data; it is not 1,000 real strokes.
- **Position is a cell, not a strike.** Source cells are about 9 km and grid
  cells about 8 by 11 km. Nothing here can see a mast, a peak, a slope or a lake
  shore, and nothing was tested about masts, towers or the ground itself;
  Poland's and Germany's mast results show what single strokes could test here
  if Slovenia's were open, and SCALAR locates strokes to under 150 m. The
  minimum feature these cells can show is a mountain range, a coastline, a large
  lake or a plain. Elevation is a cell mean from sampled DEM points: the highest
  sampled point is 2,526 m and the highest cell mean 1,742 m, while Triglav is
  2,864 m and falls between samples.
- **Cloud and ground are not separated.** `count_label` says "strokes in clouds
  and to the ground" and every sample row is kind unknown, because WWLLN does
  not separate them. FLASHMAP, the second network, is ground strokes only, and
  the DWD grid's LINET counts cloud strokes too, which is part of why its counts
  are so much larger. SCALAR separates them, which is one more reason a rebuild
  from those strokes would be better if the archive is ever published openly.

Reproducibility: `fetch.py` for 2025 alone writes 60,570 rows in the box;
`grid.py` rebuilds grid.csv from the same file, `sample.py` the sample, `test.py`
every figure in test.md and `second.py` every figure from the second and third
networks. FLASHMAP's lat and lon are the south-west corners of its cells;
`second.py` reads them that way.

Licence: WGLC CC BY-SA 4.0 followed (the Zenodo record's licence field says CC BY
4.0, its text and README say CC BY-SA 4.0; the stricter one is followed, as in
countries/VE, CY, ME, GR, AM, GE, AZ, LB, IL, AL, BA, HR, RS, MK, BG, RO and HU).
FLASHMAP CC BY 4.0 in its record and file, CC BY-SA in its README. DWD CC BY 4.0.
Elevation: Copernicus DEM GLO-90, European Space Agency, free to use with attribution.
Borders: Natural Earth, public domain.
