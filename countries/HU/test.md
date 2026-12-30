# Hungary: does lightning prefer the Bükk and Mátra high ground, Lake Balaton, or the Danube and Tisza plains?

**Answer:** the northern ranges, strongly; the plains a little; and Lake Balaton not
at all. The 53 cells of mean elevation at least 300 m get 1.25 times the lower land
pooled (range 1.16-1.34), 1.26 as a mean of yearly ratios, ahead in 13 of 16 years,
and the bands step down with height (at least 500 m cells 1.56 times the under-150 m
land, then 1.42, 1.18, 1.07 and 1.01). The Bükk (9 cells at least 300 m in its box)
gets 1.83 times the low land and the Mátra (7 cells) 1.43; pooled they get 1.64 times
the under-300 m land and 1.63 times the rest of the country, ahead in 12 of 16 years,
and elevation-matched fake ranges do worse (middle 1.32), so these two ranges are
busier than other Hungarian land of the same height — the busiest quarter-degree cell
in both networks is in the Bükk. Lake Balaton's 30 shore-and-water cells get 0.93
times the rest of the country pooled (0.76-1.13), 0.95 as a mean of yearly ratios,
ahead in only 6 of 16 years, level in summer (1.00) and quiet in spring (0.63): no
clear lake effect either way, and nothing like the quiet lakes of North Macedonia
(0.59). The Danube and Tisza plains pooled get 1.21 times the other under-150 m land,
ahead in 14 of 16 years, but split they differ: the Danube plain 1.17, the Tisza
plain 1.01, and 1.10 against each other. A second network repeats the
high-ground, range and pooled-plains results on the same cells and years, and
Balaton shows no lead in either network (0.80 against 0.67, on only 2
quarter-degree cells); the Danube-against-Tisza split does not repeat, level in
both networks at the coarser cells (0.99 and 1.00).

**Method:** the 1,108 cells of the grid are grouped by their mean elevation
(`elevation.csv`, from the Copernicus DEM; see below), each band shown separately so a
pooled "mountains" figure cannot hide where an effect lives. Hungary is a low country
— its highest peak, Kékes in the Mátra, is 1,014 m and only 4 cells average at least
500 m — so the bands are Hungary's own: at least 500 m, 400-500, 300-400, 200-300 and
150-200 m against the under-150 m land, pooled at least 300 m against under 300 m.
The Bükk (cells centred 47.95-48.15 N, 20.35-20.75 E, mean elevation at least 300 m)
and the Mátra (47.75-47.95 N, 19.65-20.15 E, at least 300 m) are tested separately and
pooled. Lake Balaton is tested by two rectangles fixed in advance following the lake's
axis, the western basin (centres 46.65-46.85 N, 17.25-17.75 E, 18 cells) and the
eastern basin (46.85-47.05 N, 17.85-18.15 E, 12 cells), shore and water cells
together, as the big lakes are tested in North Macedonia, Albania, Armenia and
Tanzania. The Danube plain (mean elevation under 150 m, centres 18.3-20.3 E and at or
south of 47.3 N, 231 cells) and the Tisza plain (under 150 m, centres at or east of
20.3 E and at or south of 48.0 N, 256 cells) are tested separately, pooled, against
each other and against the other under-150 m land. All boxes, the 300 m and 150 m
thresholds and the 20.3 E split were fixed in advance from the map of the ranges, the
lake and the two river plains, before any figures were looked at; the Bükk and Mátra
boxes do not overlap, the two Balaton rectangles do not overlap and the two plains do
not overlap. Hungary is landlocked, so there is no coast or land-sea test here. Each
comparison is pooled and as a mean of yearly ratios, because grouping can flip a
result. No two elevation bands overlap, so no stroke is counted twice within any
grouping. The ranges (95 %) come from resampling whole years, and separately whole
months, 2,000 times. Strokes arrive in storms, so single strokes are not independent;
with monthly data the year and the month are the clusters that can be resampled. That
is the monthly-data adaptation of resampling whole storm days, and both ranges are
shown. The data is a count per month and cell of about 9 km, so masts cannot be
tested; the minimum feature these cells can show is a mountain range, a large lake or
a plain. `test.py` does all of it. The numbers per km² are about three times too low
(quality.md); the ratios do not depend on that.

| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |
|---|---|---|---|---|---|---|---|
| At least 500 m | 4 | 0.90 | 706 | 0.58 | 1.56 | 1.25-1.88 | 1.28-1.85 |
| 400 to 500 m | 13 | 0.82 | 706 | 0.58 | 1.42 | 1.25-1.57 | 1.17-1.69 |
| 300 to 400 m | 36 | 0.68 | 706 | 0.58 | 1.18 | 1.12-1.25 | 1.04-1.32 |
| 200 to 300 m | 156 | 0.62 | 706 | 0.58 | 1.07 | 1.02-1.13 | 0.97-1.19 |
| 150 to 200 m | 193 | 0.58 | 706 | 0.58 | 1.01 | 0.91-1.10 | 0.91-1.11 |
| **At least 300 m, pooled, against under 300 m** | 53 | 0.73 | 1055 | 0.58 | 1.25 | 1.16-1.34 | 1.11-1.40 |
| At least 300 m, June to August | 53 | 0.55 | 1055 | 0.42 | 1.31 | 1.18-1.44 | 1.13-1.49 |
| At least 300 m, September to November | 53 | 0.05 | 1055 | 0.05 | 0.99 | 0.77-1.24 | 0.75-1.30 |
| At least 300 m, December to February | 53 | 0.00 | 1055 | 0.00 | 0.29 | 0.11-0.81 | 0.13-1.93 |
| At least 300 m, March to May | 53 | 0.13 | 1055 | 0.11 | 1.16 | 0.84-1.49 | 0.85-1.48 |
| Bükk (at least 300 m in its box) against the under-150 m land | 9 | 1.05 | 706 | 0.58 | 1.83 | 1.48-2.15 | 1.43-2.28 |
| Mátra (at least 300 m in its box) against the under-150 m land | 7 | 0.82 | 706 | 0.58 | 1.43 | 1.23-1.64 | 1.12-1.78 |
| **Bükk and Mátra pooled, against under 300 m** | 16 | 0.95 | 1055 | 0.58 | 1.64 | 1.42-1.84 | 1.30-1.97 |
| Pooled ranges, against the rest of the country | 16 | 0.95 | 1092 | 0.58 | 1.63 | 1.42-1.84 | 1.31-1.97 |
| Pooled ranges, June to August | 16 | 0.71 | 1092 | 0.43 | 1.68 | 1.33-2.03 | 1.29-2.09 |
| Pooled ranges, September to November | 16 | 0.05 | 1092 | 0.05 | 1.08 | 0.54-1.78 | 0.51-1.82 |
| Pooled ranges, December to February | 16 | 0.00 | 1092 | 0.00 | 0.02 | 0.00-0.06 | 0.00-0.06 |
| Pooled ranges, March to May | 16 | 0.19 | 1092 | 0.11 | 1.72 | 0.90-2.52 | 0.88-2.59 |
| Pooled ranges against the pooled plains | 16 | 0.95 | 487 | 0.61 | 1.57 | 1.34-1.76 | 1.24-1.91 |
| Lake Balaton cells against the rest of the country | 30 | 0.55 | 1078 | 0.59 | 0.93 | 0.76-1.13 | 0.76-1.08 |
| Balaton western basin against the rest of the country | 18 | 0.54 | 1090 | 0.59 | 0.91 | 0.74-1.15 | 0.74-1.12 |
| Balaton eastern basin against the rest of the country | 12 | 0.56 | 1096 | 0.59 | 0.95 | 0.73-1.16 | 0.72-1.20 |
| Lake Balaton against the rest, June to August | 30 | 0.43 | 1078 | 0.43 | 1.00 | 0.86-1.15 | 0.84-1.15 |
| Lake Balaton against the rest, September to November | 30 | 0.04 | 1078 | 0.05 | 0.95 | 0.28-1.79 | 0.28-1.81 |
| Lake Balaton against the rest, December to February | 30 | 0.00 | 1078 | 0.00 | 0.91 | 0.00-1.57 | 0.15-1.56 |
| Lake Balaton against the rest, March to May | 30 | 0.07 | 1078 | 0.11 | 0.63 | 0.34-1.05 | 0.33-1.10 |
| Danube plain against the other under-150 m land | 231 | 0.64 | 475 | 0.54 | 1.17 | 1.03-1.35 | 1.02-1.34 |
| Tisza plain against the other under-150 m land | 256 | 0.58 | 450 | 0.57 | 1.01 | 0.86-1.16 | 0.88-1.16 |
| **Danube and Tisza plains pooled, against the other under-150 m land** | 487 | 0.61 | 219 | 0.50 | 1.21 | 1.14-1.30 | 1.10-1.33 |
| Pooled plains against the rest of the country | 487 | 0.61 | 621 | 0.57 | 1.06 | 1.00-1.13 | 0.95-1.17 |
| Danube plain against the Tisza plain | 231 | 0.64 | 256 | 0.58 | 1.10 | 0.93-1.32 | 0.93-1.30 |
| Pooled plains against the other low land, June to August | 487 | 0.44 | 219 | 0.37 | 1.18 | 1.10-1.26 | 1.04-1.33 |
| Danube plain against the Tisza plain, June to August | 231 | 0.47 | 256 | 0.40 | 1.17 | 0.99-1.43 | 0.96-1.44 |
| Pooled plains against the other low land, September to November | 487 | 0.05 | 219 | 0.04 | 1.33 | 0.90-1.87 | 0.89-1.94 |
| Danube plain against the Tisza plain, September to November | 231 | 0.05 | 256 | 0.06 | 0.86 | 0.42-1.79 | 0.46-1.69 |
| Pooled plains against the other low land, December to February | 487 | 0.00 | 219 | 0.00 | 3.07 | 0.18-5.46 | 0.19-5.53 |
| Danube plain against the Tisza plain, December to February | 231 | 0.00 | 256 | 0.00 | 4.27 | 0.84-4.56 | 0.83-4.68 |
| Pooled plains against the other low land, March to May | 487 | 0.12 | 219 | 0.09 | 1.25 | 0.99-1.56 | 1.03-1.53 |
| Danube plain against the Tisza plain, March to May | 231 | 0.11 | 256 | 0.12 | 0.94 | 0.70-1.26 | 0.70-1.32 |

