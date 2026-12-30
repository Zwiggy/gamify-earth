# Libya: what is missing, and what could mislead

The map comes from FLASHMAP, a world grid of strokes to the ground from Vaisala's GLD360 network: every day of 2019-2025, in
cells of 0.25 degrees (about 28 km). It holds 689,814 strokes in 2,367 cells, 0.061 per km² a year. It is not a national
archive: no open Libyan lightning data was found (`source.json`). `check.py` gives the figures in this part.

**Why this source.** The pull request drew the map from another world grid, WGLC, whose cells are finer. But WGLC hears only
0.10 times as many strokes as FLASHMAP at 19-24 N and 0.25 times at 24-28 N, and few of the August and September storms there.
Its dark south was mostly the network, not the weather. The test still uses both.

- **Few strokes.** The middle cell has 180 strokes in seven years and 827 cells have fewer than 100. The ten busiest days hold
  19.2 % of all strokes, and there was no stroke at all on 1,440 of 2,557 days. Maps from the odd and the even years agree
  fairly well (rank correlation 0.70). Trust wide areas, not single squares.
- **The end of 2025 may be short.** Checks of other African countries suggest this source lost strokes from about 21 October 2025.
  Here WGLC has 1.20 times as many strokes in November and December 2025, against 0.47 to 1.41 times in the six years before,
  so it cannot be told here. The two months hold 0.4 % of all strokes on the map.
- **The years differ a lot:** 24,395 strokes in 2022 and 254,596 in 2024. No trend is claimed.
- **Season.** August has 24.1 % of the strokes, September 22.0 % and June 14.6 %.
- **Coarse.** Nothing smaller than about 28 km can be seen: no mast, no single hill.
- **Ground strokes only,** at UTC days. `sample.csv` is 1,000 of them drawn at random, each at the centre of its cell.

## The finer grid used in the test: WGLC

This part is from the pull request and describes WGLC, not the map. "The grid" and "the map" below mean the grid that
`wglc_grid.py` makes, and `fetch.py` for WGLC is now `wglc.py`.

- **The numbers are too low, about two and a half times, and far worse in
  the south.** On the 2,367 quarter-degree cells whose centre is inside the
  outline, this data has 0.40 times FLASHMAP's ground strokes alone in
  2019-2025 (yearly 0.19 to 1.03), close to Egypt (0.45) and Cyprus (0.48),
  below Lebanon (0.57) and Israel (0.70). WGLC counts cloud and ground
  strokes together and FLASHMAP only ground strokes, so the true scale is
  lower still. By latitude the ratio is 0.10 at 19-24 N, 0.25 at 24-28 N and
  0.61 at 28-34 N; west of 17 E it is 0.44 and east of it 0.34: the
  worldwide network hears the Mediterranean north far better than the far
  south, and the south-eastern desert worst of all. Trust the pattern, not
  the scale, and trust the south least: the two networks rank the
  quarter-degree cells alike (rank correlation 0.77, lower than Egypt's 0.84
  because so many southern cells are near empty in this grid), and both put
  their busiest quarter-degree cell on the north-eastern coast (FLASHMAP
  centre 32.625 N, 22.875 E; WGLC 32.375 N, 15.125 E). North of 26.5 N both
  networks are busier than south of it, but they disagree on how much
  (FLASHMAP 0.067 against 0.053 strokes per km2 a year; WGLC 0.038 against
  0.008), which is the southern shortfall again. It is large enough to flip
  conclusions: the Tibesti and the pooled high ground trail in this grid
  and lead in FLASHMAP (test.md).
- **Late summer in the south is mostly missing from this grid.** The grid's
  strokes are 19.2 % in October, 15.6 % in November and 14.2 % in
  September, and almost none in July (0.5 %). FLASHMAP in 2019-2025 puts
  24.1 % in August and 22.0 % in September and 14.6 % in June, when the
  southern storms come, against WGLC's 6.6 %, 13.0 % and 7.1 % in the same
  years. The WGLC/FLASHMAP ratio by calendar month is 0.11-0.24 from July
  to September and 0.20 in June, against 0.88-1.12 from December to April.
  Libya is an autumn country on the coast in both networks, but the August
  south is much busier than this map shows, and every summer and southern
  ratio in test.md rests on a network hearing a tenth to a quarter of the
  ground strokes there. All months are used; a single-season grid would
  miss one end of the country or the other.
