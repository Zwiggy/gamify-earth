# North Macedonia: does lightning prefer the high ground, or the big lakes?

**Answer:** neither the high ground nor the lakes; the lakes are quiet. The 84 cells
of mean elevation at least 1000 m get 1.02 times the lower land pooled (range
0.93-1.10), 1.02 as a mean of yearly ratios, ahead in 9 of 16 years, and no band
from 500 m up stands clear of the under-500 m land (0.98 to 1.08 band by band).
Lakes Ohrid and Prespa are the quiet corner: Ohrid's 7 cells get 0.56 times the
rest of the country pooled (0.40-0.75), Prespa's 6 cells 0.63 (0.52-0.76), and
pooled together 0.59 (0.46-0.74), ahead in only 2 of 16 years. That matches Lake
Ohrid's Albanian shore cells in countries/AL (0.40 times the rest of Albania) and
Lake Sevan in Armenia, not the busy African lakes of countries/TZ. The busy ground
is the east: the busiest cell is at 41.6 N, 22.9 E. A second network repeats the
quiet lakes (0.69 against WGLC 0.71, on only 2 quarter-degree lake cells against
13 on the finer grid); at the coarser cells the high ground shows no lead in
either network (0.88 and 0.92).

**Method:** the 273 cells of the grid are grouped by their mean elevation
(`elevation.csv`, from the Copernicus DEM; see below), each band shown separately so a
pooled "mountains" figure cannot hide where an effect lives. Lake Ohrid cells (7, cell
centres 40.85-41.15 N and 20.65-20.85 E inside the outline, mean elevation 958 m) and
Lake Prespa cells (6, cell centres 40.85-41.05 N and 20.95-21.15 E inside the outline,
mean elevation 1,125 m) are compared with the rest of the country, each separately and
pooled. Both questions, and both lake rectangles, were picked before any figures were
looked at: the high ground against the low land, and the two big lakes against the rest,
as the big African lakes are tested in countries/TZ and Lake Sevan in countries/AM.
Each comparison is pooled and as a mean of yearly ratios, because grouping can flip a
result. No two bands overlap, so no stroke is counted twice. The ranges (95 %) come
from resampling whole years, and separately whole months, 2,000 times. Strokes arrive
in storms, so single strokes are not independent; with monthly data the year and the
month are the clusters that can be resampled. That is the monthly-data adaptation of
resampling whole storm days, and both ranges are shown. The data is a count per month
and cell of about 9 km, so masts cannot be tested; the minimum feature these cells can
show is a mountain range or a large lake. North Macedonia is landlocked, so there is
no coast or land-sea test here. `test.py` does all of it. The numbers per km² are
about two and a third times too low (quality.md); the ratios do not depend on that.

| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |
|---|---|---|---|---|---|---|---|
| At least 1500 m | 22 | 1.16 | 56 | 1.19 | 0.98 | 0.83-1.13 | 0.86-1.13 |
| 1000 to 1500 m | 62 | 1.28 | 56 | 1.19 | 1.08 | 0.95-1.22 | 0.96-1.21 |
| 700 to 1000 m | 77 | 1.25 | 56 | 1.19 | 1.05 | 0.95-1.17 | 0.95-1.17 |
| 500 to 700 m | 56 | 1.24 | 56 | 1.19 | 1.04 | 0.99-1.11 | 0.97-1.11 |
| **At least 1000 m, pooled, against under 1000 m** | 84 | 1.25 | 189 | 1.23 | 1.02 | 0.93-1.10 | 0.95-1.09 |
| At least 1000 m, June to August | 84 | 0.85 | 189 | 0.84 | 1.01 | 0.93-1.09 | 0.93-1.09 |
| At least 1000 m, September to November | 84 | 0.11 | 189 | 0.09 | 1.25 | 0.89-1.76 | 0.93-1.68 |
| At least 1000 m, December to February | 84 | 0.01 | 189 | 0.01 | 0.90 | 0.61-1.37 | 0.58-1.40 |
| At least 1000 m, March to May | 84 | 0.27 | 189 | 0.28 | 0.97 | 0.81-1.10 | 0.80-1.10 |
| Lake Ohrid cells against the rest of the country | 7 | 0.70 | 266 | 1.25 | 0.56 | 0.40-0.75 | 0.43-0.70 |
| Lake Prespa cells against the rest of the country | 6 | 0.78 | 267 | 1.24 | 0.63 | 0.52-0.76 | 0.52-0.75 |
| Both lakes pooled against the rest of the country | 13 | 0.74 | 260 | 1.26 | 0.59 | 0.46-0.74 | 0.49-0.70 |
| Both lakes against the rest, June to August | 13 | 0.46 | 260 | 0.86 | 0.53 | 0.41-0.65 | 0.42-0.67 |
| Both lakes against the rest, September to November | 13 | 0.11 | 260 | 0.10 | 1.17 | 0.64-1.78 | 0.67-1.82 |
| Both lakes against the rest, December to February | 13 | 0.02 | 260 | 0.01 | 1.45 | 0.71-2.51 | 0.68-2.68 |
| Both lakes against the rest, March to May | 13 | 0.15 | 260 | 0.29 | 0.52 | 0.36-0.66 | 0.35-0.64 |

