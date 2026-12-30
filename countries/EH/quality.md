# Western Sahara: what is missing, and what could mislead

The map is FLASHMAP ground strokes (Vaisala GLD360), daily cells of 0.25 degrees,
all months 2019-2025, shared onto 0.1 degree cells by `grid.py`: 817 cells,
all of them with strokes, and 142,320 counted strokes in `grid.csv`. It is not
a national stroke archive. The GAPS clue says EUMETSAT's MTG Lightning Imager
covers Africa, its Data Store needs an account and the licence has to be
checked, and a national ground network, if there is one, is better. Checked on
2026-12-30 in English, Arabic, French and Spanish (Western Sahara, Sahara
Occidental, lightning detection network, open data, reseau de detection de la
foudre, donnees ouvertes, red de deteccion de rayos, datos abiertos, and the
Arabic equivalents): no open national lightning stroke archive or download for
Western Sahara was found in any of them, and no national ground network
publishing located strokes. Morocco's Direction Generale de la Meteorologie
(Maroc Meteo) runs a lightning detection network of 8 sensors, but publishes
no open stroke archive, and asking would need an email. FLASHMAP is the map
source rather than WGLC, although WGLC's cells are finer (5 arc-minutes) and
its record longer (2010-2025), because this is sparse desert: in review Egypt
and Libya were redrawn from FLASHMAP for exactly that reason, WGLC hardly
hearing the desert. WGLC (WWLLN, monthly, cloud and ground together) repeats
the test in a second network on the same quarter-degree cells and years, and
on its longer record (`second.py`).

- **The outline as drawn is the inland and eastern part only, and barely
  reaches the sea.** The repo EH outline is one ring of 227 points, Natural
  Earth's, running 20.81 to 27.66 N and 17.1 W to 8.68 W. The repo MA outline
  includes most of Western Sahara, including nearly all its Atlantic coast,
  and the two rings do not overlap: no 0.1 degree cell centre is inside both
  (checked against the border file), so together they partition the ground,
  the EH ring holding the inland east and south and the MA ring the coastal
  west and north. Inside the EH ring there is exactly one quarter-degree coast
  cell and one adjacent sea cell, in the south, so no coast claim can be
  tested here and test.md marks every coast row not settled; the coastal
  pattern, if wanted, lives in the Morocco contribution. Cells are kept whose
  centre is inside the EH ring; no cell was added by hand, the MA, Mauritania,
  Algeria and Mali outlines are used exactly as drawn for the sea test, and
  none of this says anything about who should govern anywhere. Edge cells
  along every border hold some strokes from outside, because a cell is about
  28 km across and the outline is simplified; the long straight desert borders
  in particular are lines no cell can follow, and the north, east and
  southern-plain groups are read with that in mind. The outline is also narrow
  at 25-26 N, which holds only 1.3 % of strokes against 21.1 % at 26-27 N, so
  latitude bands there are shape, not just weather. If the border file
  changes, `grid.py` will pick the cells up by itself.
- **The second network hears far less, and hears the north and east worst.**
  On the 135 quarter-degree cells whose centre is inside the outline, WGLC
  has 0.13 times FLASHMAP's ground strokes alone in 2019-2025 (yearly 0.02 to
  0.28), although WGLC counts cloud and ground strokes together and FLASHMAP
  only ground strokes, so WGLC's true scale is lower still: 0.030 against
  0.226 strokes per km2 a year. That is a larger shortfall than Morocco
  (0.18), Tunisia (0.62), Egypt (0.45), Libya (0.40) and Algeria (0.33), and
  the hearing is uneven: by latitude the ratio is 0.16 south of 23.0 N, 0.13
  at 23.0-25.0 N and 0.07 north of 25.0 N, and by longitude 0.17 west of
  14.0 W to 0.07 east of 12.0 W, so WGLC's north, east and higher-ground
  figures run quieter than FLASHMAP's and its south figure larger. The two
  rank the cells alike (rank correlation 0.78, against Morocco's 0.89,
  Tunisia's 0.97, Egypt's 0.84, Algeria's 0.80 and Libya's 0.77) and both put
  the busiest cell in the south (FLASHMAP 22.125 N, 13.125 W; WGLC 22.625 N,
  14.125 W), and they agree in direction on south, north, east and higher
  ground; they do not agree on the size, on the centre on the longer record,
  or on the one coast cell, and test.md marks those not settled. Trust the
  pattern both networks show; trust neither network's absolute scale as a
  stroke count for a small place, and do not read a WGLC northern figure as
  the north's own.
- **Late summer dominates, and the networks split the year differently.**
  FLASHMAP puts 42.0 % of strokes in September and 30.9 % in August, 5.7 % in
  December and under 1 % in each of January, February and March; WGLC puts
  33.0 % in December and 12.6 % in November, where FLASHMAP has 5.7 % and
  3.1 %, and only 14.9 % in August and 17.8 % in September. The WGLC/FLASHMAP
  ratio by calendar month runs from 0.06 in July, August and September to
  1.21 in February, so the busy-south figure rests on the season the two
  networks hear most differently, even though their seasonal ratios agree in
  direction, and WGLC's winter weight is its own hearing, not a winter storm
  season either network can confirm alone. All months are used; a
  single-season grid would miss most of the year either way.