The high ground's lead is a summer lead, and it is eastern. Pooled at least 300 m is
1.25, 1.26 as a mean of yearly ratios, ahead in 13 of 16 years and in both period
halves (1.22 in 2010-2017, 1.28 in 2018-2025), holding 51,466 counted strokes on
4.7 % of the area; east of 19.5 E it is 1.47 (27 high cells) and west of it 1.02
(26 high cells, the Bakony, Vértes, Pilis and Kőszeg hills), so the pooled figure is
the north-eastern ranges carrying the western hills. Season by season the lead is
largest in summer (1.31), when almost all of Hungary's lightning falls, smaller in
spring (1.16), level in autumn (0.99) and below level in winter (0.29), which rests
on almost no strokes. That is the inland summer shape of Romania (high ground 1.45,
summer 1.62) and Bulgaria (1.81, summer 2.05) at Hungary's lower heights, and unlike
North Macedonia, where the high ground is level (1.02) — the same script family, a
different country. At parity with the lower land the high cells would hold about
41,086 counted strokes, at Romania's high-ground ratio of 1.45 times the lower land
about 59,575 and at Bulgaria's 1.81 about 74,366, against the 51,466 counted, so a
Bulgarian-sized lead is ruled out and a smaller one is measured. Slovakia, Austria,
Ukraine, Croatia and Serbia across the borders are still dark, so the busy north-east
and the dark north-west cannot yet be compared with their continuations; Romania,
across the eastern border, is lit and its Western Carpathians are busy too.

The two named ranges are not one effect either. The Bükk gets 1.83 pooled, 1.63 as a
mean of yearly ratios, ahead in 12 of 16 years, both period halves 1.53 and 2.07,
holding 12,549 counted strokes on 0.8 % of the area, mean elevation 435 m. The Mátra
gets 1.43 pooled, 1.39 mean of yearly, ahead in 12 of 16 years (halves 1.38 and
1.47), mean elevation 406 m. Pooled, the two are 1.63 against the rest of the country,
1.50 mean of yearly, ahead in 12 of 16 years, both halves 1.42 and 1.80, and 1.57
against the pooled plains; the pooled lead is a summer and spring lead (1.68 and
1.72), level in autumn (1.08) and near zero in winter (0.02, almost no strokes). The
map shows the same thing: the Bükk and Mátra are the bright patch in the north, the
Mecsek hills in the south hold the busiest single cell (46.1 N, 18.5 E, 1.18 strokes
per km² a year, mean elevation 233 m), and the north-western lowland around Győr is
the darkest ground in the country.

