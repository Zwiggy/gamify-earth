# Ireland: what is missing, and what could mislead

The map is single strokes, not a world grid: Met Éireann's daily exports of
the UK Met Office's ATDnet locations, all months 2018-2025, one distinct
minute/location tuple per stroke after collapsing the export's repeated rows
(below). Grid: 943 cells with strokes and 90,751 counted strokes by
`tools/make_grid.py`; the full centre-inside lattice `test.py` builds has
946 cells and 90,963 strokes, the 212-stroke difference being three
boundary cells the two centre calculations place differently, stated rather
than hidden. No centre-inside cell is empty in the test lattice (quietest
cell 10 strokes in eight years, busiest 652).

Checked on 2026-12-30 in English and Irish (lightning, lightning archive,
open data, tintreach, cartlann tintreach, sonraí oscailte, buillí tintrí):
the national service itself publishes the archive. Met Éireann's lightning
page says daily lightning data is available to download and contains public
sector information licensed under the UK Open Government Licence v3.0;
following its Download Data link gives a public date list from 21 October
2017 and one CSV per day. The locations are ATDnet arrival-time-difference
locations sourced from the WMO SFERIC (SFUK) messages, optimised for
cloud-to-ground strokes, typical location accuracy 1-3 km, detection
efficiency variable but capable of over 90 % of cloud-to-ground flashes over
Ireland by Met Éireann's account; Valentia Observatory hosts a sensor.
Met Éireann's open data page (sonraí oscailte) puts most of its datasets
under CC BY 4.0, but the lightning page's own OGL v3.0 statement is the one
followed here, as in countries/GB/second-map, which already uses this same
Irish archive for the west of the UK. The volunteer Blitzortung network,
which Met Éireann's page also links, is stricter: its data are for private
and entertainment purposes, commercial use is prohibited, and use of its raw
lightning data is allowed only to project participants or those it has
explicitly allowed, so it cannot be used here. EUMETSAT's MTG Lightning
Imager, the GAPS clue's fallback, sits in a Data Store that needs an account
and a licence to be accepted, so it was not used. FLASHMAP ground strokes
(GLD360, daily, 0.25 degrees, 2019-2025, lat/lon read as south-west cell
corners) and the WGLC world grid (WWLLN, monthly 5 arc-minutes) repeat the
test in second and third networks (`second.py`); the DWD monthly lightning
grid used for Italy and France covers 5-15 E, 46-56 N and does not reach
Ireland at all. If Met Éireann ever publishes the years before October 2017
in the same way, this should be rebuilt over the longer record.

- **The export repeats every stroke, up to 30,000 rows a day.** The 2,922
  daily exports of 2018-2025 hold 2,663,512 rows but only 174,051 distinct
  minute/location tuples in the whole footprint (51-56 N, 11-5 W); a tuple
  is typically repeated up to 30 times. `fetch.py` collapses exact
  duplicates, which may also collapse real strokes sharing a minute and a
  rounded position; the export has no stroke id, so nothing finer can be
  told apart. 35 exports hit exactly 30,000 rows. For three capped days
  checked against the public map JSON (17 June 2023, 11 August 2024,
  14 July 2025), the JSON's distinct date/lat/lng tuples matched the CSV's
  distinct tuples exactly (2,738, 1,653 and 1,898), so in those cases the
  cap cut duplicate rows, not distinct strokes; the other capped days were
  not independently verified. 1,026 exports are empty, which in Ireland's
  climate is mostly real quiet, but uptime cannot be verified from the
  export alone. 58 exports spill a few tuples into the first minutes of the
  next local day; they are kept and do not reappear in the next day's file.
  The CSV clock is Irish civil time, converted to UTC in `fetch.py` (the
  repeated October hour is read as its first pass; no skipped-hour rows
  occurred in 2018-2025), at minute precision.
- **One day stands out: 13 July 2025.** It holds 28,474 distinct tuples in the footprint, against 1,091 to 6,291 on the other
  34 days whose export hits 30,000 rows, and 13,468 of them in Ireland's land cells, 14.8 % of the whole eight years.
  - **The file is complete, not cut short.** An export writes the day's whole list again and again until it has 30,000 rows.
    That day the list starts again from its first row at row 28,520, and nothing new follows. A long list leaves little room for
    repeats, which is why the day has almost no duplicates.
  - **The storm was real.** Met Éireann's report for July 2025 describes "a thundery breakdown" late on the 13th and through the
    14th (https://www.met.ie/warmer-than-average-july-for-ireland-with-variable-rainfall-nationwide). It gives no stroke count.
  - **The strokes are in the right places.** 99.8 % of them lie in quarter-degree cells where FLASHMAP also has strokes that day,
    and the two networks rank the cells alike (rank correlation 0.95).
  - **The number itself is not confirmed.** It is 7.3 times FLASHMAP's 3,899 ground strokes in the same box. On the nine other days
    of May to September 2025 with at least 200 FLASHMAP strokes the ratio was 1.4 to 6.5, so this is the highest, but not by much.
    The public map JSON for that date returns an error page.

  The day is kept in the map. `test.py` repeats every main ratio without it, and any claim that flips without it (the north and
  west leads, the plains' and ranges' quietness) is marked not settled in test.md. The ten busiest days hold 45 % of the land
  strokes; single storms weigh a lot here, as in the United Kingdom.
- **The scale is higher than the world networks, and unevenly.** On the
  144 quarter-degree cells whose centre is inside Ireland, 2019-2025,
  ATDnet counts 2.40 times FLASHMAP's ground strokes (by year 1.36 to 2.91,
  and 5.07 in 2025 because of 13 July) and 7.05 times WGLC's counted
  strokes; WGLC counts 0.34 of FLASHMAP, close to France's 0.29 and the
  United Kingdom's west (0.46 at -8 to -6 E, 0.27 in its east) and below
  Italy's 0.48, so a WGLC-primary map of Ireland would have been a sparse
  one: WGLC hears about 11,539 counted strokes in these cells in seven
  years against ATDnet's 81,388. That is why the national archive is the
  map source and the world grids are the checks, not the other way round.
  The networks rank the cells only moderately alike (rank correlation
  ATDnet-FLASHMAP 0.60, WGLC-FLASHMAP 0.74, ATDnet-WGLC 0.43) and put their
  busiest quarter-degree cell in different places (ATDnet in Mayo at centre
  54.125 N, 9.125 W, the 13 July storm; FLASHMAP in the midlands at
  53.125 N, 8.875 W; WGLC at 52.875 N, 7.875 E). ATDnet/FLASHMAP is 2.90
  north of 53.5 N against 1.92 in the middle band and 2.48 in the south,
  and by calendar month 4.30 in May and 3.04 in July against 0.83-1.45 in
  November to March, so the summer and northern figures are the least
  exact. Trust a pattern where the second network backs it, not the scale.
