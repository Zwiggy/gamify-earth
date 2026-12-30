# Romania: does lightning prefer the Carpathians, the Danube plain and delta, or the Black Sea coast?

**Answer:** the Southern and Western Carpathians, strongly; the Eastern Carpathians,
barely; the plain in spring only; and the delta and coast not at all. The 539 cells of mean elevation at least 700 m get 1.45 times the lower
land pooled (range 1.30-1.62), 1.39 as a mean of yearly ratios, ahead in 15 of 16 years,
and every band from 200 m up beats the under-200 m land band by band (at least 1500 m
cells 2.35 times, stepping down 1.70, 1.58, 1.41, 1.28). The three Carpathian groups
separately, each at least 700 m inside its own box fixed in advance, get 2.30 times the
low land for the Southern Carpathians (140 cells), 2.02 for the Western Carpathians or
Apuseni (57 cells) and only 1.21 for the Eastern Carpathians (250 cells); pooled together
they get 1.44 times the under-700 m land and 1.41 times the rest of the country, ahead in
15 of 16 years, and 1.52 times the Danube plain. But elevation-matched fake Carpathians
do as well (middle 1.44 against the rest), so the named ranges are not busier than other
Romanian land of the same height — the busy ground is the high south-west, and the
Eastern arc is high but quiet. The Danube plain gets 1.15 times the other low land,
1.46 in spring and 0.61 in autumn. The 34 Danube delta cells are the quietest ground in
the country, 0.51 times the rest pooled, ahead in only 2 of 16 years. The 27 Black Sea
coast cells are quiet over the year, 0.57 times the inland pooled (0.42-0.76), ahead in
only 2 of 16 years. From September to November they get 2.01 times the inland, but a few stormy
autumns carry that and the range includes 1 in both networks (0.54-5.37 here), so it is not settled; against the
sea beside them, in 19 paired cells, the land gets 1.03 times the sea, inside the
label-swap chance range. A second network repeats the high-ground,
Carpathian-split, plain, delta and coast results on the same cells and years;
the paired land-against-sea figure does not repeat — level on the fine grid
(1.03, inside chance) and the sea ahead on the 6 coarser pairs in both networks
(0.87 and 0.81).

**Method:** the 2,734 cells of the grid are grouped by their mean elevation
(`elevation.csv`, from the Copernicus DEM; see below), each band shown separately so a
pooled "mountains" figure cannot hide where an effect lives. The Eastern Carpathians
(cells centred 45.65-48.0 N, 24.8-26.7 E, mean elevation at least 700 m), the Southern
Carpathians (44.85-45.55 N, 22.4-26.0 E, at least 700 m) and the Western Carpathians
(45.95-47.05 N, 22.2-23.95 E, at least 700 m) are tested separately and pooled, the
pooled group being their union and no other range; the Danube plain (cells centred at or
south of 44.65 N, 22.4-28.0 E, mean elevation under 200 m) and the Danube delta (cells
centred 45.05-45.65 N, 28.7-29.8 E) are tested against the pooled Carpathians, the other
low land and the rest of the country. All boxes and thresholds were fixed in advance from
the map of the ranges, plain and delta, before any figures were looked at, and the three
Carpathian boxes do not overlap. Coast cells are land cells with a sea cell among their
four neighbours, sea being cells inside no country outline in the repo border file, fixed
in advance; land against sea is paired, each coast cell with the sea cell two cells east
where that cell is sea and no sea cell used twice, the eastward offset fixed in advance
because this coast faces east, and chance is swapping the land and sea labels inside the
pairs. Each comparison is pooled and as a mean of yearly ratios, because grouping can
flip a result. No two elevation bands overlap, so no stroke is counted twice within
either grouping; the delta and coast groups can share cells and are never added together.
The ranges (95 %) come from resampling whole years, and separately whole months, 2,000
times. Strokes arrive in storms, so single strokes are not independent; with monthly data
the year and the month are the clusters that can be resampled. That is the monthly-data
adaptation of resampling whole storm days, and both ranges are shown. The data is a count
per month and cell of about 9 km, so masts cannot be tested; the minimum feature these
cells can show is a mountain range, a plain, a delta or a coastline. `test.py` does all
of it. The numbers per km² are about three times too low (quality.md); the ratios do not
depend on that.

| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |
|---|---|---|---|---|---|---|---|
| At least 1500 m | 31 | 1.27 | 1102 | 0.54 | 2.35 | 1.88-2.86 | 1.97-2.75 |
| 1000 to 1500 m | 239 | 0.92 | 1102 | 0.54 | 1.70 | 1.44-1.99 | 1.48-1.95 |
| 700 to 1000 m | 269 | 0.86 | 1102 | 0.54 | 1.58 | 1.37-1.80 | 1.40-1.76 |
| 500 to 700 m | 272 | 0.76 | 1102 | 0.54 | 1.41 | 1.21-1.61 | 1.27-1.57 |
| 200 to 500 m | 821 | 0.70 | 1102 | 0.54 | 1.28 | 1.18-1.39 | 1.19-1.38 |
| **At least 700 m, pooled, against under 700 m** | 539 | 0.91 | 2195 | 0.63 | 1.45 | 1.30-1.62 | 1.32-1.59 |
| At least 700 m, June to August | 539 | 0.71 | 2195 | 0.44 | 1.62 | 1.42-1.86 | 1.47-1.80 |
| At least 700 m, September to November | 539 | 0.06 | 2195 | 0.05 | 1.25 | 0.71-1.73 | 0.69-1.69 |
| At least 700 m, December to February | 539 | 0.00 | 2195 | 0.00 | 0.77 | 0.46-1.46 | 0.47-1.59 |
| At least 700 m, March to May | 539 | 0.13 | 2195 | 0.14 | 0.98 | 0.87-1.08 | 0.87-1.10 |
| Eastern Carpathians (at least 700 m in its box) against the under-200 m land | 250 | 0.66 | 1102 | 0.54 | 1.21 | 1.02-1.43 | 1.05-1.38 |
| Southern Carpathians (at least 700 m in its box) against the under-200 m land | 140 | 1.25 | 1102 | 0.54 | 2.30 | 1.93-2.69 | 2.01-2.65 |
| Western Carpathians (at least 700 m in its box) against the under-200 m land | 57 | 1.10 | 1102 | 0.54 | 2.02 | 1.74-2.33 | 1.73-2.41 |
| **Eastern, Southern and Western Carpathians pooled, against under 700 m** | 447 | 0.90 | 2195 | 0.63 | 1.44 | 1.28-1.60 | 1.31-1.57 |
| Pooled Carpathians, against the rest of the country | 447 | 0.90 | 2287 | 0.64 | 1.41 | 1.25-1.56 | 1.29-1.54 |
| Pooled Carpathians, June to August | 447 | 0.71 | 2287 | 0.45 | 1.56 | 1.37-1.79 | 1.41-1.73 |
| Pooled Carpathians, September to November | 447 | 0.06 | 2287 | 0.05 | 1.23 | 0.66-1.74 | 0.65-1.70 |
| Pooled Carpathians, December to February | 447 | 0.00 | 2287 | 0.00 | 0.75 | 0.41-1.44 | 0.45-1.45 |
| Pooled Carpathians, March to May | 447 | 0.13 | 2287 | 0.14 | 0.96 | 0.83-1.06 | 0.83-1.08 |
| Pooled Carpathians against the Danube plain | 447 | 0.90 | 383 | 0.59 | 1.52 | 1.27-1.79 | 1.30-1.76 |
| Pooled Carpathians against the plain, June to August | 447 | 0.71 | 383 | 0.40 | 1.75 | 1.43-2.17 | 1.48-2.09 |
| Pooled Carpathians against the plain, September to November | 447 | 0.06 | 383 | 0.03 | 1.87 | 0.91-2.69 | 0.86-2.62 |
| Pooled Carpathians against the plain, December to February | 447 | 0.00 | 383 | 0.00 | 0.73 | 0.20-4.11 | 0.20-4.20 |
| Pooled Carpathians against the plain, March to May | 447 | 0.13 | 383 | 0.16 | 0.84 | 0.66-1.01 | 0.67-1.05 |
| Danube plain against the other under-200 m land | 383 | 0.59 | 719 | 0.51 | 1.15 | 0.97-1.32 | 1.01-1.32 |
| Danube plain against the other low land, June to August | 383 | 0.40 | 719 | 0.35 | 1.15 | 0.95-1.35 | 0.97-1.35 |
| Danube plain against the other low land, September to November | 383 | 0.03 | 719 | 0.05 | 0.61 | 0.37-1.03 | 0.37-0.97 |
| Danube plain against the other low land, December to February | 383 | 0.00 | 719 | 0.00 | 0.84 | 0.20-2.07 | 0.18-2.90 |
| Danube plain against the other low land, March to May | 383 | 0.16 | 719 | 0.11 | 1.46 | 1.22-1.80 | 1.19-1.79 |
| Danube delta against the rest of the country | 34 | 0.35 | 2700 | 0.69 | 0.51 | 0.37-0.67 | 0.38-0.67 |
| Danube delta against the Danube plain | 34 | 0.35 | 383 | 0.59 | 0.59 | 0.44-0.74 | 0.43-0.80 |
| Danube delta against the rest, June to August | 34 | 0.23 | 2700 | 0.50 | 0.46 | 0.34-0.57 | 0.34-0.60 |
| Danube delta against the rest, September to November | 34 | 0.05 | 2700 | 0.05 | 0.99 | 0.30-2.15 | 0.34-2.28 |
| Danube delta against the rest, December to February | 34 | 0.00 | 2700 | 0.00 | 1.46 | 0.49-2.99 | 0.38-2.93 |
| Danube delta against the rest, March to May | 34 | 0.07 | 2700 | 0.14 | 0.53 | 0.18-1.10 | 0.19-1.05 |
| Black Sea coast cells against the inland | 27 | 0.39 | 2707 | 0.68 | 0.57 | 0.42-0.76 | 0.42-0.77 |
| Coast against the inland, June to August | 27 | 0.24 | 2707 | 0.50 | 0.48 | 0.39-0.58 | 0.36-0.62 |
| Coast against the inland, September to November | 27 | 0.10 | 2707 | 0.05 | 2.01 | 0.54-5.37 | 0.58-5.31 |
| Coast against the inland, December to February | 27 | 0.00 | 2707 | 0.00 | 1.69 | 0.55-4.28 | 0.49-4.13 |
| Coast against the inland, March to May | 27 | 0.05 | 2707 | 0.14 | 0.34 | 0.20-0.51 | 0.19-0.50 |

