# Bulgaria: does lightning prefer the Balkan Mountains, Rila and Pirin, or the Black Sea coast?

**Answer:** the mountains, strongly, and the coast only in autumn. The 305 cells of
mean elevation at least 700 m get 1.81 times the lower land pooled (range 1.57-2.12),
2.01 as a mean of yearly ratios, ahead in 16 of 16 years, and every band from 200 m up
beats the under-200 m land band by band (at least 1500 m cells 2.21 times, stepping
down 2.18, 2.03, 1.74, 1.16). The three named ranges separately, each at least 700 m
inside its own box fixed in advance, get 2.14 times the low land for the Balkan
Mountains (125 cells), 1.86 for Rila (34 cells) and 1.75 for Pirin (27 cells); pooled
together they get 1.74 times the under-700 m land and 1.58 times the rest of the
country, ahead in 16 of 16 years. But elevation-matched fake ranges do better (middle
1.65 against the rest), so the named ranges are not busier than other Bulgarian land
of the same height — the Rhodopes in the south, outside the pooled group, hold the
busiest cell. Height, not the name of the range, is the effect. The 22 Black Sea coast
cells are quiet over the year, 0.63 times the inland pooled (0.44-0.85), ahead in only
3 of 16 years, yet 1.97 times the inland from September to November; against the sea
beside them, in 20 paired cells, the land gets 1.20 times the sea. A second network
repeats the mountain and coast results; paired land against sea is weaker at
the coarser cells (1.12 and 1.03, on 7 pairs against 20).

**Method:** the 1,241 cells of the grid are grouped by their mean elevation
(`elevation.csv`, from the Copernicus DEM; see below), each band shown separately so a
pooled "mountains" figure cannot hide where an effect lives. The Balkan Mountains
(cells centred 42.55-43.45 N, 22.4-27.6 E, mean elevation at least 700 m), Rila
(41.95-42.35 N, 23.15-23.95 E, at least 700 m) and Pirin (41.55-41.95 N, 23.15-23.75 E,
at least 700 m) are tested separately and pooled, the pooled group being their union
and no other range; the boxes and the 700 m threshold were fixed in advance from the
map of the ranges, before any figures were looked at, and the boxes do not overlap.
Coast cells are land cells with a sea cell among their four neighbours, sea being cells
inside no country outline in the repo border file, fixed in advance; land against sea
is paired, each coast cell with the sea cell two cells east where that cell is sea and
no sea cell used twice, the eastward offset fixed in advance because this coast faces
east, and chance is swapping the land and sea labels inside the pairs. Each comparison
is pooled and as a mean of yearly ratios, because grouping can flip a result. No two
elevation bands overlap, so no stroke is counted twice. The ranges (95 %) come from
resampling whole years, and separately whole months, 2,000 times. Strokes arrive in
storms, so single strokes are not independent; with monthly data the year and the month
are the clusters that can be resampled. That is the monthly-data adaptation of
resampling whole storm days, and both ranges are shown. The data is a count per month
and cell of about 9 km, so masts cannot be tested; the minimum feature these cells can
show is a mountain range or a coastline. `test.py` does all of it. The numbers per km²
are about two and a half times too low (quality.md); the ratios do not depend on that.

| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |
|---|---|---|---|---|---|---|---|
| At least 1500 m | 34 | 1.56 | 372 | 0.71 | 2.21 | 1.77-2.85 | 1.80-2.71 |
| 1000 to 1500 m | 111 | 1.54 | 372 | 0.71 | 2.18 | 1.82-2.66 | 1.83-2.57 |
| 700 to 1000 m | 160 | 1.44 | 372 | 0.71 | 2.03 | 1.75-2.40 | 1.76-2.35 |
| 500 to 700 m | 110 | 1.23 | 372 | 0.71 | 1.74 | 1.56-1.97 | 1.55-1.94 |
| 200 to 500 m | 454 | 0.82 | 372 | 0.71 | 1.16 | 1.10-1.24 | 1.09-1.23 |
| **At least 700 m, pooled, against under 700 m** | 305 | 1.49 | 936 | 0.82 | 1.81 | 1.57-2.12 | 1.58-2.05 |
| At least 700 m, June to August | 305 | 1.00 | 936 | 0.49 | 2.05 | 1.82-2.40 | 1.76-2.43 |
| At least 700 m, September to November | 305 | 0.09 | 936 | 0.09 | 1.02 | 0.81-1.27 | 0.83-1.31 |
| At least 700 m, December to February | 305 | 0.01 | 936 | 0.01 | 1.26 | 0.75-1.83 | 0.80-1.82 |
| At least 700 m, March to May | 305 | 0.40 | 936 | 0.24 | 1.63 | 1.19-2.18 | 1.19-2.11 |
| Balkan Mountains (at least 700 m in its box) against the under-200 m land | 125 | 1.51 | 372 | 0.71 | 2.14 | 1.91-2.46 | 1.85-2.44 |
| Rila (at least 700 m in its box) against the under-200 m land | 34 | 1.31 | 372 | 0.71 | 1.86 | 1.44-2.42 | 1.50-2.30 |
| Pirin (at least 700 m in its box) against the under-200 m land | 27 | 1.23 | 372 | 0.71 | 1.75 | 1.33-2.32 | 1.43-2.17 |
| **Balkan, Rila and Pirin pooled, against under 700 m** | 186 | 1.44 | 936 | 0.82 | 1.74 | 1.55-1.99 | 1.53-1.98 |
| Balkan, Rila and Pirin pooled, against the rest of the country | 186 | 1.44 | 1055 | 0.91 | 1.58 | 1.44-1.76 | 1.43-1.74 |
| Pooled ranges, June to August | 186 | 0.98 | 1055 | 0.55 | 1.79 | 1.60-2.04 | 1.58-2.06 |
| Pooled ranges, September to November | 186 | 0.08 | 1055 | 0.09 | 0.90 | 0.80-1.02 | 0.78-1.04 |
| Pooled ranges, December to February | 186 | 0.00 | 1055 | 0.01 | 0.57 | 0.32-0.88 | 0.35-0.84 |
| Pooled ranges, March to May | 186 | 0.37 | 1055 | 0.26 | 1.40 | 1.13-1.69 | 1.14-1.65 |
| Black Sea coast cells against the inland | 22 | 0.62 | 1219 | 0.99 | 0.63 | 0.44-0.85 | 0.49-0.78 |
| Coast against the inland, June to August | 22 | 0.30 | 1219 | 0.62 | 0.49 | 0.33-0.67 | 0.35-0.63 |
| Coast against the inland, September to November | 22 | 0.17 | 1219 | 0.09 | 1.97 | 1.24-2.81 | 1.26-2.77 |
| Coast against the inland, December to February | 22 | 0.00 | 1219 | 0.01 | 0.54 | 0.27-0.95 | 0.24-0.97 |
| Coast against the inland, March to May | 22 | 0.14 | 1219 | 0.28 | 0.51 | 0.31-0.77 | 0.30-0.76 |

