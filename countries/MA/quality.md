# Morocco: what is missing, and what could mislead

The map is FLASHMAP ground strokes (Vaisala GLD360), daily cells of 0.25 degrees,
all months 2019-2025, shared onto 0.1 degree cells by `grid.py`: 5,435 cells,
all of them with strokes, and 1,190,213 counted strokes in `grid.csv`. It is not
a national stroke archive. The GAPS clue says EUMETSAT's MTG Lightning Imager
covers Africa, its Data Store needs an account and the licence has to be
checked, and a national ground network, if there is one, is better. Checked on
2026-12-30 in English, French and Arabic for the Direction Generale de la
Meteorologie (DGM, Maroc Meteo, marocmeteo.ma): it does run a national lightning
detection network - its observation page describes a reseau de detection de la
foudre of 8 sensors, used to improve storm nowcasting and estimate lightning
risk - but no open lightning stroke archive or download from it was found, on
marocmeteo.ma or elsewhere, and asking would need an email. FLASHMAP is the map
source rather than WGLC, although WGLC's cells are finer (5 arc-minutes) and its
record longer (2010-2025), because the outline as drawn is mostly Sahara: in
review Egypt and Libya were redrawn from FLASHMAP for exactly that reason, WGLC
hardly hearing the desert. WGLC (WWLLN, monthly, cloud and ground together)
repeats the test in a second network on the same quarter-degree cells and
years, and on its longer record (`second.py`).

- **The second network hears far less, and hears the south worst.** On the 869
  quarter-degree cells whose centre is inside the outline, WGLC has 0.18 times
  FLASHMAP's ground strokes alone in 2019-2025 (yearly 0.10 to 0.48), although
  WGLC counts cloud and ground strokes together and FLASHMAP only ground
  strokes, so WGLC's true scale is lower still: 0.053 against 0.292 strokes
  per km2 a year. That is a larger shortfall than Tunisia (0.62), Egypt
  (0.45), Libya (0.40) and Algeria (0.33), and the hearing is uneven: by
  latitude the ratio is 0.15 south of 27.0 N, 0.10 at 27.0-30.0 N, 0.18 at
  30.0-33.0 N and 0.21 north of 33.0 N, and by longitude 0.13 at 12.0-8.0 W
  to 0.22 east of 4.0 W, so WGLC's coast-against-desert and Mediterranean
  coast figures run larger than FLASHMAP's, and its Anti-Atlas figure runs
  quiet where FLASHMAP leans busy. The two rank the cells alike (rank
  correlation 0.89, against Tunisia's 0.97, Egypt's 0.84, Algeria's 0.80 and
  Libya's 0.77) but disagree on the busiest cell (FLASHMAP 33.375 N, 4.875 W
  in the Middle Atlas; WGLC 33.375 N, 2.375 W further east) and on the coast
  against the desert, the Mediterranean coast against the inland, the
  Anti-Atlas and the size of the coast-against-sea lead, and test.md marks
  those not settled. Trust the pattern both networks show; trust neither
  network's absolute scale as a stroke count for a small place, and do not
  read a WGLC desert figure as the desert's own.
- **Late summer dominates, and the networks split it differently.** FLASHMAP
  puts 26.2 % of strokes in September and 20.3 % in August, 9.8 % in June, and
  under 3 % in each of November, December, January and February; WGLC puts
  14.6 % in March and 13.9 % in April, where FLASHMAP has 5.0 % and 6.2 %,
  and only 8.7 % in August and 12.5 % in September. The WGLC/FLASHMAP ratio
  by calendar month runs from 0.08 in July and August and 0.09 in June and
  September to 0.57 in December, so the summer Atlas and far-south figures
  rest on the season the two networks hear most differently, even though
  their seasonal ratios mostly agree in direction. All months are used; a
  single-season grid would miss the winter coast (coast against inland 2.12
  in December to February) or the summer Atlas (5.38 against the lower land
  in June to August, 0.93 in winter).
- **The years cannot be compared, and the last two years are far busier.**
  FLASHMAP counted strokes in the Morocco cells run from 91,759 in 2020 and
  109,285 in 2023 to 275,774 in 2024 and 265,520 in 2025; WGLC in the same
  cells runs from 18,575 in 2023 to 44,433 in 2020 over 2019-2025, and from
  6,094 in 2011 to 44,433 in 2020 over its whole record. Some of that is
  weather - the ten busiest days hold 9.8 % of all FLASHMAP strokes and 1,162
  of 2,557 days hold none in Morocco, the busiest day being 2025-09-07 with
  15,442 - and some is the networks growing, changing and being scaled, which
  is the likely reading of the 2024-2025 jump. Ratios within the same years
  are used throughout; no year-on-year claim is made, and the period halves
  in test.md show the main ratios holding in direction, with the
  coast-against-desert figure flipping across 1 (1.24 then 0.78) and the
  deep-south lead carried largely by 2022, which is why both are not settled.
- **The desert is sparse but not empty at this cell size.** No quarter-degree
  land cell is empty in seven years and only 18 hold under 100 strokes; the
  median land cell holds 994, the median southern-plain cell 638 and the
  quietest cell 0.005 strokes per km2 a year at 27.875 N, 12.875 W, against
  1.368 in the busiest Middle Atlas cell. Odd years against even years rank
  the cells alike (rank correlation 0.79), so the wide pattern repeats; one
  bright or dark desert square alone is still mostly chance, and the dark
  Atlantic strip and centre-south band on the map are regions, not single
  squares. The 0.1 degree grid.csv has no empty centre-inside cells either,
  but that is the sharing-out of quarter-degree counts, not finer knowledge:
  the map's blocks of two or three cells are one FLASHMAP cell, and nothing
  finer than 0.25 degrees should be read from it.