- **The years cannot be compared.** Counted land strokes run from 4,300 in
  2019 and 6,466 in 2018 to 29,335 in 2025 (13 July alone is 13,468 of
  those) and 12,720 in 2024. That is storm luck and that one day, not
  a trend. Ratios within the same years are used throughout; pooled and
  mean-of-yearly ratios are shown side by side in test.md because the busy
  years carry the pooled figure, and several pooled figures (the loughs,
  the plains, the ranges) sit below 1 while their mean of yearly ratios
  sits at or above 1.
- **The border is the Republic's outline, taken as drawn.** The repo outline
  is 2 rings of 10 and 305 points spanning 10.39-6.03 W and 51.47-55.37 N;
  Northern Ireland is a separate outline in the same file and is not in
  this grid, so cells along the land border hold only the Republic's side
  and the border plain south of Lough Neagh has just one centre-inside cell
  under 100 m in its pre-picked box, stated in test.md rather than widened
  after the fact. 189 land cells have a land share under 0.99 in
  `elevation.csv` and 11 under 0.5, nearly all on the coast; the lough
  surfaces count as land, so land share says nothing about the loughs'
  water. Three cells inside no country outline are not connected to the
  edge of the box — slivers between simplified rings; `test.py` and
  `second.py` count as sea only cells inside no outline that connect to the
  edge of the box, so those slivers do not make inland cells coast cells,
  and the Northern Ireland land border does not make a coast either.
  Across the border, the United Kingdom is lit from FLASHMAP (its WGLC
  ratio 0.46 in the far west, little lightning in Northern Ireland and the
  north of Scotland, ten busiest days 25 % of its strokes) and France from
  WGLC (ratio 0.29 to FLASHMAP, Atlantic coast quiet at 0.30, high ground
  busy in summer); Ireland's winter-busy coast and west continue the
  Atlantic pattern, and its summer inland storms are the part the world
  grids hear worst.
- **Position is 1-3 km, not a strike point.** That is exact enough for the
  mast test to be worth running (test.py, first, as AGENTS.md asks) and for
  0.1 degree geography cells of about 11 by 6.6 km, which can show a
  mountain range, a coastline, a large lough or a plain, not a single hill.
  Ireland's highest cell mean is 497 m and the highest sampled DEM point
  1,022 m (Carrauntoohil is 1,038 m and falls between samples), so the
  1,000 m threshold of the Alpine countries would test nothing here; the
  bands are Ireland's own, fixed in advance. Elevation is a cell mean from
  sampled Copernicus DEM GLO-90 points above sea level.
- **Cloud and ground are not separated.** `count_label` says "strokes,
  mostly to the ground" and every sample row is kind unknown, because the
  export has no class column. ATDnet is optimised for cloud-to-ground
  strokes and Met Éireann says only about 10 to 20 percent of lightning
  over Ireland is cloud-to-ground, so most cloud lightning is missing by
  design. FLASHMAP, the second network, is ground strokes only; WGLC counts
  cloud and ground together and still hears far less.

Reproducibility: `fetch.py` for 2018-01-01 to 2026-01-01 writes 174,051
rows in the footprint from the 2,922 daily exports (cached outside the repo
under `$MET_IE_CACHE`); `grid.py` writes the 1,000-row sample and rebuilds
grid.csv through `tools/make_grid.py`; `test.py` prints every figure in
test.md and `second.py` every figure from the second and third networks.
FLASHMAP's lat and lon are the south-west corners of its cells; `second.py`
reads them that way.

Licence: contains public sector information licensed under the Open
Government Licence v3.0 (Met Éireann / UK Met Office ATDnet), as Met
Éireann's lightning page states for its daily download. FLASHMAP CC BY 4.0
in its record and file, CC BY-SA in its README. WGLC CC BY-SA 4.0 followed
(the Zenodo record's licence field says CC BY 4.0, its text and README say
CC BY-SA 4.0; the stricter one is followed, as in countries/VE, CY, ME, GR,
IT and FR); nothing from either world grid is in the map. Elevation:
Copernicus DEM GLO-90, European Space Agency, free to use with attribution.
Borders: Natural Earth, public domain. `sites.csv` is OpenStreetMap data,
ODbL (see test.md).