Lake Balaton is level. Its 30 cells get 0.93 pooled, 0.95 mean of yearly, ahead in
6 of 16 years, both period halves 1.00 and 0.86, holding 22,194 counted strokes on
2.7 % of the area; the western basin gets 0.91 and the eastern 0.95, so neither end
of the lake stands out. Season by season it is level in summer (1.00) and autumn
(0.95, wide range), quiet in spring (0.63) and level in winter (0.91) on almost no
strokes. At parity with the rest the Balaton cells would hold about 23,975 counted
strokes and at North Macedonia's pooled-lakes ratio of 0.59 times the rest about
14,145, against the 22,194 counted, so a Macedonian-style quiet lake is ruled out,
not merely unseen; what is left is a small, unclear dip that the second network's
two quarter-degree lake cells put lower (below). A lake that drew storms the way the
busy African lakes of countries/TZ do would not look like this either.

The plains split the low land, and the Danube side carries it. Pooled, the Danube and
Tisza plains get 1.21 against the other under-150 m land, 1.21 mean of yearly, ahead
in 14 of 16 years, both halves 1.23 and 1.19, holding 399,751 counted strokes on
44.1 % of the area, and 1.06 against the rest of the country; at parity with the
other low land they would hold about 330,622 counted strokes. The lead holds north
of 47.0 N (1.14) and south of it (1.10), and in every season with strokes to speak of
(summer 1.18, autumn 1.33, spring 1.25; winter 3.07 rests on almost none). Split,
the Danube plain gets 1.17 against the other low land, ahead in 10 of 16 years, both
halves 1.15 and 1.19, while the Tisza plain gets 1.01, ahead in 10 of 16 years,
halves 1.05 and 0.99; against each other the Danube plain gets 1.10 pooled, 1.11
mean of yearly, ahead in 8 of 16 years, a summer lead (1.17) that reverses in autumn
(0.86). So the busy lowland is the Danube side and the south, and the other low land
they are compared with is mostly the dark north-west — the plain lead and the
north-west's quietness are the same map read from two ends, and the moved outlines
and fake plains below are the controls for that.

**Compared with chance.** The pooled Bükk-and-Mátra outline fits in 756 other places
inside the country outline; those get a middle figure of 0.94 against the rest of the
country, a 95 % range of 0.65 to 1.56 and a maximum of 1.64, and 2 are as high as the
real pooled ranges' 1.63 — range and maximum reported separately. The Bükk outline
fits in 912 other places (middle 0.94, 95 % range 0.58 to 1.61, maximum 1.87, 3 as
high as the real 1.80 against the rest) and the Mátra outline in 928 (middle 0.95,
range 0.58 to 1.65, maximum 1.86, 79 as high as the real 1.40): a range-shaped patch
moved onto the Bükk does well and one moved almost anywhere else does not. The
Balaton outline fits in 700 other places (middle 0.93, 95 % range 0.67 to 1.57,
maximum 1.66) and 376 of them are as high as the real Balaton's 0.93 — the lake sits
in the middle of what same-shaped patches of Hungarian land do. The Danube plain
outline fits in 123 other places (middle 0.94, range 0.82 to 1.05, maximum 1.06) and
none is as high as the real 1.11 against the rest; the Tisza plain outline fits in
55 (middle 1.02, range 0.92 to 1.04, maximum 1.05) and 49 are as high as the real
0.98; the pooled-plain outline fits in 17 other places (middle 1.02, range 0.98 to
1.05, maximum 1.05) and none is as high as the real 1.06. Same-size random sets of
cells under 300 m drawn as fake high grounds get a middle figure of 0.99 against the
rest, a 95 % range of 0.92 to 1.07 and a maximum of 1.11, and none of the 2,000 is
as high as the real high ground's 1.25. Same-size sets matched band by band on the
pooled ranges' elevation bands, drawn as fake pooled ranges from all the land (the
pooled cells hold most of Hungary's highest cells, so a matched set cannot be drawn
from outside them alone), get a middle figure of 1.32, a range of 1.19 to 1.46 and a
maximum of 1.60, and none of the 2,000 is as high as the real 1.63: land of the
Bükk and Mátra's height elsewhere is busy, but not as busy as the two ranges
themselves. Same-size elevation-matched sets from the non-Balaton land drawn as fake
Balatons get a middle figure of 0.99, a range of 0.90 to 1.10 and a maximum of 1.16,
and 1,831 of the 2,000 are as high as the real Balaton's 0.93. Same-size sets from
the under-150 m land outside each plain drawn as fake Danube plains get a middle
figure of 0.92 against the remaining low land, a range of 0.89 to 0.95 and a maximum
of 0.97, and none is as high as the real Danube plain's 1.17; fake Tisza plains get
a middle of 0.99, a range of 0.96 to 1.03 and a maximum of 1.05, and 291 of the
2,000 are as high as the real Tisza plain's 1.01. The pooled plains are most of the
low land, so no same-size fake pooled plain fits in the low land outside them; the
moved pooled outline above is their control.

