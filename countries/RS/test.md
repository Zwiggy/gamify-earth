# Serbia: does lightning prefer the southern mountains or the northern Danube plain?

**Answer:** the high ground, modestly; the south, only because it is high. The 185
cells of mean elevation at least 700 m get 1.30 times the lower land pooled (range
1.14-1.46), 1.27 as a mean of yearly ratios, ahead in 12 of 16 years, and every band
from 200 m up beats the under-200 m plain band by band (at least 1000 m cells 1.49
times, stepping down 1.41, 1.31, 1.20). The mountainous south (228 cells centred
south of 43.5 N) gets 1.28 times the northern Danube plain pooled (1.07-1.53), ahead
in 13 of 16 years — but against the rest of the country it is only 1.07, and
elevation-matched fake souths drawn from all the land do better (middle 1.23), so the
south is not busier than other Serbian land of the same height. The busy ground is the
west: the busiest cell is at 44.3 N, 19.1 E. A second network repeats the high-ground
result on the same cells and years (1.20, range 1.05-1.36). For the south it leans the
same way but does not settle it (1.19, range 0.91-1.57).

**Method:** the 878 cells of the grid are grouped by their mean elevation
(`elevation.csv`, from the Copernicus DEM; see below), each band shown separately so a
pooled "mountains" figure cannot hide where an effect lives. The mountainous south
(228 cells centred south of 43.5 N, mean elevation 796 m) is compared with the
northern Danube plain (303 cells centred at or north of 44.5 N with mean elevation
under 200 m, mean 97 m) and with the rest of the country. Both questions, and both
latitude lines, were picked before any figures were looked at: the high ground against
the low land, and the mountainous south against the Danube plain, the country's two
geographic halves. Each comparison is pooled and as a mean of yearly ratios, because
grouping can flip a result. No two bands overlap, so no stroke is counted twice. The
ranges (95 %) come from resampling whole years, and separately whole months, 2,000
times. Strokes arrive in storms, so single strokes are not independent; with monthly
data the year and the month are the clusters that can be resampled. That is the
monthly-data adaptation of resampling whole storm days, and both ranges are shown. The
data is a count per month and cell of about 9 km, so masts cannot be tested; the
minimum feature these cells can show is a mountain range or a plain. Serbia is
landlocked, so there is no coast or land-sea test here. `test.py` does all of it. The
numbers per km² are about two and a half times too low (quality.md); the ratios do not
depend on that.

| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |
|---|---|---|---|---|---|---|---|
| At least 1000 m | 80 | 1.67 | 352 | 1.12 | 1.49 | 1.25-1.79 | 1.28-1.74 |
| 700 to 1000 m | 105 | 1.58 | 352 | 1.12 | 1.41 | 1.16-1.70 | 1.23-1.64 |
| 500 to 700 m | 116 | 1.47 | 352 | 1.12 | 1.31 | 1.12-1.52 | 1.15-1.50 |
| 200 to 500 m | 225 | 1.34 | 352 | 1.12 | 1.20 | 1.06-1.35 | 1.07-1.35 |
| **At least 700 m, pooled, against under 700 m** | 185 | 1.62 | 693 | 1.25 | 1.30 | 1.14-1.46 | 1.17-1.43 |
| At least 700 m, June to August | 185 | 1.20 | 693 | 0.89 | 1.35 | 1.20-1.56 | 1.19-1.53 |
| At least 700 m, September to November | 185 | 0.09 | 693 | 0.08 | 1.09 | 0.86-1.37 | 0.87-1.37 |
| At least 700 m, December to February | 185 | 0.01 | 693 | 0.00 | 2.40 | 0.82-3.23 | 0.80-3.22 |
| At least 700 m, March to May | 185 | 0.33 | 693 | 0.28 | 1.17 | 0.90-1.39 | 0.91-1.39 |
| Mountainous south (south of 43.5 N) against the Danube plain | 228 | 1.40 | 303 | 1.09 | 1.28 | 1.07-1.53 | 1.10-1.49 |
| South against the plain, June to August | 228 | 1.01 | 303 | 0.76 | 1.32 | 1.09-1.63 | 1.10-1.60 |
| South against the plain, September to November | 228 | 0.08 | 303 | 0.08 | 0.92 | 0.63-1.27 | 0.65-1.30 |
| South against the plain, December to February | 228 | 0.00 | 303 | 0.00 | 1.66 | 0.45-3.66 | 0.45-3.64 |
| South against the plain, March to May | 228 | 0.30 | 303 | 0.24 | 1.26 | 0.88-1.68 | 0.89-1.69 |
| Mountainous south against the rest of the country | 228 | 1.40 | 650 | 1.30 | 1.07 | 0.96-1.19 | 0.97-1.18 |