The high ground is a plain null, and not for lack of data. Pooled at least 1000 m is
1.02, 1.02 as a mean of yearly ratios, ahead in 9 of 16 years and near level in both
period halves (0.99 in 2010-2017, 1.04 in 2018-2025), holding 155,311 counted strokes
on 30.8 % of the area. At Serbia's at-least-700 m line the figure is 1.03, against
Serbia's 1.30; an Azerbaijan-sized high-ground lead (2.87 times the lower land) would
have put about 438,000 counted strokes on the high cells, against the 155,311 counted,
and even a Serbia-sized 1.30 lead would have put about 198,000 there, so a large
mountain effect is ruled out and a small one is measured. Season by season the pooled
lead is level in summer (1.01), when most of the lightning falls, and the autumn figure
(1.25) rests on few strokes with a wide range. Geographically the null is a western
null: 0.94 west of 21.7 E (60 high cells) against 1.36 in the east (24 high cells),
where the busiest cell in the country sits (41.6 N, 22.9 E, mean elevation 1,232 m).
That east-west split, not height alone, is where the pattern lives, and it is the
opposite of Albania next door, where the high cells trail (0.69 pooled) because the
autumn storms come off the sea and fade inland; landlocked North Macedonia has no such
season, and its high cells are level year-round.

The lakes are quiet in the season that matters. Ohrid's cells hold 7,308 counted
strokes on 2.6 % of the area and Prespa's 6,981 on 2.2 %; pooled, the lakes get 0.59
times the rest of the country (0.57 as a mean of yearly ratios, ahead in 2 of 16
years, both period halves 0.58 and 0.59), and 0.53 in June to August and 0.52 in
March to May, when almost all the lightning falls. The autumn and winter figures
(1.17 and 1.45) rest on almost no strokes and their ranges are wide. A Tanzania-sized
lake lead (about twice the land around it) would have put about 49,000 counted strokes
on the lake cells, against the 14,289 counted, so the quiet is measured, not missing.
Ohrid is quiet from both shores: 0.56 here, 0.40 for its Albanian shore cells.

**Compared with chance.** The Lake Ohrid outline fits in 197 other places inside the
country outline; those get a middle figure of 0.99 against the rest, a 95 % range of
0.62 to 1.38 and a maximum of 1.47, and all 197 are as high as the real lake's 0.56:
it sits below everywhere its own outline lands by chance. The Lake Prespa outline fits
in 216 other places (middle 0.99, 95 % range 0.64 to 1.38, maximum 1.59), and 211 of
the 216 are as high as the real lake's 0.63. The two lakes pooled fit in 165 other
places (middle 0.99, 95 % range 0.69 to 1.31, maximum 1.38), all 165 as high as the
real 0.59. Same-size random sets drawn from the non-lake land, matched band by band
on the lake cells' elevation bands, drawn as fake lakes get a middle figure of 1.05, a
95 % range of 0.89 to 1.22 and a maximum of 1.39, and all 2,000 fake lakes are as high
as the real lakes: land of the lakes' height elsewhere is busier than the lakes
themselves. Same-size random sets of cells under 1000 m drawn as fake high grounds get
a middle figure of 0.99, a 95 % range of 0.94 to 1.05 and a maximum of 1.08, and 305
of the 2,000 are as high as the real high ground's 1.02, which is what a null looks
like. Range and maximum are reported separately throughout.

**Second network.** FLASHMAP ground strokes on quarter-degree cells, 2019-2025,
lat/lon read as south-west cell corners, repeat the test on the same cells and years
(`second.py`); the lake rectangles are widened to the nearest quarter-degree centres,
which leaves only 2 lake cells at that size, and that is stated rather than hidden.
High cells (mean height at least 1000 m, 13 cells) get 0.88 in FLASHMAP against WGLC
0.92 all year and 0.86 against 0.90 in summer; the lakes pooled get 0.69 against WGLC
0.71 all year and 0.63 against 0.62 in summer, with the same seasonal shape. The two
networks rank the 42 quarter-degree cells alike (rank correlation 0.97) and put the
busiest cell in the same place in the east.

**What could mislead.**

- **Height and place are tangled.** The high cells are mostly in the west, the busy
  ground is in the east, and the lakes sit in the south-west; the west/east split, the
  elevation-matched fake lakes and the fake high grounds are the controls for that,
  and they say the lakes are quiet for their height and the high ground is level.
- **The lake cells are shore cells.** Only each lake's North Macedonian shore and
  water cells are inside the outline, and each holds shore land and hillside as well
  as water; Ohrid's cells average 958 m and Prespa's 1,125 m, well above the lake
  surfaces, so the lake comparison mixes the water with height and with the quiet
  south-west, and is read that way above. The fake lakes matched on elevation are the
  control for the pooled figure.
- **Winter is almost empty.** October to March holds about 4 % of the grid's strokes,
  so the winter and autumn ratios rest on very few counted strokes and their ranges
  are wide; they are shown, not leaned on.
- **Elevation is a cell mean.** A cell of mean 1000 m contains valleys and ridges;
  the busiest cell (41.6 N, 22.9 E, in the east) has mean elevation 1,232 m. Nothing
  here can see a single peak, mast or slope.

Elevation: Copernicus DEM GLO-90, European Space Agency, free to use with attribution,
https://spacedata.copernicus.eu/collections/copernicus-digital-elevation-model .
`elevation.csv` gives, for each grid cell, the share of sampled points that are land
and the mean, 90th percentile and highest elevation of those points from the DEM;
sampled points above sea level count as land, so the lake surfaces count too and every
cell's sampled points are above sea level. The highest sampled point is 2,656 m;
Mount Korab, at 2,764 m on the Albanian border, falls between samples. FLASHMAP:
https://zenodo.org/records/18925362 .