**Second network.** FLASHMAP ground strokes on quarter-degree cells, 2019-2025,
lat/lon read as south-west cell corners, repeat the test on the same cells and years
(`second.py`). High cells (mean height at least 300 m, 8 cells) get 1.22 in FLASHMAP
against WGLC 1.23 all year and 1.27 against 1.38 in summer, below level in spring in
both (0.65 against 0.57). The Bükk gets 1.82 against WGLC 2.01, the Mátra 1.35
against 1.47, both against the under-150 m land, and pooled they get 1.69 against
1.85 all year and 1.82 against 2.13 in summer. Lake Balaton's two quarter-degree
cells get 0.80 in FLASHMAP against WGLC 0.67 all year, 0.86 against 0.79 in summer
and 0.32 against 0.28 in spring — quieter than the 0.1 degree rectangles put it,
because two big cells are mostly water and shore, but still no lake lead in either
network. The pooled plains get 1.10 against WGLC 1.19 against the other low land,
the Danube plain 1.03 against 1.07, the Tisza plain 1.05 against 1.08, and the
Danube plain against the Tisza plain is level in both (0.99 and 1.00) on these years.
The two networks rank the 174 quarter-degree cells alike (rank correlation 0.88) and
put the busiest cell in the same place, in the Bükk (centre 48.125 N, 20.625 E); the
east is busier than the west in both (FLASHMAP 2.06 against 1.68 strokes per km² a
year east and west of 19.5 E; WGLC 0.69 against 0.55).

**What could mislead.**

- **Height and place are tangled.** The busy ranges are in the north-east, the busy
  Mecsek in the south, the quiet lowland in the north-west, and the plains cover the
  centre and east. The elevation-matched fake ranges, the fake high grounds, the
  moved outlines and the west/east split are the controls for that, and they say
  height carries part of the effect and the north-east carries the rest; the western
  hills at the same heights are the proof that height alone is not enough here.
- **The Balaton rectangles are shore and water together.** A cell is about 8 by 11 km
  and the lake is about 8 km wide, so every Balaton cell holds shore hills or farmland
  as well as water, and its strokes are divided by the whole cell area. The
  elevation-matched fake Balatons and the moved outline are the controls, and the
  second network's two mostly-water cells are quieter; a pure-water test would need
  finer data than either grid has.
- **Winter is almost empty.** November to March holds about 0.7 % of the grid's strokes,
  so the winter ratios rest on very few counted strokes and their ranges are wide;
  they are shown, not leaned on. The spring Balaton dip and the autumn plain figures
  rest on more, and the second network repeats them.
- **Elevation is a cell mean, and the range boxes are boxes.** A cell of mean 300 m
  contains valleys and ridges, and a box edge cuts a range where the map does; nothing
  here can see a single peak, mast or slope. The pooled group deliberately excludes
  high ground outside the two boxes, which is why the fake-range control matters.

Elevation: Copernicus DEM GLO-90, European Space Agency, free to use with attribution,
https://spacedata.copernicus.eu/collections/copernicus-digital-elevation-model .
`elevation.csv` gives, for each grid cell, the share of sampled points that are land
and the mean, 90th percentile and highest elevation of those points from the DEM;
sampled points above sea level count as land, so Lake Balaton's surface counts too.
The highest sampled point is 995 m; Kékes, at 1,014 m, falls between samples.
FLASHMAP: https://zenodo.org/records/18925362 .
