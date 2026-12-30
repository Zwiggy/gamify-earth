# Egypt: what is missing, and what could mislead

The map comes from FLASHMAP, a world grid of strokes to the ground from Vaisala's GLD360 network: every day of 2019-2025, in
cells of 0.25 degrees (about 28 km). It holds 486,884 strokes in 1,447 cells, 0.07 per km² a year. It is not a national
archive: no open Egyptian lightning data was found (`source.json`). `check.py` gives the figures in this part.

**Why this source.** The pull request drew the map from another world grid, WGLC, whose cells are finer. But WGLC hears only
0.25 times as many strokes as FLASHMAP at 22-25 N and almost none of the August storms there, and it is empty in 149 of these
cells where FLASHMAP is empty in 1. Its dark south was mostly the network, not the weather. The test still uses both.

- **Few strokes.** The middle cell has 126 strokes in seven years and 645 cells have fewer than 100. The ten busiest days hold
  28.5 % of all strokes, and there was no stroke at all on 1,860 of 2,557 days. Maps from the odd and the even years agree only
  loosely (rank correlation 0.49). Trust wide areas, not single squares.
- **The end of 2025 looks short.** Checks of other African countries suggest this source lost strokes from about 21 October 2025.
  Here WGLC has 1.19 times as many strokes in November and December 2025, against 0.31 to 0.70 times in the six years before.
  Those are Egypt's stormy months, so 2025 is probably too low. The two months hold 5.5 % of all strokes on the map; it keeps them.
- **The years differ a lot:** 37,218 strokes in 2022 and 105,852 in 2019. No trend is claimed.
- **Season.** November has 32.2 % of the strokes, October 20.9 % and August, when storms reach the far south, 18.8 %.
- **Coarse.** Nothing smaller than about 28 km can be seen: no mast, no hill, not the flooded Nile valley.
- **Ground strokes only,** at UTC days. `sample.csv` is 1,000 of them drawn at random, each at the centre of its cell.

## The finer grid used in the test: WGLC

This part is from the pull request and describes WGLC, not the map. "The grid" and "the map" below mean the grid that
`wglc_grid.py` makes, and `fetch.py` for WGLC is now `wglc.py`.

- **The numbers are too low, about twofold, and far worse in the south.** On the
  1,447 quarter-degree cells whose centre is inside the outline, this data has 0.45
  times FLASHMAP's ground strokes alone in 2019-2025 (yearly 0.10 to 1.03), close to
  Cyprus (0.48), below Lebanon (0.57) and Israel (0.70). WGLC counts cloud and ground
  strokes together and FLASHMAP only ground strokes, so the true scale is lower
  still. By latitude the ratio is 0.25 at 22-25 N, 0.48 at 25-28 N and 0.73 at
  28-32 N: the worldwide network hears the Mediterranean north far better than the
  far south. Trust the pattern, not the scale, and trust the south least: the two
  networks rank the quarter-degree cells alike (rank correlation 0.84, lower than
  Lebanon's 0.98 or Israel's 0.91 because so many southern cells are near empty), and
  both put their busiest quarter-degree cell in the south-east, by the Red Sea
  (FLASHMAP centre 22.125 N, 36.625 E; WGLC 22.625 N, 35.625 E). North of 28 N both
  networks are busier than south of it, but they disagree on how much (FLASHMAP 0.083
  against 0.062 strokes per km2 a year; WGLC 0.060 against 0.017), which is the
  southern shortfall again.
- **Late summer in the south is almost missing from this grid.** The grid's strokes
  are 37.6 % in November and 25.6 % in October, 6.7-7.9 % in each of January to
  March, and almost none from May to September (June 0.5 %, July 0.1 %, August
  1.5 %, September 1.0 %). FLASHMAP in 2019-2025 puts 32.2 % in November and 20.9 %
  in October, but also 18.8 % in August and 5.8 % in May, when the southern storms
  come. The WGLC/FLASHMAP ratio by calendar month is 0.04-0.12 from June to
  September and 0.48-0.56 in October and November, against 0.74-1.37 in January to
  March. Egypt is an autumn country in both networks, but the August south is much
  busier than this map shows, and every summer ratio in test.md rests on very few
  counted strokes. All months are used; a single-season grid would miss one end of
  the country or the other.