The high ground's lead is the strongest yet among the Balkan neighbours and it is a
summer lead. Pooled at least 700 m is 1.81, 2.01 as a mean of yearly ratios, ahead in
16 of 16 years and in both period halves (1.59 in 2010-2017, 2.05 in 2018-2025),
holding 664,699 counted strokes on 24.8 % of the area; north of 42.7 N it is 2.07
(85 high cells) and south of it 1.52 (220 high cells), where the comparison land is
itself high. Season by season the lead is largest in summer (2.05), when almost all of
Bulgaria's lightning falls, and near level in autumn (1.02); the winter figure (1.26)
rests on almost no strokes and its range is wide. That is the inland summer shape of
Serbia (high ground 1.30, summer 1.35) and of Greece's summer (1.74), stronger here
than either, and unlike North Macedonia, where the high ground is level (1.02) — the
same script family, a different country. Romania, across the Danube, is still dark, so
the quiet northern plain cannot yet be compared with its continuation.

The three ranges separately all lead, the Balkan Mountains most: 2.14 pooled, 2.41 as
a mean of yearly ratios, ahead in 16 of 16 years, both period halves 1.91 and 2.41,
holding 274,393 counted strokes on 10.1 % of the area. Rila is 1.86 pooled, 2.25 mean
of yearly, ahead in 15 of 16 years (halves 1.56 and 2.21); Pirin 1.75 pooled, 2.11
mean of yearly, ahead in 15 of 16 (halves 1.31 and 2.25). Pooled, the three are 1.58
against the rest of the country, 1.70 mean of yearly, ahead in 16 of 16 years, both
halves 1.45 and 1.71, holding 389,033 counted strokes on 15.0 % of the area; at parity
with the rest they would hold about 246,234. West of 25.0 E the pooled lead is 1.30
(168 cells, against a west that includes the high Rhodopes) and east of it 1.57 (only
18 cells, the eastern Balkan Mountains, against a low east). The pooled lead is a
summer and spring lead (1.79 and 1.40) and reverses in winter (0.57), the Greek
seasonal turn in a milder form.

The coast is the mirror image. Over the year it is quiet: 0.63 pooled, 0.55 mean of
yearly ratios, ahead in only 3 of 16 years, both period halves quiet (0.69 and 0.56),
north of 42.7 N 0.60 and south of it 0.71, holding 19,850 counted strokes on 1.8 % of
the area. At parity with the inland the coast cells would hold about 31,688 counted
strokes, and at Greece's winter coast ratio of 2.19 times the inland about 69,397,
against the 19,850 counted, so a year-round coastal lead of the Greek or Montenegrin
kind is ruled out, not merely unseen. What the coast has instead is an autumn lead:
1.97 times the inland from September to November, against 0.49 in summer, 0.51 in
spring and 0.54 in winter. Against the sea beside it the land still leads a little:
in 20 paired coast cells (of 22) the land gets 1.20 times the sea cell two cells east
pooled, 1.29 as a mean pair ratio, ahead in 16 of 20 pairs, and only 5 of 2,000
label swaps are as high; by season the paired ratio is 1.18 in summer, 1.01 in autumn,
1.52 in winter and 1.61 in spring. So in autumn the storms live over sea and coast
alike and fade inland, as in Croatia, Albania and Montenegro, while the rest of the
year the coast is simply the quiet edge of a mountain country.