The high ground's lead is a summer lead, and it is southern. Pooled at least 700 m is
1.45, 1.39 as a mean of yearly ratios, ahead in 15 of 16 years and in both period halves
(1.50 in 2010-2017, 1.41 in 2018-2025), holding 670,295 counted strokes on 19.6 % of the
area; south of 46.0 N it is 1.68 (230 high cells) and north of it 1.33 (309 high cells).
Season by season the lead is largest in summer (1.62), when almost all of Romania's
lightning falls, near level in spring (0.98) and autumn (1.25, wide range), and below
level in winter (0.77), which rests on almost no strokes. That is the inland summer shape
of Bulgaria (high ground 1.81, summer 2.05) and Serbia (1.30, summer 1.35), between the
two, and unlike North Macedonia, where the high ground is level (1.02) — the same script
family, a different country. Whether the busy south-west and quiet north-east continue across the borders was not tested.

The three Carpathian groups are not one effect. The Southern Carpathians get 2.30 pooled,
2.21 as a mean of yearly ratios, ahead in 16 of 16 years, both period halves 2.52 and
2.10, holding 242,813 counted strokes on 5.2 % of the area, mean elevation 1,188 m. The
Western Carpathians get 2.02 pooled, 1.94 mean of yearly, ahead in 14 of 16 years (halves
1.99 and 2.05), on 2.1 % of the area. The Eastern Carpathians, the largest group, get
only 1.21 pooled, 1.17 mean of yearly, ahead in 10 of 16 years (halves 1.30 and 1.12):
the arc is as high (mean 1,000 m) but sits in the quiet north-east, and the map shows it
as a faint ridge, not a bright one. Pooled, the three are 1.41 against the rest of the
country, 1.35 mean of yearly, ahead in 15 of 16 years, both halves 1.45 and 1.36,
holding 549,987 counted strokes on 16.2 % of the area; at parity with the rest they would
hold about 390,787, and at Bulgaria's high-ground ratio of 1.81 times the rest about
707,325, so a Bulgarian-sized pooled lead is ruled out and a smaller one is measured —
the Eastern group is what dilutes it. West of 25.0 E the pooled lead is 1.45 (178 cells)
and east of it 1.58 (269 cells, against a quieter east). The pooled lead is a summer lead
(1.56) that fades in spring (0.96) and reverses in winter (0.75).

