# Western Sahara: does lightning prefer the coast, the north, or the southern desert interior?

Map source, regional totals: Regional-totals check (2026-12-30, Spanish, French and Arabic: numero de rayos por region, impacts de foudre par region, and Arabic equivalents): Western Sahara has no national meteorological service publishing lightning totals by region, for any year, and none were found from Morocco's DGM for this territory either. With no national regional totals to judge the two world grids, the map source stays FLASHMAP for the sparse-desert reason above, and WGLC stays the second network.
**In short:** settled first. Inside the outline as drawn - the inland and
eastern part only, the repo Morocco outline holding most of Western Sahara and
nearly all its coast, the two rings not overlapping - the south is busy and the
north and east are quiet, in both networks. Land south of 23.0 N (49
quarter-degree cells) gets 1.97 times the rest (range 1.42-2.74, years
resampled; WGLC 3.16 on the same cells and years, 2.03 on its longer
2010-2025 record), above 1 in 6 of 7 years, in every season in both networks,
and the southern plain (south, not coast, under 300 m, 41 cells) 1.89
(1.44-2.69; WGLC 2.70, longer 1.90), above 1 in 7 of 7 years. The north, at
least 25.0 N (46 cells), gets 0.58 times the rest (0.31-0.96; WGLC 0.28,
longer 0.38), the eastern interior 0.58 against the western inland (WGLC
0.29), and north against south directly 0.46 (WGLC 0.21). September holds
42.0 % of the grid's strokes and August 30.9 %, so this is a late-summer
desert pattern, the reverse of Morocco as drawn, where the south under 30.0 N
gets 0.31 and the Atlas high ground carries the map. The higher ground here is
quiet pooled - at least 300 m (61 cells) gets 0.68 times the lower land
(0.48-0.91; WGLC 0.48) and the north-east higher ground 0.57 (WGLC 0.29) -
but that pooled quiet is geography, not height, and is marked not settled as
an elevation effect below.

The rest is not settled. The coast cannot be tested inside this outline: it
reaches the sea in exactly one quarter-degree cell (442 counted strokes,
against 1,348 at the desert interior's density and about 11,470 at Tunisia's
coast/desert ratio of 8.51), with one adjacent sea cell, because the coastal
ground west of it is in the Morocco outline. Its rows are shown for
completeness - coast against inland 0.39 here (0.13-0.72) against WGLC's 0.91
(0.16-2.67, spanning 1), coast against desert interior 0.33 against WGLC's
0.69 (spanning 1), coast against the sea beside it 0.91 against WGLC's 0.83,
both ranges spanning 1 widely, the paired swap one pair - and no coast claim
of any size is settled, in either network; this is not Tunisia's 8.51,
Algeria's 5.66 or Libya's 8.63 coast/desert, nor Morocco's level 0.94, it is
one cell. WGLC's weight is named here rather than buried: it counts cloud and
ground together yet counts only 0.13 times FLASHMAP's ground strokes alone on
these 135 cells, and only 0.07 in the north and east against 0.16 in the
south, so it hears the quiet north and east worst and its north, east and
higher-ground figures run quieter than FLASHMAP's for that reason; the
direction agrees, the size is network-dependent. The elevation effect itself
is not settled: pooled, at least 300 m is quiet (0.68; WGLC 0.48, bands
300-600 m 0.66 against 100-300 m, under 100 m 0.26 on only 2 cells, no cell
mean reaching 600 m), but inside each region it is level - 1.04 in the north,
1.16 in the centre, 1.02 in the south, 1.05 in the east - because the higher
cells sit in the quiet north and east and the lower cells in the busy south,
and elevation-matched fake north-east sets (middle 0.75) and fake higher
grounds drawn from the low cells (middle 1.40) are both busier than the real
groups. So no Atlas-style height lead is shown, and none is ruled in by
height either: at Morocco's high-ground ratio of 3.02 the higher ground would
hold about 240,964 strokes against 54,075 counted and 79,789 at parity, so a
lead of that size would have been seen; a small height effect inside regions
cannot be separated from the north-south pattern on 135 cells. The centre
(23.0-25.0 N) leans quiet, 0.75 here (0.55-0.99) and 0.70 in WGLC, but WGLC's
longer record puts it level at 0.99 (0.57-1.51) - leaning, not settled. The
deep south under 22.0 N is busy against the rest (1.59; WGLC 1.86) but level
against the rest of the south, 0.94 pooled (mean of yearly ratios 1.44, above
1 in 3 of 7 years; WGLC 0.77, ranges spanning 1) - the busy ground is the
whole south, not its deepest strip alone. One year, 2024, breaks the pattern
(north against rest 1.60, higher ground 1.26, the only year above 1 for
both), which is why the year-resampled ranges, not the storm-day ranges, carry
the settled claims; period halves hold in direction (south 2.40 then 1.68,
north 0.37 then 0.78).