- **Forensics: no truncation, no copied-looking day, UTC days.** FLASHMAP's
  daily counts in the box hold no negative and no non-integer values, and the
  largest cell-day is 5,235 strokes, nowhere near a cap such as 65,535.
  Eleven non-empty days repeat an earlier day's exact pattern in the Morocco
  cells, and the busiest of them holds 3 strokes, so they are quiet days
  coinciding, not copies. WGLC holds all 192 months of 2010-2025 with no
  negative densities, no cell-month at 65,535 or above (largest counted
  cell-month in the box 204) and a largest density of 0.0981 strokes per km2
  per day, so no cap is visible there either. FLASHMAP days are UTC days and
  sample rows are timed at the start of their UTC day; WGLC months are
  calendar months. Neither file separates strokes within a day or a month, so
  no time-of-day claim is made, and a storm crossing midnight UTC is split
  between two days in the storm-day resampling.
- **The border is simplified, taken as drawn, and includes most of Western
  Sahara.** The repo MA outline is one ring of 366 points, Natural Earth's,
  running 21.42 to 35.93 N and 17.0 W to 1.07 W, so the grid includes most of
  Western Sahara; the repo also draws Western Sahara as its own EH outline
  (227 points, 20.81 to 27.66 N) overlapping it, and the southernmost EH
  ground south of the MA ring is not in this grid. Cells are kept whose
  centre is inside the MA ring; no cell was added by hand, the EH, Algeria,
  Spain, Mauritania and Mali outlines are used exactly as drawn for the sea
  test, and none of this says anything about who should govern anywhere.
  Edge cells along every border and the coast hold some strokes from outside,
  because a cell is about 28 km across and the outline is simplified; the
  long straight desert borders in particular are lines no cell can follow,
  and the southern plain and deep-south groups are read with that in mind.
  If the border file changes, `grid.py` will pick the cells up by itself.
- **The counts are whole ground strokes, shared out.** FLASHMAP counts are
  whole strokes per cell and day; `grid.py` shares each quarter-degree count
  among the 0.1 degree cells it overlaps and rounds at the end, which is why
  grid.csv holds 1,190,213 strokes against 1,187,125 in the quarter-degree
  cells whose centre is inside the outline - the difference is border cells
  shared with sea and neighbours, not invented strokes. The sample is 1,000
  of those 1,187,125 counted strokes drawn at random, at cell centres, timed
  at the start of their UTC day, kind ground. It shows the shape of the data;
  it is not 1,000 located strokes. WGLC's counts are scaled-up densities
  turned back into counted strokes in `second.py`, cloud and ground together,
  so its totals are not whole strokes and are never mixed into the map.
  Elevation is averaged over the sampled DEM points above 0 m in each 0.1
  degree cell; no grid cell has land share 0, 26 have land share under 0.5
  and 183 under 0.99, on the coast and the desert edges, which is stated so
  the under-100 m band is read as coast and plain cells, not as a surveyed
  height. The highest sampled DEM point in the grid is 4,055 m, in the High
  Atlas.
- **Position is a cell, not a strike.** Source cells are about 28 km
  north-south and 23 to 26 km east-west and grid cells about 10 by 11 km
  showing the same counts in blocks. Nothing here can see a mast, a peak, a
  slope, a town or an oasis, and nothing was tested about masts, towers or
  the ground itself; the AGENTS.md mast check cannot be run on cells this
  coarse, so the test compares the things the cells can show - coast, Rif,
  Atlas, Anti-Atlas, desert plain - against chance by moved outlines, fake
  sets and label swaps. The minimum feature is tens of kilometres wide, and
  test.md reads every group that way.
- **Ground only, in the map.** `count_label` says "strokes to the ground" and
  every sample row is kind ground, because FLASHMAP holds ground strokes
  only. Cloud strokes are missing from the map entirely; WGLC, the second
  network, counts cloud and ground together and still hears far fewer, which
  is the scale warning above.

Reproducibility: the FLASHMAP file holds all 2,557 days of 2019-2025;
`fetch.py` for 2025 alone writes 883,212 rows in the box, neighbours and sea
included. `grid.py` rebuilds grid.csv from the same file, `sample.py` the
sample, `test.py` every FLASHMAP figure in test.md and `second.py` every WGLC
figure and the comparison table. FLASHMAP's lat and lon are the south-west
corners of its cells; `fetch.py` reads them that way, and reading them as
centres would move the map half a cell.

- **Regional-totals check.** (2026-12-30, French and Arabic: impacts de foudre par region, bilan foudre annuel, and Arabic for lightning count by region): the DGM runs a lightning detection network, but no lightning totals by region, for any year, were found; its annual climate reports give temperature and rainfall, not stroke counts. With no national regional totals to judge the two world grids, the map source stays FLASHMAP for the desert reason above, and WGLC stays the second network.

Licence: FLASHMAP CC BY 4.0 in the Zenodo record and the file, CC BY-SA badge
in its README; the stricter share-alike reading is followed for anything made
from this data, as in Egypt, Libya, Tunisia and Algeria. WGLC CC BY-SA 4.0
followed (record field CC BY, text and README CC BY-SA). Elevation:
Copernicus DEM GLO-90, European Space Agency, free to use with attribution.
Borders: Natural Earth, public domain.