The plain and delta split the low land. The Danube plain (383 cells, mean elevation 89 m)
gets 1.15 times the other under-200 m land pooled, 1.16 as a mean of yearly ratios, ahead
in 9 of 16 years, both period halves 1.29 and 1.04, holding 321,964 counted strokes on
14.4 % of the area; the lead is a spring lead (1.46 in March to May, when the plain warms
first) and reverses in autumn (0.61), and it is eastern: 1.22 east of 25.5 E against
0.89 in the west, where the other low land includes the busy Banat. Against the plain the
pooled Carpathians get 1.52 pooled and 1.52 as a mean of yearly ratios, ahead in 13 of 16
years and in both halves (1.52 and 1.51), 1.75 in summer but only 0.84 in spring, when
the plain catches up. The delta (34 cells, mean elevation 13 m) is the opposite: 0.51
times the rest of the country pooled, 0.57 mean of yearly, ahead in only 2 of 16 years,
both halves quiet (0.63 and 0.40), 0.59 times the plain, holding 16,691 counted strokes
on 1.3 % of the area. Its only near-level season is autumn (0.99, wide range), the Black
Sea storms reaching it; in summer it is 0.46. A delta that drew storms the way a lake
does would not look like this.

The coast is the mirror image of the mountains. Over the year it is quiet: 0.57 pooled,
0.59 mean of yearly ratios, ahead in only 2 of 16 years, both period halves quiet (0.65
and 0.48), north of 45.0 N 0.53 (7 cells, the delta coast) and south of it 0.60 (20
cells), holding 14,753 counted strokes on 1.0 % of the area. At parity with the inland
the coast cells would hold about 25,928 counted strokes, and at Greece's winter coast
ratio of 2.19 times the inland about 56,783, against the 14,753 counted, so a year-round
coastal lead of the Greek or Montenegrin kind is ruled out, not merely unseen. What the coast may have instead is an autumn lead, which is not settled: 2.01 times the inland from September to November
(wide range 0.54-5.37, a few stormy autumns), against 0.48 in summer, 0.34 in spring and
1.69 in winter on almost no strokes. Against the sea beside it the land is level: in 19
paired coast cells (of 27) the land gets 1.03 times the sea cell two cells east pooled,
1.05 as a mean pair ratio, ahead in 8 of 19 pairs, and 492 of 2,000 label swaps are as
high; by season the paired ratio is 1.03 in summer, 1.00 in autumn, 1.51 in winter and
1.15 in spring. That would fit storms that live over sea and coast alike in autumn and fade inland, as in Bulgaria (coast 0.63 over the year, 1.97 in autumn, land/sea 1.20) and Croatia, while
the rest of the year the coast is simply the quiet eastern edge of a mountain country —
the Bulgarian Black Sea shape repeated one country north, quieter still.

**Compared with chance.** The pooled-Carpathian outline fits in 176 other places inside
the country outline; those get a middle figure of 0.98 against the rest of the country, a
95 % range of 0.72 to 1.39 and a maximum of 1.42, and 3 are as high as the real pooled
Carpathians' 1.41 — range and maximum reported separately. The Southern outline fits in
945 other places (middle 0.96, 95 % range 0.70 to 1.91, maximum 2.01, 22 as high as the
real 1.92 against the rest), the Western in 1,811 (middle 0.92, range 0.52 to 1.97,
maximum 2.10, 252 as high as the real 1.63) and the Eastern in 714 (middle 0.92, range
0.60 to 1.67, maximum 1.79, 303 as high as the real 0.96): a high outline moved onto the
Southern or Western ground does well and one moved onto the Eastern ground does not,
which is the south-west effect again. The delta outline fits in 2,053 other places
(middle 0.89, range 0.50 to 2.00, maximum 2.28) and 1,983 of them are as high as the real
delta's 0.51 — the delta is quieter than almost any same-shaped patch of Romanian land.
The plain outline fits in 321 other places (middle 1.11, range 0.82 to 1.76, maximum
1.85, 289 as high as the real 0.85 against the rest): the plain is not busier than the
country as a whole, only than the other low land. The coast outline fits in 91 other
places (middle 1.19, range 0.73 to 1.46, maximum 1.56) and all 91 are as high as the
real coast's 0.57. Same-size random sets of cells under 700 m drawn as fake high grounds
get a middle figure of 0.90 against the rest, a 95 % range of 0.86 to 0.94 and a maximum
of 0.97, and none of the 2,000 is as high as the real high ground's 1.45. Same-size sets
matched band by band on the pooled Carpathians' elevation bands, drawn as fake pooled
Carpathians from all the land, get a middle figure of 1.44, a range of 1.42 to 1.46 and a
maximum of 1.48, and 1,990 of the 2,000 are as high as the real 1.41: land of the
Carpathians' height elsewhere is as busy as the named ranges themselves, and the busiest
cell in the country (45.1 N, 22.5 E, 1.93 strokes per km² a year, mean elevation 1,366 m)
is in the Southern group. Height, and being in the south-west, carry the effect; the name
of the range does not. Same-size sets from inland cells under 500 m drawn as fake coasts
get a middle figure of 0.88 against the inland, a range of 0.74 to 1.06 and a maximum of
1.19, and all 2,000 are as high as the real coast's 0.57. Same-size sets from cells under
200 m outside the delta drawn as fake deltas get a middle figure of 0.80 against the rest,
a range of 0.70 to 0.92 and a maximum of 1.03, and all 2,000 are as high as the real
delta's 0.51. Same-size sets from the other under-200 m cells drawn as fake plains get a
middle figure of 0.92 against the remaining low land, a range of 0.88 to 0.97 and a
maximum of 1.01, and none of the 2,000 is as high as the real plain's 1.15.

