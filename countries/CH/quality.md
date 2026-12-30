# Switzerland: what is missing, and what could mislead

The map is the WGLC world grid (WWLLN), monthly cells of 5 arc-minutes, all months
2010-2025, shared onto 0.1 degree cells by `grid.py`: 490 cells, 265,783 counted
strokes, every centre-inside cell holding strokes (the quietest holds 97, the busiest
1,983). It is not a national stroke archive, though Switzerland has one that is not
published. Checked on 2026-12-30 in English, German, French and Italian (lightning,
Blitzdaten, foudre, éclairs, fulmini, open data): MeteoSwiss, the Federal Office of
Meteorology and Climatology, has run Open Government Data since May 2025
(opendatadocs.meteoswiss.ch, files through the federal STAC API at data.geo.admin.ch,
free to use with the source cited), but its 24 collections in that API on 2026-12-30
held stations, radar, hail, pollen, forecasts and climate grids and no lightning
collection; lightning (Blitzdaten, a satellite-derived collection) is listed only as
further data under clarification. MeteoSwiss does hold a Vaisala THX stroke archive
from 2005, described in its public lightning-anemoi-dataset code — one file a day,
time, longitude, latitude, current and more — but the archive path in that code is an
internal store, not a download, and no licence for the strokes is stated. A Zenodo
archive for a MeteoSwiss lightning-nowcasting paper holds training patches, not a
stroke archive. The GAPS clue's DWD grid (Germany's weather service, monthly,
0.05 degrees, 2007 on, CC BY 4.0, covering 5-15 E, 46-56 N) was not used as the map:
it stops at 46 N, leaving out the 9 grid cells south of 46 N, which hold 2.7 % of the
counted strokes on 1.9 % of the area, the busy Ticino lowland among them, and
countries/DE/quality.md shows its counting changed over the years so its years cannot
be compared and cloud strokes are probably counted. It is used instead as a third
network north of 46 N in `second.py`. EUMETSAT's MTG Lightning Imager, the usual
fallback, needs an account. FLASHMAP ground strokes (GLD360, daily, 0.25 degrees,
2019-2025) repeat the test in a second network (`second.py`). If MeteoSwiss ever
publishes the THX archive, this country should be rebuilt from its own strokes, masts
and all.

- **The numbers are too low, about two and a half fold.** On the 75 quarter-degree
  cells whose centre is inside the outline, this data has 0.40 times FLASHMAP's
  ground strokes alone in 2019-2025 (yearly 0.21 to 0.72), about the same as Serbia
  (0.42) and North Macedonia (0.43) and above Hungary and Romania (0.33). WGLC counts
  cloud and ground strokes together and FLASHMAP only ground strokes, so the true
  scale is lower still. Trust the pattern, not the scale: the two networks rank the
  cells alike (rank correlation 0.87) and put the busiest quarter-degree cell in the
  same place (centre 46.125 N, 8.875 E, in Ticino). The east is busier than the west
  in both (FLASHMAP 1.87 against 1.22 strokes per km2 a year east and west of 8.2 E;
  WGLC 0.77 against 0.46). The disagreement is not even across the country:
  WGLC/FLASHMAP is 0.30 south of 46.35 N, 0.39 from 46.35 to 47.0 N and 0.46 north of
  47.0 N, and 0.35 west of 7.5 E, 0.40 from 7.5 to 9.0 E and 0.44 east of 9.0 E, so
  WGLC under-hears the south and west most. That gradient could deepen the western
  lakes' quietness and flatten the south's lead in this data, which is why test.md
  gives the second network's figure beside every claim and does not lean on the
  south-against-north pooled figure, where the two networks differ (below).
- **Summer is under-weighted.** The WGLC/FLASHMAP ratio by calendar month is 0.34 to
  0.40 in June to September but 0.64 to 1.16 in October to May (January's 1.51 rests
  on almost no strokes in either network). The grid's strokes are 33.8 % in July,
  25.9 % in June, 20.6 % in August and 10.9 % in May, and almost none from November to
  March; FLASHMAP puts 33.3 % in July, 32.5 % in June and 23.0 % in August.
  Switzerland is a late-spring and summer lightning country in both networks, but the
  summer figures are the least exact, and the winter ratios in test.md rest on very
  few strokes — in the high Alps, on almost none at all.