**Method:** four questions, all picked from the geography before any Western
Sahara group figures were looked at, boxes and thresholds fixed in advance
and stated in `test.py`: coast against inland and sea; north (at least
25.0 N, 46 cells), centre (23.0-25.0 N, 40), south (under 23.0 N, 49), deep
south (under 22.0 N, 29), eastern interior (inland, centre at least 12.0 W,
43) against western inland, desert interior (inland, mean elevation under
300 m, 69 - exactly the under-300 m land, since the one coast cell has no
height group) and southern plain (41), coast against desert interior as in
the neighbours; elevation bands separate (300-600 m and under 100 m against
100-300 m, under 100 m holding only 2 cells so it cannot be the base; no cell
mean reaches 600 m, the highest sampled DEM point about 616 m), pooled at
least 300 m (61 cells) against under 300 m, and the north-east higher ground
box (at least 25.0 N, at least 12.0 W, at least 300 m, 36 cells); southern
plain against the rest and deep south against the rest of the south. The data
is FLASHMAP ground strokes per day on 0.25 degree cells (about 28 km
north-south, 25 to 26 km east-west), 2019-2025, lat/lon read as south-west
cell corners, and the test runs on those native quarter-degree cells (135 land
cells, 150,884 counted ground strokes), not on the finer 0.1 degree grid.csv
(817 cells, 142,320 strokes), whose blocks only share the same counts out.
Nothing here can see a mast, a peak or a town; the minimum feature is a desert
region tens of kilometres wide, and with 135 cells this is a coarse test by
the neighbours' standards (Morocco 869 cells), stated rather than dressed up.
A cell counts if its centre is inside the repo EH outline, taken exactly as
drawn: one ring of 227 points, 20.81 to 27.66 N, 17.1 W to 8.68 W, the inland
and eastern part only. The repo MA outline includes most of Western Sahara
and nearly all its Atlantic coast; the two rings do not overlap (no 0.1 degree
cell centre is inside both, checked), together they partition the ground, no
cell was added by hand, and none of this says anything about who should
govern anywhere. Height is the mean of the 0.1 degree cells of
`elevation.csv` whose centres lie in the quarter cell; 130 of 135 land cells
have a height that way. A coast cell is a land cell with a sea cell among its
four neighbours (sea is inside no outline that reaches this box - Western
Sahara, Morocco, Mauritania, Algeria, Mali - and connected to the box edge;
all 263 such cells are sea, so no inland sliver is counted as sea), which
gives one coast cell and one adjacent sea cell, in the south. Groups overlap
(all 36 north-east cells are high and north cells, 41 plain cells are desert
interior, 1 south cell is the coast cell); no two elevation bands overlap, so
no stroke is counted twice there. Each comparison is pooled and as a mean of
yearly ratios, because grouping can flip a result (deep south against rest of
south 0.94 pooled, 1.44 mean yearly; coast against sea 0.91 pooled, 8.02 mean
yearly on one cell), with years above 1 counted. Ranges (95 %) resample whole
storm days (2,557 days; strokes arrive in storms), and separately whole years
and whole months, 2,000 times each. Seasonal, period-half (2019-2022 against
2023-2025) and regional splits are shown. Chance: the north, south, coast,
north-east and southern-plain outlines are moved to every other place they fit
inside the outline (only the one-cell coast outline fits elsewhere: 134
places, 95 % range 0.43 to 2.19, maximum 3.21, reported separately; the rest
fit nowhere else, stated rather than a range invented); fake coast sets are
drawn from the inland (unmatched, the coast cell has no height group), fake
higher grounds from the under-300 m cells, fake north-east and southern-plain
sets elevation-matched from all the land. `test.py` does all of it on
FLASHMAP; `second.py` repeats every comparison in WGLC on the same 135 cells
and years and on WGLC's longer 2010-2025 record. Elevation: Copernicus DEM
GLO-90, European Space Agency, free to use with attribution. Borders: Natural
Earth, public domain.