- **The years cannot be compared.** Counted strokes in the grid run from 3,261 in
  2011 and 3,798 in 2013 to 43,099 in 2021 and 40,804 in 2025, with 2024 down at
  7,995 between two busy years. That is the WWLLN network growing, changing and
  being scaled, not the weather: against FLASHMAP the yearly ratio runs from 0.10
  in 2024 to 1.03 in 2022. Ratios within the same years are used throughout; no
  year-on-year claim is made, and the period halves in test.md show the main ratios
  holding across the changes.
- **The desert is sparse, and the holes are real holes in the count.** Of the 9,060
  centre-inside cells, 1,285 (14 %) round to no counted strokes in 16 years and are
  left out of `wglc-grid.csv`, because the validator requires strokes above 0; 1,259 of
  them are Sahara desert cells as test.md defines them (16 % of the desert cells).
  Half the country's cells (4,633) hold under 10 counted strokes in 16 years, and
  the median cell holds 9.3. On quarter-degree cells in 2019-2025, WGLC has 149
  cells with no strokes where FLASHMAP has 1, so most of the black Sahara on the
  map is this network hearing almost nothing there, not proof that no storm ever
  crosses it. One bright desert square alone is mostly chance; the wide pattern is
  what repeats in the second network.
- **The border is simplified, and taken as drawn.** The repo outline is one ring of
  253 points, Natural Earth's: the Hala'ib triangle is in Egypt and Bir Tawil in
  Sudan in this drawing, which says nothing about who should govern them. Cells are
  kept whose centre is inside it; no cell was added by hand. Edge cells along the
  Libyan, Sudanese and Israeli borders and both coasts hold some strokes from
  outside, because a cell is about 10 by 11 km and the outline is simplified. The
  busiest cell in the country (centre 22.05 N, 36.75 E) is a south-eastern border
  and coast cell, so its strokes are shared with the Red Sea and Sudan in a way the
  grid cannot separate. If the border file changes, `wglc_grid.py` will pick the cells
  up by itself.
- **The counts are not whole strokes.** Every stroke the network heard counts as
  more than one after the authors' scaling-up. `wglc.py` rounds each cell and
  month to a whole number; `wglc_grid.py` shares source cells among the 0.1 degree cells
  they overlap and rounds at the end, which differs by 121 counted strokes against
  the unrounded total (336,461 in test.py against 336,340 in wglc-grid.csv). 
- **Position is a cell, not a strike.** Source cells are about 9 km and grid cells
  about 10 by 11 km. Nothing here can see a mast, a peak, a slope or the flooded
  Nile valley itself, which is far narrower than a cell, and nothing was tested
  about masts, towers or the ground itself. The minimum feature these cells can
  show is a delta, a coast, a mountain range or a valley strip tens of kilometres
  wide, and test.md reads its valley strip that way.
- **Cloud and ground are not separated.** WWLLN does not separate them. FLASHMAP, the second network, is ground strokes only.

Reproducibility: the WGLC file holds all 192 months of 2010-2025 with no negative
counts; `wglc.py` for 2025 alone writes 419,396 rows in the box, neighbours and sea
included. `wglc_grid.py` rebuilds wglc-grid.csv from the same file, `test.py` every figure in test.md and `second.py` every figure from the second
network. FLASHMAP's lat and lon are the south-west corners of its cells; `second.py`
reads them that way.

Licence: WGLC CC BY-SA 4.0 followed (the Zenodo record's licence field says CC BY 4.0,
its text and README say CC BY-SA 4.0; the stricter one is followed, as in
countries/VE, CY, ME, GR, AM, GE, AZ, LB, IL, AL, BA, HR and RS). FLASHMAP CC BY 4.0
in its record and file, CC BY-SA in its README. Elevation: Copernicus DEM GLO-90,
European Space Agency, free to use with attribution. Borders: Natural Earth, public
domain.