- **The years cannot be compared.** Counted strokes in the grid run from 1,271 in
  2011 and 3,556 in 2013 to 35,957 in 2022 and 36,798 in 2023. That is the WWLLN
  network growing and changing, not the weather. Ratios within the same years are
  used throughout; no year-on-year claim is made. The period halves in test.md show
  some ratios moving across the network's growth — the south-against-north lead
  smaller in the second half (1.07 against 1.34), the southern lowland's lead over
  the Plateau smaller too (2.43 against 3.42), Lake Geneva quieter (0.59 against
  0.79) — while the high ground stays level in both halves (0.94 and 1.00) and the
  pooled lakes stay quiet in both (0.87 and 0.85). Where a pooled figure and the mean
  of yearly ratios differ, both are shown, because the busy later years carry the
  pooled figure.
- **The border is simplified, and taken as drawn.** The repo outline is one ring of
  187 points, spanning 5.97-10.45 E and 45.83-47.78 N. Cells are kept whose centre is
  inside it; no cell was added by hand, and none of the 490 centre-inside cells is
  empty, so no missing-cell border fault is hiding here. Edge cells along the French,
  German, Austrian, Liechtenstein and Italian borders hold some strokes from outside,
  because a cell is about 8 by 11 km and the outline is simplified; the Lake
  Constance cells are Swiss shore cells only, the lake itself being shared with
  Germany and Austria. Switzerland is landlocked and every sampled DEM point in every
  cell is above sea level, so `elevation.csv` land share is 1.000 throughout and says
  nothing about the lakes' water. Austria across the eastern border is lit (its high
  ground gets 1.42 times the low land in hours with lightning, countries/AT);
  Germany is lit from the DWD grid; France, Italy and Liechtenstein are still dark,
  so whether the quiet Pennine Alps and the busy Ticino continue across those borders
  is untested from this side.
- **The counts are not whole strokes.** Every stroke the network heard counts as more
  than one after the authors' scaling-up. `fetch.py` rounds each cell and month to a
  whole number; `grid.py` shares source cells among the 0.1 degree cells they overlap
  and rounds at the end, which differs by 5 counted strokes against the unrounded
  total (265,788 in test.py against 265,783 in grid.csv). No cell-month in the box is
  anywhere near a truncation limit: the largest holds about 288 counted strokes, the
  192 months from January 2010 to December 2025 are all present, and there are no
  duplicate rows in the sample. The sample is synthetic in the same way: 1,000 rows
  taken evenly through the 264,530 counted strokes inside the outline, at cell
  centres, timed at the start of their month, kind unknown, spread from May 2010 to
  September 2025. It shows the shape of the data; it is not 1,000 real strokes.
- **Position is a cell, not a strike.** Source cells are about 9 km and grid cells
  about 8 by 11 km. Nothing here can see a mast, a peak, a slope or a lakeshore, and
  nothing was tested about masts, towers or the ground itself. The minimum feature
  these cells can show is a mountain range, a large lake or a plain. Elevation is a
  cell mean from sampled DEM points: the highest sampled point is 4,294 m and the
  highest cell mean 3,130 m, while Monte Rosa is 4,634 m and falls between samples.
- **Cloud and ground are not separated.** `count_label` says "strokes in clouds and
  to the ground" and every sample row is kind unknown, because WWLLN does not
  separate them. FLASHMAP, the second network, is ground strokes only, and the DWD
  grid probably counts cloud strokes too (countries/DE/quality.md). MeteoSwiss's THX
  files would separate them, which is one more reason a rebuild from those would be
  better if the archive is ever published.

Reproducibility: `fetch.py` for 2025 alone writes 94,325 rows in the box; `grid.py`
rebuilds grid.csv from the same file, `sample.py` the sample, `test.py` every figure
in test.md and `second.py` every figure from the second and third networks.
FLASHMAP's lat and lon are the south-west corners of its cells; `second.py` reads
them that way. The DWD part of `second.py` reads the monthly LInumsum files for
2019-2025 from a folder given as its third argument and compares them with WGLC on
the same quarter-degree cells at or north of 46 N, the DWD grid's edge.

Licence: WGLC CC BY-SA 4.0 followed (the Zenodo record's licence field says CC BY
4.0, its text and README say CC BY-SA 4.0; the stricter one is followed, as in
countries/VE, CY, ME, GR, AM, GE, AZ, LB, IL, AL, BA, HR, RS, MK, BG, RO and HU).
FLASHMAP CC BY 4.0 in its record and file, CC BY-SA in its README. DWD CC BY 4.0.
Elevation: Copernicus DEM GLO-90, European Space Agency, free to use with
attribution. Borders: Natural Earth, public domain.