## FLASHMAP table (test.py)

Ranges are storm-day, year and month resampling in that order. The
at-least-600 m rows are empty by construction: no cell mean reaches 600 m.

| Cells | Cells | Strokes per km2 a year | Other cells | Strokes per km2 a year | Times the other cells | Range, storm days resampled | Range, years resampled | Range, months resampled |
|---|---|---|---|---|---|---|---|---|
| **Coast, against the inland** | 1 | 0.088 | 134 | 0.227 | 0.39 | 0.19-0.68 | 0.13-0.72 | 0.18-0.77 |
| Southern coast, against the inland | 1 | 0.088 | 134 | 0.227 | 0.39 | 0.18-0.67 | 0.14-0.71 | 0.18-0.74 |
| **Coast land cells, against the adjacent sea** | 1 | 0.088 | 1 | 0.096 | 0.91 | 0.59-1.86 | 0.71-2.89 | 0.59-2.91 |
| Southern coast, against its adjacent sea | 1 | 0.088 | 1 | 0.096 | 0.91 | 0.59-1.86 | 0.71-3.04 | 0.59-2.74 |
| Coast against inland, December to February | 1 | 0.000 | 134 | 0.014 | 0.00 | 0.00-0.00 | 0.00-0.00 | 0.00-0.00 |
| Coast against adjacent sea, December to February | 1 | 0.000 | 1 | 0.000 | nan | nan-nan | nan-nan | nan-nan |
| Southern coast against adjacent sea, December to February | 1 | 0.000 | 1 | 0.000 | nan | nan-nan | nan-nan | nan-nan |
| Coast against inland, March to May | 1 | 0.046 | 134 | 0.015 | 3.05 | 0.63-7.30 | 0.80-8.90 | 0.59-8.03 |
| Coast against adjacent sea, March to May | 1 | 0.046 | 1 | 0.066 | 0.69 | 0.29-3.02 | 0.46-3.88 | 0.46-3.80 |
| Southern coast against adjacent sea, March to May | 1 | 0.046 | 1 | 0.066 | 0.69 | 0.28-3.00 | 0.47-3.74 | 0.46-3.76 |
| Coast against inland, June to August | 1 | 0.012 | 134 | 0.087 | 0.13 | 0.04-0.26 | 0.08-0.22 | 0.06-0.22 |
| Coast against adjacent sea, June to August | 1 | 0.012 | 1 | 0.003 | 3.87 | 1.18-12.17 | 1.59-10.10 | 1.18-10.00 |
| Southern coast against adjacent sea, June to August | 1 | 0.012 | 1 | 0.003 | 3.87 | 1.23-12.17 | 1.62-10.00 | 1.14-10.67 |
| Coast against inland, September to November | 1 | 0.030 | 134 | 0.111 | 0.27 | 0.11-0.52 | 0.04-0.56 | 0.09-0.54 |
| Coast against adjacent sea, September to November | 1 | 0.030 | 1 | 0.027 | 1.13 | 0.69-2.48 | 0.57-3.74 | 0.63-3.12 |
| Southern coast against adjacent sea, September to November | 1 | 0.030 | 1 | 0.027 | 1.13 | 0.70-2.28 | 0.51-3.88 | 0.62-3.47 |
| **North, at least 25.0 N, against the rest** | 46 | 0.152 | 89 | 0.264 | 0.58 | 0.38-0.84 | 0.31-0.96 | 0.30-0.97 |
| Centre, 23.0 to 25.0 N, against the rest | 40 | 0.183 | 95 | 0.244 | 0.75 | 0.57-0.97 | 0.55-0.99 | 0.59-0.94 |
| South, under 23.0 N, against the rest | 49 | 0.328 | 86 | 0.167 | 1.97 | 1.43-2.73 | 1.42-2.74 | 1.29-3.08 |
| Deep south, under 22.0 N, against the rest | 29 | 0.319 | 106 | 0.200 | 1.59 | 1.18-2.15 | 1.22-2.50 | 1.11-2.42 |
| Deep south, against the rest of the south | 29 | 0.319 | 20 | 0.341 | 0.94 | 0.64-1.45 | 0.69-1.54 | 0.65-1.49 |
| North against centre | 46 | 0.152 | 40 | 0.183 | 0.83 | 0.55-1.20 | 0.41-1.40 | 0.44-1.27 |
| Centre against south | 40 | 0.183 | 49 | 0.328 | 0.56 | 0.41-0.76 | 0.41-0.71 | 0.41-0.76 |
| North against south | 46 | 0.152 | 49 | 0.328 | 0.46 | 0.29-0.70 | 0.24-0.77 | 0.22-0.83 |
| Eastern interior, against the western inland | 43 | 0.153 | 91 | 0.262 | 0.58 | 0.39-0.84 | 0.30-0.97 | 0.29-0.97 |
| **Coast, against the desert interior** | 1 | 0.088 | 69 | 0.268 | 0.33 | 0.16-0.59 | 0.11-0.66 | 0.14-0.63 |
| Southern coast, against the desert interior | 1 | 0.088 | 69 | 0.268 | 0.33 | 0.16-0.57 | 0.11-0.65 | 0.14-0.63 |
| North against rest, December to February | 46 | 0.000 | 89 | 0.021 | 0.01 | 0.00-0.17 | 0.01-11.95 | 0.00-2.21 |
| South against rest, December to February | 49 | 0.026 | 86 | 0.007 | 3.78 | 1.15-15.42 | 0.00-3.80 | 0.00-5.46 |
| Coast against desert interior, December to February | 1 | 0.000 | 69 | 0.018 | 0.00 | 0.00-0.00 | 0.00-0.00 | 0.00-0.00 |
| North against rest, March to May | 46 | 0.004 | 89 | 0.021 | 0.18 | 0.07-0.41 | 0.05-0.37 | 0.06-0.48 |
| South against rest, March to May | 49 | 0.023 | 86 | 0.011 | 2.05 | 0.90-5.23 | 0.98-5.02 | 0.86-5.70 |
| Coast against desert interior, March to May | 1 | 0.046 | 69 | 0.019 | 2.39 | 0.46-5.81 | 0.54-6.83 | 0.37-6.16 |
| North against rest, June to August | 46 | 0.074 | 89 | 0.093 | 0.80 | 0.47-1.36 | 0.46-1.42 | 0.43-1.50 |
| South against rest, June to August | 49 | 0.123 | 86 | 0.066 | 1.85 | 1.07-3.11 | 1.08-3.03 | 0.98-3.11 |
| Coast against desert interior, June to August | 1 | 0.012 | 69 | 0.096 | 0.12 | 0.04-0.24 | 0.07-0.22 | 0.06-0.22 |
| North against rest, September to November | 46 | 0.073 | 89 | 0.129 | 0.57 | 0.28-1.02 | 0.12-1.08 | 0.09-1.20 |
| South against rest, September to November | 49 | 0.157 | 86 | 0.083 | 1.90 | 1.21-3.13 | 1.22-3.85 | 1.00-4.59 |
| Coast against desert interior, September to November | 1 | 0.030 | 69 | 0.134 | 0.23 | 0.09-0.43 | 0.03-0.43 | 0.06-0.48 |
| 300 to 600 m, against 100 to 300 m | 61 | 0.181 | 67 | 0.273 | 0.66 | 0.52-0.85 | 0.47-0.89 | 0.46-0.92 |
| Under 100 m, against 100 to 300 m | 2 | 0.072 | 67 | 0.273 | 0.26 | 0.15-0.41 | 0.18-0.39 | 0.16-0.44 |
| **At least 300 m, pooled, against under 300 m** | 61 | 0.181 | 69 | 0.268 | 0.68 | 0.53-0.87 | 0.48-0.91 | 0.47-0.95 |
| At least 600 m, pooled, against under 600 m | 0 | - | 130 | - | - | - | - | - |
| North-east higher ground, against the lower land | 36 | 0.154 | 69 | 0.268 | 0.57 | 0.37-0.85 | 0.30-0.96 | 0.30-0.97 |
| North-east higher ground, against all the rest | 36 | 0.154 | 99 | 0.252 | 0.61 | 0.41-0.89 | 0.33-1.03 | 0.30-0.96 |
| At least 300 m against lower, December to February | 61 | 0.008 | 69 | 0.018 | 0.45 | 0.11-0.71 | 0.23-1.84 | 0.04-0.66 |
| North-east higher ground against lower land, December to February | 36 | 0.000 | 69 | 0.018 | 0.01 | 0.00-0.15 | 0.01-2.96 | 0.00-1.32 |
| At least 300 m against lower, March to May | 61 | 0.010 | 69 | 0.019 | 0.51 | 0.28-0.82 | 0.25-0.84 | 0.21-0.91 |
| North-east higher ground against lower land, March to May | 36 | 0.004 | 69 | 0.019 | 0.19 | 0.08-0.40 | 0.05-0.33 | 0.06-0.44 |
| At least 300 m against lower, June to August | 61 | 0.078 | 69 | 0.096 | 0.82 | 0.58-1.21 | 0.58-1.22 | 0.57-1.29 |
| North-east higher ground against lower land, June to August | 36 | 0.076 | 69 | 0.096 | 0.79 | 0.45-1.38 | 0.44-1.41 | 0.41-1.53 |
| At least 300 m against lower, September to November | 61 | 0.085 | 69 | 0.134 | 0.63 | 0.42-0.96 | 0.33-0.98 | 0.27-1.14 |
| North-east higher ground against lower land, September to November | 36 | 0.074 | 69 | 0.134 | 0.55 | 0.26-0.98 | 0.12-1.03 | 0.10-1.20 |
| Southern plain, against the rest | 41 | 0.335 | 94 | 0.178 | 1.89 | 1.41-2.48 | 1.44-2.69 | 1.32-2.79 |
| Southern plain against rest, December to February | 41 | 0.023 | 94 | 0.010 | 2.41 | 1.22-4.08 | 0.00-2.41 | 0.00-5.98 |
| Deep south against rest of south, December to February | 29 | 0.011 | 20 | 0.048 | 0.24 | 0.14-1.45 | 0.24-0.24 | 0.19-2.82 |
| Southern plain against rest, March to May | 41 | 0.022 | 94 | 0.012 | 1.81 | 0.81-4.15 | 0.72-4.79 | 0.66-4.86 |
| Deep south against rest of south, March to May | 29 | 0.026 | 20 | 0.017 | 1.50 | 0.79-2.79 | 0.56-3.28 | 0.63-3.07 |
| Southern plain against rest, June to August | 41 | 0.125 | 94 | 0.070 | 1.79 | 1.11-2.72 | 1.14-2.62 | 1.05-2.77 |
| Deep south against rest of south, June to August | 29 | 0.117 | 20 | 0.131 | 0.89 | 0.52-1.85 | 0.56-1.75 | 0.56-1.91 |
| Southern plain against rest, September to November | 41 | 0.164 | 94 | 0.086 | 1.91 | 1.22-3.01 | 1.27-3.76 | 1.06-4.31 |
| Deep south against rest of south, September to November | 29 | 0.165 | 20 | 0.145 | 1.14 | 0.70-1.90 | 0.76-2.00 | 0.76-2.08 |
## Second network (second.py, WGLC)