- **The years cannot be compared.** Counted strokes in the grid run from
  1,937 in 2010 and 4,628 in 2011 to 77,867 in 2015 and 76,160 in 2018, with
  12,844 in 2016 between two busy years. That is the WWLLN network growing,
  changing and being scaled, not the weather: against FLASHMAP the yearly
  ratio runs from 0.19 in 2024 to 1.03 in 2022. Ratios within the same years
  are used throughout; no year-on-year claim is made, and the period halves
  in test.md show the main northern ratios holding across the changes.
- **The desert is sparse, and the holes are real holes in the count.** Of
  the 14,812 centre-inside cells, 864 (6 %) round to no counted strokes in
  16 years and are left out of `wglc-grid.csv`, because the validator requires
  strokes above 0; 814 of them are Sahara interior cells as test.md defines
  them (10 % of the interior cells), and the map's black south-east is
  mostly them. 42 % of the country's cells (6,212) hold under 10 counted
  strokes in 16 years, 64 % of the interior cells do, and the median cell
  holds 14.2. On quarter-degree cells in 2019-2025, WGLC has 90 cells with
  no strokes where FLASHMAP has 2, so most of the black Sahara on the map
  is this network hearing almost nothing there, not proof that no storm
  ever crosses it. One bright desert square alone is mostly chance; the
  wide pattern is what repeats in the second network.
- **The border is simplified, and taken as drawn.** The repo outline is one
  ring of 253 points, Natural Earth's, taken as drawn along the straight
  southern borders with Niger, Chad, Sudan and Egypt, which says nothing
  about who should govern the ground it cuts. Cells are kept whose centre
  is inside it; no cell was added by hand. Edge cells along the Tunisian,
  Algerian, Nigerien, Chadian, Sudanese and Egyptian borders and the coast
  hold some strokes from outside, because a cell is about 10 by 11 km and
  the outline is simplified. The busiest cell in the country (centre 32.75
  N, 21.05 E) is a Jebel Akhdar coast cell, so its strokes are shared with
  the sea in a way the grid cannot separate. If the border file changes,
  `wglc_grid.py` will pick the cells up by itself.
- **The counts are not whole strokes.** Every stroke the network heard
  counts as more than one after the authors' scaling-up. `wglc.py` rounds
  each cell and month to a whole number; `wglc_grid.py` shares source cells among
  the 0.1 degree cells they overlap and rounds at the end, which differs by
  99 counted strokes against the unrounded total (547,971 in test.py
  against 547,872 in wglc-grid.csv). 
- **Position is a cell, not a strike.** Source cells are about 9 km and grid
  cells about 10 by 11 km. Nothing here can see a mast, a peak, a slope or
  a wadi, and nothing was tested about masts, towers or the ground itself.
  The minimum feature these cells can show is a coast, a mountain range or
  a desert region tens of kilometres wide, and test.md reads its range
  boxes that way.
- **Cloud and ground are not separated.** `count_label` says "strokes in
  clouds and to the ground" and every sample row is kind unknown, because
  WWLLN does not separate them. FLASHMAP, the second network, is ground
  strokes only.

Reproducibility: the WGLC file holds all 192 months of 2010-2025 with no
negative counts; `wglc.py` for 2025 alone writes 231,204 rows in the box,
neighbours and sea included. `wglc_grid.py` rebuilds wglc-grid.csv from the same file,
`test.py` every figure in test.md and `second.py`
every figure from the second network. FLASHMAP's lat and lon are the
south-west corners of its cells; `second.py` reads them that way.

Licence: WGLC CC BY-SA 4.0 followed (the Zenodo record's licence field says
CC BY 4.0, its text and README say CC BY-SA 4.0; the stricter one is
followed, as in countries/VE, CY, ME, GR, AM, GE, AZ, LB, IL, AL, BA, HR, RS
and EG). FLASHMAP CC BY 4.0 in its record and file, CC BY-SA in its README.
Elevation: Copernicus DEM GLO-90, European Space Agency, free to use with
attribution. Borders: Natural Earth, public domain.