**Second network.** FLASHMAP ground strokes on quarter-degree cells, 2019-2025, lat/lon
read as south-west cell corners, repeat the test on the same cells and years
(`second.py`). High cells (mean height at least 700 m, 87 cells) get 1.29 in FLASHMAP
against WGLC 1.37 all year and 1.43 against 1.61 in summer, near level in autumn in both
(0.91 against 0.87) and below level in spring in both (0.77 against 0.82). The Southern
Carpathians get 1.94 against WGLC 2.24, the Western 1.62 against 2.01 and the Eastern
1.15 against 1.16, all against the under-200 m land — the east-west split inside the arc
is in both networks; pooled, the three get 1.27 against WGLC 1.34 all year, 1.40 against
1.57 in summer and 0.72 against 0.78 in spring, and 1.36 against 1.49 against the plain.
The plain gets 1.06 against WGLC 1.07 against the other low land, with the same spring
lead (1.71 against 1.49) and autumn reversal (0.54 against 0.40). The delta gets 0.40
against WGLC 0.31 all year and 0.36 against 0.26 in summer, near level in autumn in both
(1.36 against 1.37). The coast gets 0.55 against WGLC 0.46 all year, 0.50 against 0.39 in
summer and 1.81 against 1.79 in autumn, the autumn lead the same in the second network.
Paired land against sea on quarter-degree cells (6 pairs, the sea cell one cell east) is
0.87 in FLASHMAP and 0.81 in WGLC, ahead in 2 of 6 pairs in FLASHMAP. The two networks
rank the 438 quarter-degree cells alike (rank correlation 0.95) and put the busiest cell
in the same place in the south-west (centre 44.875 N, 21.625 E); the west is busier than
the east in both.

**What could mislead.**

- **Height and place are tangled.** The south-west is high and busy, the north-east is
  high and quiet, the plain and coast are low, and the Transylvanian basin shows as a
  dark hole in the map inside the arc. The elevation-matched fake Carpathians, the fake
  high grounds, the moved outlines and the north/south and west/east splits are the
  controls for that, and they say height carries part of the effect and the south-west
  carries the rest; the Eastern Carpathians are the proof that height alone is not
  enough here.
- **Winter is almost empty.** November to March holds about 0.7 % of the grid's strokes,
  so the winter ratios rest on very few counted strokes and their ranges are wide; they
  are shown, not leaned on. The coast's and delta's autumn figures rest on more, and the
  second network repeats them, but their ranges are still wide.
- **Elevation is a cell mean, and the range boxes are boxes.** A cell of mean 700 m
  contains valleys and ridges, and a box edge cuts a range where the map does; nothing
  here can see a single peak, mast or slope. The pooled group deliberately excludes high
  ground outside the three boxes, which is why the fake-Carpathian control matters.
- **Coast and delta cells are part water.** Their strokes are divided by the whole cell
  area, sea and delta water included, so their quietness is, if anything, overstated per
  km² of land; the paired land-sea test, which compares whole cells with whole cells, is
  the control for the coast, and radio waves travelling better over water could add to
  the autumn lead but cannot explain why it reverses in summer, in two networks.

Elevation: Copernicus DEM GLO-90, European Space Agency, free to use with attribution,
https://spacedata.copernicus.eu/collections/copernicus-digital-elevation-model .
`elevation.csv` gives, for each grid cell, the share of sampled points that are land and
the mean, 90th percentile and highest elevation of those points from the DEM; sampled
points above sea level count as land. The highest sampled point is 2,467 m; Moldoveanu,
at 2,544 m, falls between samples. FLASHMAP: https://zenodo.org/records/18925362 .