Same 135 quarter-degree cells. FLASHMAP and WGLC year-resampled ranges side by
side; WGLC counts cloud and ground together yet hears 0.13 times FLASHMAP's
ground strokes alone (0.07 north and east, 0.16 south), ranks the cells alike
(rank correlation 0.78), and puts its busiest cell at 22.625 N, 14.125 W
against FLASHMAP's 22.125 N, 13.125 W, both in the busy south. Bands: 300-600 m
against 100-300 m FLASHMAP 0.66 (0.47-0.88), WGLC 0.47 (0.42-0.51); under
100 m (2 cells) 0.26 against WGLC 0.34.

| Comparison | Cells | FLASHMAP 2019-2025 | Range, years | WGLC same cells and years | Range, years | WGLC 2010-2025 | Range, years |
|---|---|---|---|---|---|---|---|
| Coast against inland | 1 | 0.39 | 0.13-0.73 | 0.91 | 0.16-2.67 | 0.83 | 0.23-1.69 |
| Southern coast against inland | 1 | 0.39 | 0.13-0.73 | 0.91 | 0.16-2.61 | 0.83 | 0.25-1.67 |
| Coast land against adjacent sea | 1 | 0.91 | 0.71-3.30 | 0.83 | 0.67-3.62 | 0.91 | 0.73-1.86 |
| Southern coast against adjacent sea | 1 | 0.91 | 0.71-3.04 | 0.83 | 0.67-3.69 | 0.91 | 0.73-4.14 |
| North against rest | 46 | 0.58 | 0.31-0.97 | 0.28 | 0.14-0.57 | 0.38 | 0.22-0.72 |
| Centre against rest | 40 | 0.75 | 0.54-1.01 | 0.70 | 0.34-1.00 | 0.99 | 0.57-1.51 |
| South against rest | 49 | 1.97 | 1.43-2.78 | 3.16 | 2.69-3.59 | 2.03 | 1.21-2.81 |
| Deep south against rest | 29 | 1.59 | 1.22-2.54 | 1.86 | 1.21-3.54 | 1.44 | 0.99-2.38 |
| Deep south against rest of south | 29 | 0.94 | 0.69-1.54 | 0.77 | 0.46-2.25 | 0.78 | 0.49-1.63 |
| North against south | 46 | 0.46 | 0.25-0.79 | 0.21 | 0.11-0.38 | 0.33 | 0.19-0.67 |
| Eastern interior against western inland | 43 | 0.58 | 0.31-0.98 | 0.29 | 0.15-0.59 | 0.39 | 0.23-0.78 |
| Coast against desert interior | 1 | 0.33 | 0.11-0.65 | 0.69 | 0.12-1.95 | 0.68 | 0.21-1.35 |
| At least 300 m against lower | 61 | 0.68 | 0.49-0.91 | 0.48 | 0.42-0.52 | 0.60 | 0.49-0.79 |
| At least 600 m against under 600 m | 0 | nan | nan-nan | nan | nan-nan | nan | nan-nan |
| North-east higher ground against lower land | 36 | 0.57 | 0.31-0.95 | 0.29 | 0.16-0.51 | 0.39 | 0.24-0.72 |
| Southern plain against rest | 41 | 1.89 | 1.46-2.69 | 2.70 | 2.28-3.59 | 1.90 | 1.23-2.57 |
## Chance, sensitivity and power (test.py)