- **The years cannot be compared, and one year breaks the pattern.**
  FLASHMAP counted strokes in these cells run from 7,069 in 2020 and 12,825 in
  2021 to 32,863 in 2022, 30,125 in 2024 and 33,756 in 2025; WGLC in the same
  cells runs from 319 in 2019 to 9,268 in 2022 over 2019-2025, and from 265
  in 2012 to 9,268 in 2022 over its whole record. Some of that is weather -
  the ten busiest days hold 27.5 % of all FLASHMAP strokes and 2,076 of 2,557
  days hold none here, the busiest day being 2025-08-09 with 7,299 - and some
  is the networks growing, changing and being scaled. In 2024 the north and
  higher ground are above 1 against the rest, the only year they are, which
  is why year-resampled ranges carry the settled claims. Ratios within the
  same years are used throughout; no year-on-year claim is made, and the
  period halves in test.md hold in direction.
- **The desert is sparse, and the test is coarse: 135 cells.** No
  quarter-degree land cell is empty in seven years and none holds under 100
  strokes; the median land cell holds 894, the median southern-plain cell
  1,610 and the quietest cell 0.068 strokes per km2 a year at 21.375 N,
  16.625 W, against 0.714 in the busiest southern cell. But 135 cells is few
  beside Morocco's 869, odd years against even years rank the cells only
  moderately alike (rank correlation 0.43, against Morocco's 0.79), so the
  wide south-busy pattern repeats and one bright or dark square alone is
  still mostly chance. The 0.1 degree grid.csv has no empty centre-inside
  cells either, but that is the sharing-out of quarter-degree counts, not
  finer knowledge: the map's blocks of two or three cells are one FLASHMAP
  cell, and nothing finer than 0.25 degrees should be read from it.
- **Forensics: no truncation, no copied-looking day, UTC days.** FLASHMAP's
  daily counts in the box hold no negative and no non-integer values, and the
  largest cell-day is 2,217 strokes, nowhere near a cap such as 65,535. Four
  non-empty days repeat an earlier day's exact pattern in these cells, and the
  busiest of them holds 2 strokes, so they are quiet days coinciding, not
  copies. WGLC holds all 192 months of 2010-2025 with no negative densities,
  no cell-month at 65,535 or above (largest counted cell-month in the box 79)
  and a largest density of 0.0332 strokes per km2 per day, so no cap is
  visible there either. FLASHMAP days are UTC days and sample rows are timed
  at the start of their UTC day; WGLC months are calendar months. Neither file
  separates strokes within a day or a month, so no time-of-day claim is made,
  and a storm crossing midnight UTC is split between two days in the
  storm-day resampling.
- **The counts are whole ground strokes, shared out.** FLASHMAP counts are
  whole strokes per cell and day; `grid.py` shares each quarter-degree count
  among the 0.1 degree cells it overlaps and rounds at the end, which is why
  grid.csv holds 142,320 strokes against 150,884 in the quarter-degree cells
  whose centre is inside the outline - the difference is border cells shared
  with neighbours and sea, not invented strokes. The sample is 1,000 of those
  150,884 counted strokes drawn at random, at cell centres, timed at the start
  of their UTC day, kind ground. It shows the shape of the data; it is not
  1,000 located strokes. WGLC's counts are scaled-up densities turned back
  into counted strokes in `second.py`, cloud and ground together, so its
  totals are not whole strokes and are never mixed into the map. Elevation is
  averaged over the sampled DEM points above 0 m in each 0.1 degree cell; no
  grid cell has land share 0, none under 0.5 and 1 under 0.99, and the highest
  sampled DEM point in the grid is 616 m, with no quarter-degree cell mean
  reaching 600 m, which is stated so the elevation bands are read as low
  desert relief, not mountains.
- **Position is a cell, not a strike.** Source cells are about 28 km
  north-south and 25 to 26 km east-west and grid cells about 10 by 11 km
  showing the same counts in blocks. Nothing here can see a mast, a peak, a
  slope, a town or an oasis, and nothing was tested about masts, towers or
  the ground itself; the AGENTS.md mast check cannot be run on cells this
  coarse, so the test compares the things the cells can show - south, north,
  east, desert plain, low higher ground - against chance by moved outlines,
  fake sets and label swaps. The minimum feature is tens of kilometres wide,
  and test.md reads every group that way.
- **Ground only, in the map.** `count_label` says "strokes to the ground" and
  every sample row is kind ground, because FLASHMAP holds ground strokes
  only. Cloud strokes are missing from the map entirely; WGLC, the second
  network, counts cloud and ground together and still hears far fewer, which
  is the scale warning above.

Reproducibility: the FLASHMAP file holds all 2,557 days of 2019-2025;
`fetch.py` for 2025 alone writes 201,175 rows in the box, neighbours and sea
included. `grid.py` rebuilds
grid.csv from the same file, `sample.py` the sample, `test.py` every FLASHMAP
figure in test.md and `second.py` every WGLC figure and the comparison table.
FLASHMAP's lat and lon are the south-west corners of its cells; `fetch.py`
reads them that way, and reading them as centres would move the map half a
cell.

- **Regional-totals check.** (2026-12-30, Spanish, French and Arabic: numero de rayos por region, impacts de foudre par region, and Arabic equivalents): Western Sahara has no national meteorological service publishing lightning totals by region, for any year, and none were found from Morocco's DGM for this territory either. With no national regional totals to judge the two world grids, the map source stays FLASHMAP for the sparse-desert reason above, and WGLC stays the second network.

Licence: FLASHMAP CC BY 4.0 in the Zenodo record and the file, CC BY-SA badge
in its README; the stricter share-alike reading is followed for anything made
from this data, as in Egypt, Libya, Tunisia, Algeria and Morocco. WGLC CC
BY-SA 4.0 followed (record field CC BY, text and README CC BY-SA). Elevation:
Copernicus DEM GLO-90, European Space Agency, free to use with attribution.
Borders: Natural Earth, public domain.