The high ground's lead is real but modest, and it is a summer lead. Pooled at least
700 m is 1.30, 1.27 as a mean of yearly ratios, ahead in 12 of 16 years and in both
period halves (1.32 in 2010-2017, 1.28 in 2018-2025), holding 431,320 counted strokes
on 21.4 % of the area. An Azerbaijan-sized high-ground lead (2.87 times the lower
land) would have put about 955,000 counted strokes on the high cells, against the
431,320 counted, so a large mountain effect is ruled out and a small one is measured.
Season by season the pooled lead is largest in summer (1.35), when almost all of
Serbia's lightning falls, and near level in autumn (1.09); the winter figure (2.40)
rests on almost no strokes and its range is wide. That is the inland summer shape of
Bosnia and Herzegovina and Croatia's northern high ground, not the autumn-winter coast
turn of Montenegro, Albania and Greece. Geographically the lead holds in both halves:
1.44 north of 44.0 N (only 11 high cells there) and 1.23 south of it.

The south against the plain is the same effect wearing a map. The southern cells hold
459,710 counted strokes on 26.5 % of the area and the plain 460,438 on 33.9 %, so the
south's 1.28 pooled lead (1.35 mean of yearly, ahead 13 of 16 years, both period
halves 1.34 and 1.24) is a density lead, not a count lead. It is western: 1.51 west
of 21.0 E against 1.03 in the east, where the plain comparison cells are few (37).
Against the rest of the country the south is only 1.07 pooled (0.96-1.19), 1.10 as a
mean of yearly ratios, ahead in 11 of 16 years. A twofold south-over-plain lead would
have put about 720,000 counted strokes in the south, against the 459,710 counted, so
the measured lead is well below that.

**Compared with chance.** The southern outline fits nowhere else inside the country
outline, so the moved-outline control cannot be run here; that is stated rather than
forced. The fake controls carry the chance test instead. Same-size random sets drawn
from all the land, matched band by band on the southern cells' elevation bands (the
north has too few high cells to draw them from there alone: 54 cells of at least 700 m
at or north of 43.5 N against the south's 131), drawn as fake souths get a middle
figure of 1.23 against the rest of the country, a 95 % range of 1.19 to 1.26 and a
maximum of 1.29, and all 2,000 fake souths are as high as the real south's 1.07. Land
of the south's height elsewhere in Serbia — the western mountains above all — is
busier than the south itself; height, not southernness, is the effect. Same-size
random sets of cells under 700 m drawn as fake high grounds get a middle figure of
0.93, a 95 % range of 0.89 to 0.96 and a maximum of 0.99, and none of the 2,000 fake
high grounds is as high as the real high ground's 1.30. Range and maximum are reported
separately throughout.

**Second network.** FLASHMAP ground strokes on quarter-degree cells, 2019-2025,
lat/lon read as south-west cell corners, repeat the test on the same cells and years
(`second.py`). High cells (mean height at least 700 m, 29 cells) get 1.20 in FLASHMAP
against WGLC 1.30 all year, 1.26 against 1.40 in summer, with the same seasonal shape;
the mountainous south against the Danube plain gets 1.19 against WGLC 1.27 all year
and 1.26 against 1.34 in summer. The two networks rank the 145 quarter-degree cells
alike (rank correlation 0.97) and put the busiest cell in the same place in the west.

**What could mislead.**

- **Height and place are tangled.** The south is high, the plain is low and northern,
  and the west is busier than the east in both networks; the elevation-matched fake
  souths, the fake high grounds and the west/east split are the controls for that, and
  they say height carries the effect and the west carries the rest.
- **Winter is almost empty.** October to March holds about 1 % of the grid's strokes,
  so the winter ratios rest on very few counted strokes and their ranges are wide;
  they are shown, not leaned on.
- **Elevation is a cell mean.** A cell of mean 700 m contains valleys and ridges; the
  busiest cell (44.3 N, 19.1 E, in the west) has mean elevation 364 m. Nothing here
  can see a single peak, mast or slope.

Elevation: Copernicus DEM GLO-90, European Space Agency, free to use with attribution,
https://spacedata.copernicus.eu/collections/copernicus-digital-elevation-model .
`elevation.csv` gives, for each grid cell, the share of sampled points that are land
and the mean, 90th percentile and highest elevation of those points from the DEM;
sampled points above sea level count as land. The highest sampled point is 2,080 m;
Midžor, at 2,169 m, falls between samples. FLASHMAP:
https://zenodo.org/records/18925362 .