Moved outlines: north (real 0.58), south (1.97), north-east higher ground
(0.61) and southern plain (1.89) fit nowhere else inside the outline as drawn,
stated rather than a range invented. The one-cell coast outline fits in 134
other places: middle 0.80, 95 % range 0.43 to 2.19, maximum 3.21 reported
separately, 2 places as low as the real 0.39. Fake sets (2,000 each): coast
sets from the inland middle 0.81, 95 % range 0.42 to 2.27, maximum 3.21, 30 as
low as the real 0.39; higher grounds from the under-300 m cells middle 1.40
(1.27 to 1.52, maximum 1.60), all 2,000 busier than the real 0.69 against the
rest; north-east sets elevation-matched middle 0.75 (0.68 to 0.82, maximum
0.86), all busier than the real 0.61; southern-plain sets elevation-matched
middle 1.26 (1.07 to 1.45, maximum 1.59), none as high as the real 1.89. The
paired land-sea swap is one pair (land 0.088, paired sea 0.096 strokes per
km2 a year, ratio 0.91, all 2,000 swaps as large) and settles nothing.

Sensitivity, pooled: period halves hold in direction for every main
comparison - south 2.40 (2019-2022) then 1.68 (2023-2025), southern plain
2.17 then 1.68, north 0.37 then 0.78, eastern interior 0.38 then 0.78, higher
ground 0.58 then 0.76, north-east 0.40 then 0.73, coast against desert 0.24
then 0.41 (one cell), coast against sea 1.18 then 0.81 (one cell, flipping).
Regionally, the higher ground is level inside each region (north 1.04, centre
1.16, south 1.02, east 1.05; west 0.79) against 0.68 pooled, which is the
geography-confounding warning in the summary; the south stays busy in the west
(1.82) and the southern plain busy against the rest in the west (1.69) and
level against the few remaining southern cells (1.14, 41 against 8). Yearly
ratios are printed by `test.py` beside pooled and mean-of-yearly figures:
south above 1 in 6 of 7 years (0.95 in 2024), southern plain and deep south
7 of 7, north, eastern interior, higher ground and north-east above 1 only in
2024 (1.60, 1.64, 1.26, 1.54).