**Compared with chance.** The pooled-range outline fits in 55 other places inside the
country outline; those get a middle figure of 1.15 against the rest of the country, a
95 % range of 0.94 to 1.49 and a maximum of 1.54, and none is as high as the real
pooled ranges' 1.58 — range and maximum reported separately. The Rila outline fits in
775 other places (middle 0.98, 95 % range 0.51 to 1.64, maximum 1.80, 138 as high as
the real 1.34 against the rest) and the Pirin outline in 816 (middle 0.98, range 0.50
to 1.62, maximum 1.82, 202 as high as the real 1.26): a small high outline moved onto
other high land does as well, which is the height effect again, not a Rila or Pirin
effect. The coast outline fits in 322 other places (middle 0.94, range 0.63 to 1.45,
maximum 1.54) and 314 of them are as high as the real coast's 0.63 — the coast strip
is quieter than almost any same-shaped strip of Bulgarian land. Same-size random sets
of cells under 700 m drawn as fake high grounds get a middle figure of 0.79 against
the rest, a 95 % range of 0.76 to 0.82 and a maximum of 0.84, and none of the 2,000
is as high as the real high ground's 1.81. Same-size sets matched band by band on the
pooled ranges' elevation bands, drawn as fake pooled ranges from all the land, get a
middle figure of 1.65, a range of 1.61 to 1.69 and a maximum of 1.72, and all 2,000
are as high as the real 1.58: land of the ranges' height elsewhere — the Rhodopes
above all, whose cell at 41.4 N, 24.9 E is the busiest in the country at 2.44 strokes
per km² a year, mean elevation 973 m — is busier than the three named ranges
themselves. Same-size sets from inland cells under 500 m drawn as fake coasts get a
middle figure of 0.77 against the inland, a range of 0.68 to 0.88 and a maximum of
0.97, and 1,998 of the 2,000 are as high as the real coast's 0.63.

**Second network.** FLASHMAP ground strokes on quarter-degree cells, 2019-2025,
lat/lon read as south-west cell corners, repeat the test on the same cells and years
(`second.py`). High cells (mean height at least 700 m, 52 cells) get 1.74 in FLASHMAP
against WGLC 2.03 all year and 1.94 against 2.34 in summer, near level in autumn in
both (0.88 against 1.02). The Balkan Mountains get 2.06 against WGLC 2.48, Rila 1.86
against 2.30 and Pirin 2.14 against 2.45, all against the under-200 m land; pooled,
the three ranges get 1.57 against WGLC 1.74 all year, 1.72 against 2.03 in summer and
0.53 against 0.51 in winter. The coast gets 0.61 against WGLC 0.51 all year, 0.37
against 0.35 in summer and 3.29 against 2.45 in autumn, the autumn lead stronger in
the second network. Paired land against sea on quarter-degree cells (7 pairs, the sea
cell one cell east) is 1.12 in FLASHMAP and 1.03 in WGLC, ahead in 6 of 7 pairs in
FLASHMAP. The two networks rank the 196 quarter-degree cells alike (rank correlation
0.98) and put the busiest cell in the same place in the south (centre 41.625 N,
24.125 E, in the Rhodopes); the west is busier than the east in both.

**What could mislead.**

- **Height and place are tangled.** The west and south are high and busy, the north
  and east are low and quiet, and the coast is low; the elevation-matched fake ranges,
  the fake high grounds, the moved outlines and the north/south and west/east splits
  are the controls for that, and they say height carries the effect and the west and
  south carry the rest. The Sofia basin shows as a dark hole in the map inside the
  bright west.
- **Winter is almost empty.** November to March holds about 2.5 % of the grid's strokes,
  so the winter ratios rest on very few counted strokes and their ranges are wide;
  they are shown, not leaned on. The coast's autumn lead rests on more, and the second
  network makes it stronger, not weaker.
- **Elevation is a cell mean, and the range boxes are boxes.** A cell of mean 700 m
  contains valleys and ridges, and a box edge cuts a range where the map does; nothing
  here can see a single peak, mast or slope. The pooled group deliberately excludes
  the Rhodopes, Sredna Gora and Vitosha, which is why the fake-range control matters.
- **Coast cells are part sea.** Their strokes are divided by the whole cell area, sea
  included, so the coast's quietness is, if anything, overstated per km² of land; the
  paired land-sea test, which compares whole cells with whole cells, is the control
  for that, and radio waves travelling better over water could add to the autumn lead
  but cannot explain why it reverses in summer, in two networks.

Elevation: Copernicus DEM GLO-90, European Space Agency, free to use with attribution,
https://spacedata.copernicus.eu/collections/copernicus-digital-elevation-model .
`elevation.csv` gives, for each grid cell, the share of sampled points that are land
and the mean, 90th percentile and highest elevation of those points from the DEM;
sampled points above sea level count as land. The highest sampled point is 2,894 m;
Musala, at 2,925 m, falls between samples. FLASHMAP:
https://zenodo.org/records/18925362 .