Power framing, recomputed from the counted strokes: the south holds 80,724
counted strokes against about 40,998 at parity with the rest; the north
33,845 against about 58,772 at parity. The higher ground holds 54,075 against
79,789 at parity and about 240,964 at Morocco's high-ground ratio (3.02),
214,634 at Tunisia's (2.69), 208,251 at Algeria's (2.61) and 147,611 at
Libya's (1.85), so a neighbour-sized height lead would have been seen many
times over. The one coast cell holds 442 against 1,348 at parity with the
desert interior, about 11,470 at Tunisia's coast/desert ratio (8.51), 7,628
at Algeria's (5.66), 11,631 at Libya's (8.63) and 1,267 at Morocco's (0.94);
against the sea it holds 442 against 485 at parity, about 301 at Egypt's
coast/sea ratio (0.62), 272 at Libya's (0.56), 470 at Tunisia's (0.97) and
461 at Morocco's (0.95) - one cell either way, so these say what a coast lead
would have needed, not that one is measured.

Counts behind the ratios: land 135 cells, 150,884 counted ground strokes,
0.226 strokes per km2 a year; south 49 cells, 80,724 strokes, 0.328; north 46,
33,845, 0.152; centre 40, 36,315, 0.183; desert interior 69, 91,926, 0.268;
southern plain 41, 69,003, 0.335; higher ground 61, 54,075, 0.181; north-east
36, 26,802, 0.154; coast 1, 442, 0.088; adjacent sea 1, 485, 0.096. No land
cell is empty in seven years and none holds under 100 strokes; the median
land cell holds 894, the busiest 0.714 strokes per km2 a year at 22.125 N,
13.125 W (mean elevation 282 m) and the quietest 0.068 at 21.375 N, 16.625 W.
Strokes by month: September 42.0 %, August 30.9 %, December 5.7 %, July 5.3 %,
under 1 % in each of January to March. By latitude band 21-22 N holds 30.9 %,
22-23 N 22.6 %, 26-27 N 21.1 % and 25-26 N only 1.3 % (the outline is narrow
there); by longitude 14.0-12.0 W holds 58.2 %.

Licence: FLASHMAP CC BY 4.0 in the Zenodo record and the file, CC BY-SA badge
in its README; the stricter share-alike reading is followed for anything made
from this data, as in Egypt, Libya, Tunisia, Algeria and Morocco. WGLC CC
BY-SA 4.0 followed (record field CC BY, text and README CC BY-SA). Elevation:
Copernicus DEM GLO-90, European Space Agency, free to use with attribution.
Borders: Natural Earth, public domain.
