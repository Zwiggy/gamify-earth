# Morocco: does lightning prefer the Atlantic or Mediterranean coast, the Rif and Atlas high ground, or the Sahara south?

Map source, regional totals: Regional-totals check (2026-12-30, French and Arabic: impacts de foudre par region, bilan foudre annuel, and Arabic for lightning count by region): the DGM runs a lightning detection network, but no lightning totals by region, for any year, were found; its annual climate reports give temperature and rainfall, not stroke counts. With no national regional totals to judge the two world grids, the map source stays FLASHMAP for the desert reason above, and WGLC stays the second network.
**In short:** settled first. The Rif and Atlas high ground is busy and the
southern desert plain is quiet, in both networks. Ground of at least 600 m gets
3.02 times the lower land (range 2.58-3.62, years resampled; WGLC 2.95 on the
same cells and years), with the bands rising every step against under 100 m -
100-300 m 1.41, 300-600 m 1.74, 600-1000 m 3.01, 1000-1500 m 4.64, 1500-2000 m
5.67 and at least 2000 m 7.68 - so no pooled figure is hiding one tall subset.
The Atlas pooled (Middle and High Atlas) gets 3.88 times the lower land
(3.23-4.55; WGLC 3.12), the Middle Atlas 4.94 (WGLC 4.23), the High Atlas 2.98
(WGLC 2.17) and the Rif 3.25 (WGLC 4.05), all above 1 in 7 of 7 years - with a
seasonal reversal: in winter the high ground is level to quiet (0.71; WGLC 0.61,
both ranges spanning 1) and the Atlas level (0.93; WGLC 0.76), and the lead is
spring to autumn. Land north of 33.0 N gets 2.06 times the rest (1.64-2.69;
WGLC 2.62), the centre 30.0-33.0 N 1.50 (WGLC 1.50), and the south under
30.0 N 0.31 times the rest (0.22-0.39; WGLC 0.21) in every season and year, the
southern plain 0.37 (WGLC 0.25). The coast as a whole is quiet against the
inland, 0.43 (0.34-0.54; WGLC 0.67), because the inland holds the Atlas: the
Atlantic coast gets 0.31 against the inland (WGLC 0.51), and only in winter is
the coast busier than the inland (2.12; WGLC 2.09), against 0.24 in summer
(WGLC 0.29).

The rest is not settled. The coast against the desert interior is the
contradicting case, named here rather than buried: in this network it is level,
0.94 (0.69-1.40, spanning 1; mean of yearly ratios 1.29, above 1 in 3 of 7
years, period halves 1.24 then 0.78), but WGLC puts the coast at 2.07 times the
desert interior on the same cells and years and 2.56 on its longer 2010-2025
record. WGLC's weight is this: it counts cloud and ground together yet counts
only 0.18 times FLASHMAP's ground strokes alone here, and only 0.10 to 0.15 in
the south, so it hears the desert interior far worse than the coast and its
coast-against-desert figure runs large for that reason. Either way Morocco is
not Tunisia (8.51), Algeria (5.66) or Libya (8.63) on this comparison: the
coast holds 51,012 counted strokes, about 54,157 at the desert's density and
about 460,879 at Tunisia's ratio. Its season split is settled in this network
(coast busier in winter and spring, 4.36 and 2.59, quieter in summer, 0.50),
but WGLC does not repeat the summer and autumn quiet (1.36 and 1.37), so the
all-year figure rests on neither network alone and is not settled. The
Mediterranean coast against the inland is likewise not settled (0.99 here,
range spanning 1, against WGLC's 1.48 and 2.01 on the longer record; 15 cells).
Coast land against the sea beside it leans to the sea but is not settled all
year: 0.95 here (0.84-1.06) and 0.77 in WGLC (0.65-0.90; longer record 0.75),
the Atlantic coast 1.06 here against WGLC's 0.88 and 0.74 longer, the
Mediterranean coast 0.89 against 0.70; the season split is settled in both
(sea busier in winter, 0.70 and 0.68, land busier in summer, 1.51 and 1.65,
the Atlantic summer shore 2.81 and 4.23). That is nearer Tunisia's level shore
(0.97) and Algeria's (0.93) than Egypt's (0.62) or Libya's (0.56) in this
network, and nearer Egypt's in WGLC - so the size is network-dependent. The
Anti-Atlas is not settled all year: 1.14 against the lower land here
(0.82-1.48, spanning 1, above 1 in 4 of 7 years) and 0.66 in WGLC (0.77 on the
longer record), although its season is settled in both (busy in summer, 1.91
and 1.52, quiet in winter and spring, 0.48 and 0.70 here) and it leans busy
against the rest of the south (1.39; WGLC 1.12, both ranges spanning or
touching 1). The deep south, under 27.0 N, leans busy against the rest of the
south in this network (1.53, 1.09-2.41, above 1 in 6 of 7 years) but WGLC's
ranges span 1 on the same years (2.29, 0.99-4.64) and the longer record
(1.28, 0.61-2.44), and one year, 2022 at 4.61, carries much of it - leaning,
not settled. The named ranges pooled are settled busy against the lower land
(3.09; WGLC 2.57), but elevation-matched fake range sets are busier still
(middle 2.19 against the real 1.98 against the rest), so height, not the named
place beyond its height, is what is shown - except the Atlas pooled, whose
matched fakes reach the real figure in only 58 of 2,000 sets.

**Method:** four questions, all picked from the geography before any Morocco
group figures were looked at, boxes and thresholds fixed in advance and stated
in `test.py`. The data is FLASHMAP ground strokes per day on 0.25 degree cells
(about 28 km north-south and 23 to 26 km east-west), 2019-2025, lat/lon read as
south-west cell corners, and the test runs on those native quarter-degree cells
(869 land cells), not on the finer 0.1 degree grid.csv, whose blocks only share
the same counts out. Nothing here can see a mast, a peak or a town; the minimum
feature these cells can show is a coast, a range or a desert region tens of
kilometres wide. A cell counts as Morocco if its centre is inside the repo
border outline, taken exactly as drawn: that outline is one ring of 366 points
running 21.42 to 35.93 N and 17.0 W to 1.07 W, so it includes most of Western
Sahara, which the repo also draws as its own overlapping EH outline (20.81 to
27.66 N); the southernmost EH ground south of the MA ring is not in this grid,
no cell was added by hand, and none of this says anything about who should
govern anywhere. Its height is the mean of the 0.1 degree cells of
`elevation.csv` whose centres lie in it, and 860 of the 869 land cells have a
height that way. (1) The coast against the inland and against the sea beside
it: a coast cell is a land cell with a sea cell among its four neighbours (sea
is inside no outline that reaches this box - Morocco, Western Sahara, Algeria,
Spain, Mauritania and Mali - and connected to the edge of the box; all 1,482
such cells are sea, so no inland sliver is counted as sea), Mediterranean coast
at centre at least 35.0 N and at least 6.0 W (15 cells), Atlantic coast the
rest (68 cells). Each coast cell is paired with its first sea neighbour to the
north, east, south or west, in that order, and the swap control flips each
pair's land-minus-sea difference at random. (2) The Sahara against the rest:
south of 30.0 N (369 cells), the deep south south of 27.0 N (204), the centre
30.0-33.0 N (304), the north at least 33.0 N (196), the desert interior (south
of 30.0 N, not coast, mean elevation under 1000 m, 312 cells) and the southern
plain (the same under 600 m, 298); the coast is also compared with the desert
interior, as in Tunisia, Algeria, Libya and Egypt. (3) The high ground by
elevation band, each band separate, pooled at least 600 m (367 cells), at
least 1000 m (245) and at least 1500 m (89), and named ranges in boxes fixed
in advance, each against the lower land (mean elevation under 600 m) and
pooled: the Rif (34.5-36.0 N, 6.0-2.0 W, at least 600 m, 19 cells), the Middle
Atlas (32.5-34.5 N, 6.5-3.5 W, at least 1000 m, 48), the High Atlas
(30.5-32.5 N, 10.0-6.0 W, at least 1000 m, 55), those two pooled as the Atlas
(103), the Anti-Atlas (29.0-30.75 N, 10.5-7.0 W, at least 600 m, 45), and all
four named ranges pooled (163). (4) The southern plain against the rest, and
the deep south against the rest of the south. Groups overlap (all 163 range
cells are high cells, 298 plain cells are desert interior, 23 deep-south cells
are coast, 4 coast cells are high, 40 south cells are coast); no two elevation
bands overlap, so no stroke is counted twice there. Each comparison is pooled
and as a mean of yearly ratios, because grouping can flip a result, with the
years above 1 counted. The ranges (95 %) come from resampling whole storm days
(2,557 days; the daily data's own clusters, since strokes arrive in storms),
and separately whole years and whole months, 2,000 times each. Seasonal,
period-half and regional splits are shown for the main comparisons. Chance:
the Rif, High Atlas, Anti-Atlas and southern-plain outlines are moved to every
other place they fit inside the country (the south and coast outlines fit
nowhere else, stated rather than a range invented), with the 95 % range and
the maximum reported separately; fake coast and southern-plain sets are
same-size sets matched on broad elevation bands, fake range, Atlas and High
Atlas sets are elevation-matched sets from all the land (they hold the highest
cells), and fake high grounds are drawn from the cells under 600 m. `test.py`
does all of it on FLASHMAP; `second.py` repeats every comparison in WGLC on
the same cells and years and on WGLC's longer 2010-2025 record. WGLC counts
0.18 times FLASHMAP's ground strokes alone although it counts cloud and ground
together, and it hears the south worst (0.10 at 27.0-30.0 N and 0.15 south of
27.0 N against 0.21 north of 33.0 N), so its coast-against-desert figure runs
larger; the two rank the 869 cells alike (rank correlation 0.89) but put their
busiest cell in different places (below), and where they do not agree, the
claim is marked not settled above. September holds 26.2 % of the grid's
strokes and August 20.3 %, so all months are used; a single-season grid would
miss the winter coast or the summer Atlas.

| Cells | Cells | Strokes per km2 a year | Other cells | Strokes per km2 a year | Times the other cells | Range, storm days resampled | Range, years resampled | Range, months resampled |
|---|---|---|---|---|---|---|---|---|
| **Coast, against the inland** | 83 | 0.132 | 786 | 0.309 | 0.43 | 0.35-0.51 | 0.34-0.54 | 0.31-0.58 |
| Atlantic coast, against the inland | 68 | 0.095 | 786 | 0.309 | 0.31 | 0.25-0.38 | 0.24-0.39 | 0.22-0.43 |
| Mediterranean coast, against the inland | 15 | 0.307 | 786 | 0.309 | 0.99 | 0.76-1.27 | 0.78-1.35 | 0.70-1.41 |
| **Coast land cells, against the adjacent sea** | 83 | 0.132 | 84 | 0.139 | 0.95 | 0.82-1.08 | 0.84-1.06 | 0.82-1.10 |
| Atlantic coast, against its adjacent sea | 68 | 0.095 | 67 | 0.090 | 1.06 | 0.91-1.23 | 0.92-1.16 | 0.90-1.30 |
| Mediterranean coast, against its adjacent sea | 15 | 0.307 | 17 | 0.345 | 0.89 | 0.68-1.16 | 0.72-1.20 | 0.68-1.17 |
| Coast against inland, December to February | 83 | 0.029 | 786 | 0.013 | 2.12 | 1.36-2.87 | 1.57-4.11 | 1.23-3.37 |
| Coast against adjacent sea, December to February | 83 | 0.029 | 84 | 0.041 | 0.70 | 0.51-0.92 | 0.48-0.93 | 0.51-0.91 |
| Atlantic coast against adjacent sea, December to February | 68 | 0.023 | 67 | 0.031 | 0.76 | 0.57-0.90 | 0.58-0.84 | 0.61-0.85 |
| Mediterranean coast against adjacent sea, December to February | 15 | 0.055 | 17 | 0.082 | 0.67 | 0.41-1.11 | 0.30-1.67 | 0.36-1.35 |
| Coast against inland, March to May | 83 | 0.028 | 786 | 0.061 | 0.47 | 0.35-0.61 | 0.30-0.70 | 0.29-0.71 |
| Coast against adjacent sea, March to May | 83 | 0.028 | 84 | 0.029 | 0.99 | 0.79-1.22 | 0.77-1.26 | 0.78-1.25 |
| Atlantic coast against adjacent sea, March to May | 68 | 0.021 | 67 | 0.023 | 0.91 | 0.69-1.18 | 0.70-1.22 | 0.69-1.22 |
| Mediterranean coast against adjacent sea, March to May | 15 | 0.065 | 17 | 0.053 | 1.22 | 0.96-1.58 | 0.98-1.55 | 1.01-1.55 |
| Coast against inland, June to August | 83 | 0.028 | 786 | 0.120 | 0.24 | 0.17-0.32 | 0.16-0.37 | 0.15-0.36 |
| Coast against adjacent sea, June to August | 83 | 0.028 | 84 | 0.019 | 1.51 | 1.13-2.12 | 1.08-2.28 | 1.14-2.09 |
| Atlantic coast against adjacent sea, June to August | 68 | 0.016 | 67 | 0.006 | 2.81 | 2.06-4.04 | 2.23-3.56 | 2.18-3.58 |
| Mediterranean coast against adjacent sea, June to August | 15 | 0.090 | 17 | 0.074 | 1.21 | 0.83-1.86 | 0.90-2.07 | 0.89-1.92 |
| Coast against inland, September to November | 83 | 0.047 | 786 | 0.115 | 0.41 | 0.29-0.55 | 0.30-0.56 | 0.25-0.78 |
| Coast against adjacent sea, September to November | 83 | 0.047 | 84 | 0.051 | 0.91 | 0.67-1.22 | 0.69-1.19 | 0.69-1.20 |
| Atlantic coast against adjacent sea, September to November | 68 | 0.036 | 67 | 0.031 | 1.15 | 0.87-1.57 | 0.79-1.68 | 0.84-1.76 |
| Mediterranean coast against adjacent sea, September to November | 15 | 0.098 | 17 | 0.136 | 0.72 | 0.41-1.26 | 0.39-1.33 | 0.41-1.27 |
| **South of 30.0 N, against the rest** | 369 | 0.131 | 500 | 0.418 | 0.31 | 0.24-0.41 | 0.22-0.39 | 0.22-0.41 |
| Deep south, south of 27.0 N, against the rest | 204 | 0.154 | 665 | 0.337 | 0.46 | 0.34-0.61 | 0.32-0.57 | 0.29-0.63 |
| Deep south, against the rest of the south | 204 | 0.154 | 165 | 0.101 | 1.53 | 1.12-2.05 | 1.09-2.41 | 0.99-2.40 |
| Centre, 30.0 to 33.0 N, against the rest | 304 | 0.374 | 565 | 0.249 | 1.50 | 1.31-1.72 | 1.17-1.97 | 1.28-1.80 |
| North, at least 33.0 N, against the rest | 196 | 0.489 | 673 | 0.238 | 2.06 | 1.77-2.41 | 1.64-2.69 | 1.69-2.58 |
| North against centre | 196 | 0.489 | 304 | 0.374 | 1.31 | 1.13-1.51 | 1.01-1.78 | 1.09-1.60 |
| Centre against south | 304 | 0.374 | 369 | 0.131 | 2.86 | 2.21-3.67 | 2.20-4.12 | 2.18-4.10 |
| **Coast, against the desert interior** | 83 | 0.132 | 312 | 0.140 | 0.94 | 0.71-1.26 | 0.69-1.40 | 0.64-1.52 |
| Atlantic coast, against the desert interior | 68 | 0.095 | 312 | 0.140 | 0.68 | 0.52-0.92 | 0.52-0.97 | 0.47-1.14 |
| Mediterranean coast, against the desert interior | 15 | 0.307 | 312 | 0.140 | 2.20 | 1.51-3.11 | 1.54-3.51 | 1.36-3.85 |
| South against rest, December to February | 369 | 0.006 | 500 | 0.022 | 0.28 | 0.05-0.80 | 0.04-0.45 | 0.04-0.54 |
| Coast against desert interior, December to February | 83 | 0.029 | 312 | 0.007 | 4.36 | 1.53-29.27 | 2.29-54.55 | 2.55-42.72 |
| South against rest, March to May | 369 | 0.011 | 500 | 0.094 | 0.12 | 0.06-0.19 | 0.06-0.22 | 0.05-0.24 |
| Coast against desert interior, March to May | 83 | 0.028 | 312 | 0.011 | 2.59 | 1.69-4.50 | 1.78-4.50 | 1.50-5.38 |
| South against rest, June to August | 369 | 0.053 | 500 | 0.156 | 0.34 | 0.23-0.49 | 0.24-0.45 | 0.21-0.49 |
| Coast against desert interior, June to August | 83 | 0.028 | 312 | 0.057 | 0.50 | 0.33-0.77 | 0.36-0.85 | 0.30-1.01 |
| South against rest, September to November | 369 | 0.060 | 500 | 0.146 | 0.41 | 0.26-0.63 | 0.21-0.59 | 0.20-0.63 |
| Coast against desert interior, September to November | 83 | 0.047 | 312 | 0.066 | 0.71 | 0.45-1.14 | 0.53-1.30 | 0.38-1.77 |
| At least 2000 m, against under 100 m | 26 | 0.820 | 60 | 0.107 | 7.68 | 5.76-10.52 | 5.43-10.12 | 4.87-11.56 |
| 1500 to 2000 m, against under 100 m | 63 | 0.606 | 60 | 0.107 | 5.67 | 4.31-7.68 | 4.46-7.27 | 3.73-8.54 |
| 1000 to 1500 m, against under 100 m | 156 | 0.495 | 60 | 0.107 | 4.64 | 3.55-6.38 | 4.00-5.71 | 3.07-6.84 |
| 600 to 1000 m, against under 100 m | 122 | 0.321 | 60 | 0.107 | 3.01 | 2.33-3.99 | 2.48-4.22 | 2.07-4.43 |
| 300 to 600 m, against under 100 m | 198 | 0.185 | 60 | 0.107 | 1.74 | 1.36-2.24 | 1.48-2.21 | 1.23-2.41 |
| 100 to 300 m, against under 100 m | 235 | 0.150 | 60 | 0.107 | 1.41 | 1.09-1.83 | 1.15-1.60 | 0.97-1.98 |
| **At least 600 m, pooled, against under 600 m** | 367 | 0.480 | 493 | 0.159 | 3.02 | 2.51-3.60 | 2.58-3.62 | 2.47-3.75 |
| At least 1000 m, pooled, against under 1000 m | 245 | 0.558 | 615 | 0.190 | 2.94 | 2.56-3.41 | 2.51-3.32 | 2.49-3.41 |
| At least 1500 m, pooled, against under 1500 m | 89 | 0.668 | 771 | 0.250 | 2.67 | 2.39-2.97 | 2.11-3.01 | 2.32-3.01 |
| Rif, against the lower land | 19 | 0.516 | 493 | 0.159 | 3.25 | 2.49-4.19 | 2.47-4.66 | 2.44-4.32 |
| Middle Atlas, against the lower land | 48 | 0.784 | 493 | 0.159 | 4.94 | 4.03-5.95 | 4.22-6.00 | 3.92-6.25 |
| High Atlas, against the lower land | 55 | 0.474 | 493 | 0.159 | 2.98 | 2.42-3.65 | 2.01-4.05 | 2.30-3.86 |
| **Atlas pooled, against the lower land** | 103 | 0.616 | 493 | 0.159 | 3.88 | 3.21-4.66 | 3.23-4.55 | 3.12-4.85 |
| Anti-Atlas, against the lower land | 45 | 0.181 | 493 | 0.159 | 1.14 | 0.92-1.42 | 0.82-1.48 | 0.83-1.48 |
| Anti-Atlas, against the rest of the south | 45 | 0.181 | 345 | 0.130 | 1.39 | 1.08-1.83 | 1.01-2.06 | 1.01-1.98 |
| **Named ranges pooled, against the lower land** | 163 | 0.490 | 493 | 0.159 | 3.09 | 2.59-3.66 | 2.56-3.69 | 2.50-3.80 |
| Named ranges pooled, against all the rest | 163 | 0.490 | 706 | 0.247 | 1.98 | 1.78-2.18 | 1.77-2.21 | 1.76-2.27 |
| At least 600 m against lower, December to February | 367 | 0.012 | 493 | 0.017 | 0.71 | 0.44-1.15 | 0.59-1.08 | 0.41-1.72 |
| Atlas against lower land, December to February | 103 | 0.016 | 493 | 0.017 | 0.93 | 0.52-1.66 | 0.44-1.30 | 0.47-2.61 |
| Rif against lower land, December to February | 19 | 0.018 | 493 | 0.017 | 1.07 | 0.54-2.06 | 0.61-2.32 | 0.55-2.61 |
| Anti-Atlas against lower land, December to February | 45 | 0.008 | 493 | 0.017 | 0.48 | 0.18-1.05 | 0.16-0.88 | 0.17-1.32 |
| At least 600 m against lower, March to May | 367 | 0.100 | 493 | 0.027 | 3.66 | 2.86-4.75 | 2.52-4.57 | 2.48-5.24 |
| Atlas against lower land, March to May | 103 | 0.135 | 493 | 0.027 | 4.91 | 3.71-6.54 | 3.45-6.05 | 3.25-7.04 |
| Rif against lower land, March to May | 19 | 0.150 | 493 | 0.027 | 5.48 | 3.48-8.03 | 2.68-8.26 | 3.19-8.15 |
| Anti-Atlas against lower land, March to May | 45 | 0.019 | 493 | 0.027 | 0.70 | 0.36-1.17 | 0.24-1.26 | 0.30-1.22 |
| At least 600 m against lower, June to August | 367 | 0.195 | 493 | 0.051 | 3.79 | 2.82-5.07 | 2.99-4.72 | 2.98-5.22 |
| Atlas against lower land, June to August | 103 | 0.276 | 493 | 0.051 | 5.38 | 3.94-7.18 | 4.16-6.71 | 4.10-7.69 |
| Rif against lower land, June to August | 19 | 0.205 | 493 | 0.051 | 3.98 | 2.43-5.98 | 2.58-6.32 | 2.59-6.64 |
| Anti-Atlas against lower land, June to August | 45 | 0.098 | 493 | 0.051 | 1.91 | 1.36-2.56 | 1.18-2.80 | 1.17-2.84 |
| At least 600 m against lower, September to November | 367 | 0.172 | 493 | 0.063 | 2.75 | 1.96-3.84 | 2.08-3.82 | 1.89-3.92 |
| Atlas against lower land, September to November | 103 | 0.189 | 493 | 0.063 | 3.02 | 2.18-4.24 | 2.47-3.89 | 2.10-4.22 |
| Rif against lower land, September to November | 19 | 0.143 | 493 | 0.063 | 2.28 | 1.44-3.56 | 1.40-3.94 | 1.33-3.87 |
| Anti-Atlas against lower land, September to November | 45 | 0.055 | 493 | 0.063 | 0.88 | 0.59-1.23 | 0.44-1.27 | 0.52-1.21 |
| Southern plain, against the rest | 298 | 0.141 | 571 | 0.375 | 0.37 | 0.28-0.49 | 0.25-0.47 | 0.25-0.50 |
| Southern plain against rest, December to February | 298 | 0.007 | 571 | 0.019 | 0.35 | 0.04-1.01 | 0.03-0.57 | 0.03-0.67 |
| Deep south against rest of south, December to February | 204 | 0.010 | 165 | 0.002 | 6.26 | 0.34-17.24 | 0.05-16.24 | 0.09-27.33 |
| Southern plain against rest, March to May | 298 | 0.011 | 571 | 0.083 | 0.13 | 0.07-0.22 | 0.06-0.26 | 0.05-0.26 |
| Deep south against rest of south, March to May | 204 | 0.015 | 165 | 0.006 | 2.51 | 1.05-5.03 | 0.88-5.70 | 0.69-5.84 |
| Southern plain against rest, June to August | 298 | 0.056 | 571 | 0.141 | 0.40 | 0.26-0.58 | 0.27-0.52 | 0.22-0.57 |
| Deep south against rest of south, June to August | 204 | 0.054 | 165 | 0.053 | 1.03 | 0.67-1.53 | 0.83-1.26 | 0.55-1.40 |
| Southern plain against rest, September to November | 298 | 0.067 | 571 | 0.131 | 0.51 | 0.32-0.78 | 0.25-0.73 | 0.24-0.77 |
| Deep south against rest of south, September to November | 204 | 0.075 | 165 | 0.041 | 1.84 | 1.08-3.06 | 0.91-5.01 | 0.83-4.91 |
The second network, on the same 869 quarter-degree cells (`second.py`; ranges
resample whole years). FLASHMAP is the map network; WGLC is the check, and its
longer record is shown so seven FLASHMAP years cannot hide a longer-run pattern:

| Comparison | Cells | FLASHMAP 2019-2025 | Range, years | WGLC same cells and years | Range, years | WGLC 2010-2025 | Range, years |
|---|---|---|---|---|---|---|---|
| Coast against inland | 83 | 0.43 | 0.34-0.54 | 0.67 | 0.51-0.82 | 0.84 | 0.64-1.11 |
| Atlantic coast against inland | 68 | 0.31 | 0.25-0.39 | 0.51 | 0.36-0.62 | 0.59 | 0.43-0.80 |
| Mediterranean coast against inland | 15 | 0.99 | 0.77-1.35 | 1.48 | 1.13-1.93 | 2.01 | 1.52-2.87 |
| Coast land against adjacent sea | 83 | 0.95 | 0.84-1.06 | 0.77 | 0.65-0.90 | 0.75 | 0.69-0.82 |
| Atlantic coast against adjacent sea | 68 | 1.06 | 0.92-1.17 | 0.88 | 0.72-1.03 | 0.74 | 0.64-0.86 |
| Mediterranean coast against adjacent sea | 15 | 0.89 | 0.72-1.20 | 0.70 | 0.51-1.10 | 0.83 | 0.67-1.03 |
| South of 30.0 N against rest | 369 | 0.31 | 0.22-0.39 | 0.21 | 0.10-0.35 | 0.21 | 0.14-0.30 |
| Deep south against rest | 204 | 0.46 | 0.32-0.58 | 0.36 | 0.12-0.68 | 0.30 | 0.15-0.46 |
| Deep south against rest of south | 204 | 1.53 | 1.09-2.40 | 2.29 | 0.99-4.64 | 1.28 | 0.61-2.44 |
| Centre against rest | 304 | 1.50 | 1.17-1.95 | 1.50 | 1.06-1.96 | 1.32 | 1.06-1.62 |
| North against rest | 196 | 2.06 | 1.66-2.79 | 2.62 | 2.14-3.04 | 2.95 | 2.57-3.32 |
| Coast against desert interior | 83 | 0.94 | 0.71-1.40 | 2.07 | 1.37-3.88 | 2.56 | 1.87-3.78 |
| At least 600 m against lower | 367 | 3.02 | 2.57-3.58 | 2.95 | 2.05-4.16 | 2.63 | 2.04-3.37 |
| At least 1000 m against lower | 245 | 2.94 | 2.51-3.32 | 2.77 | 2.12-3.50 | 2.51 | 2.08-3.05 |
| At least 1500 m against lower | 89 | 2.67 | 2.16-3.01 | 2.10 | 1.56-2.58 | 2.01 | 1.72-2.31 |
| Rif against lower land | 19 | 3.25 | 2.46-4.58 | 4.05 | 2.19-6.34 | 3.72 | 2.63-4.97 |
| Middle Atlas against lower land | 48 | 4.94 | 4.22-5.91 | 4.23 | 2.89-6.46 | 3.96 | 3.10-5.16 |
| High Atlas against lower land | 55 | 2.98 | 2.01-4.00 | 2.17 | 1.32-3.27 | 1.94 | 1.44-2.59 |
| Atlas pooled against lower land | 103 | 3.88 | 3.26-4.59 | 3.12 | 2.17-4.48 | 2.87 | 2.25-3.71 |
| Anti-Atlas against lower land | 45 | 1.14 | 0.82-1.47 | 0.66 | 0.42-1.05 | 0.77 | 0.55-1.01 |
| Anti-Atlas against rest of south | 45 | 1.39 | 1.01-2.07 | 1.12 | 0.60-2.67 | 1.44 | 0.88-2.41 |
| Named ranges pooled against lower land | 163 | 3.09 | 2.56-3.65 | 2.57 | 1.71-3.80 | 2.42 | 1.88-3.04 |
| Southern plain against rest | 298 | 0.37 | 0.27-0.47 | 0.25 | 0.11-0.44 | 0.24 | 0.15-0.35 |
Per claim, settled, leaning or not settled, with the coarse-cell context (869
quarter-degree cells in all; the second network is on the same cells, so there
is no coarser-repeat excuse here - where WGLC's range spans 1 or points the
other way, that is said):

- **High ground, Atlas and Rif busy: settled, with the winter qualifier.**
  At least 600 m 3.02 pooled, 3.29 mean of yearly ratios, above 1 in 7 of 7
  years; the bands rise with height against under 100 m (100-300 m 1.41,
  300-600 m 1.74, 600-1000 m 3.01, 1000-1500 m 4.64, 1500-2000 m 5.67, at
  least 2000 m 7.68 on 26 cells), so the pooled figure is not one tall subset
  hiding. WGLC bands agree above 600 m (2.06, 3.23, 3.07, 3.94) but put the
  two low bands at level (0.89 and 1.05, ranges spanning 1), so the low-band
  steps are this network's reading, not settled. Middle Atlas 4.94, High
  Atlas 2.98, Rif 3.25 separately, Atlas pooled 3.88, above 1 in 7 of 7 years
  each; WGLC 4.23, 2.17, 4.05 and 3.12. Winter is the exception in both
  networks (high 0.71 and 0.61, Atlas 0.93 and 0.76, all spanning 1); spring
  to autumn the Atlas is 4.91, 5.38 and 3.02. Within regions the high lead is
  2.56 in the north and 2.39 in the centre but 1.09 in the south, where the
  high cells are Anti-Atlas; the Atlas lead is 3.38 in the north and 2.82 in
  the centre. Fake high grounds from the under-600 m cells reach at most 0.43
  (middle 0.41) against the real 3.01 against the rest, and elevation-matched
  fake Atlas sets reach the real 2.47 in only 58 of 2,000 (middle 2.30, 95 %
  range 2.13-2.48, maximum 2.63, range and maximum separate) - but matched
  fake range sets (middle 2.19, real 1.98) and fake High Atlas sets (middle
  2.22, real 1.69) are busier than the real ones, because matched high cells
  elsewhere are mostly Middle Atlas and Rif, and moved Rif and High Atlas
  outlines do as well in 80 of 173 and 124 of 172 other places (middles 1.73
  and 2.15, maxima 2.86 and 2.93): height is settled, a named range beating
  other ground of the same height is shown only for the Atlas pooled. Power:
  the high cells hold 806,290 counted strokes; at parity with the lower land
  they would hold about 266,863, at Libya's high-ground ratio of 1.85 about
  493,697, at Algeria's 2.61 about 696,513 and at Tunisia's 2.69 about
  717,862 - Morocco's high ground sits above all three neighbours in this
  network, and the Atlas would hold about 376,678 at Algeria's Atlas ratio of
  5.03 against the 290,843 counted, and about 98,101 at Spain's pooled-peaks
  ratio of 1.31. Spain across the strait has pooled peaks at 1.31 in its own
  test, far under the Atlas figure here.
- **North and centre busy, south and plain quiet: settled.** North against
  rest 2.06 pooled, 2.36 mean of yearly ratios, above 1 in 7 of 7 years
  (north against centre 1.31, centre against south 2.86); south against rest
  0.31 pooled, 0.29 mean, above 1 in 0 of 7 years, and 0.28, 0.12, 0.34 and
  0.41 by season. WGLC repeats both (2.62 and 0.21; longer record 2.95 and
  0.21). The south holds 234,453 counted strokes on 44.0 % of the land area;
  at the rest's density it would hold about 748,731, so its quiet is
  measured, not missing. The period halves differ in size (south 0.24 in
  2019-2022, 0.38 in 2023-2025) but never in direction. The southern plain is
  0.37 pooled, 0.35 mean, 0 of 7 years, WGLC 0.25; every broad-elevation-
  matched fake plain set from all the land is higher (middle 0.43, maximum
  0.47), and its outline fits in only one other place inside Morocco (0.33),
  so the plain is quieter than low ground elsewhere, not just low. Algeria
  across the eastern border has its north at 5.02 and its south at 0.24 in
  its test, Tunisia's north 3.50 and south 0.14: Morocco's north-south
  contrast is the gentlest of the three in this network, because its far
  south is busier than theirs (below).
- **Coast quiet against the inland, winter coast busy: settled, with the
  geography qualifier.** Coast against inland 0.43 pooled, 0.45 mean of
  yearly ratios, above 1 in 0 of 7 years; WGLC 0.67, longer record 0.84
  (range spanning 1). Split by region it is 0.51 in the north, 0.22 in the
  centre and 0.34 in the south, and by season 2.12 in winter (WGLC 2.09),
  0.47 in spring, 0.24 in summer and 0.41 in autumn. Read it as: the shore
  beats the inland only when winter storms come off the sea and the Atlas is
  quiet; the rest of the year the inland ranges win. The Atlantic coast
  separately is 0.31 (WGLC 0.51), above 1 in 0 of 7 years. The Mediterranean
  coast is not settled: 0.99 pooled, 1.08 mean, above 1 in 2 of 7 years here,
  against WGLC's 1.48 and 2.01 longer, on 15 cells - in this network it is
  level with an inland that holds the Rif, in WGLC busier. Broad-elevation-
  matched fake coasts from the inland are all higher than the real 0.43
  against the rest (middle 0.56, 95 % range 0.49-0.64, maximum 0.69), so the
  coast is quieter than inland ground of the same broad height, not just low.
- **Coast against the desert interior: not settled, contradicting network
  named.** 0.94 pooled, 1.29 mean of yearly ratios - grouping flips the sign
  of the lead, which is itself the warning - above 1 in 3 of 7 years, halves
  1.24 then 0.78; WGLC 2.07 on the same years and 2.56 longer. The
  contradicting network is WGLC and its weight is stated in the opening: it
  counts cloud and ground together yet counts only 0.18 times FLASHMAP's
  ground strokes, and 0.10 at 27.0-30.0 N where much of the desert interior
  sits, so it may simply not hear the desert storms that FLASHMAP counts -
  but on the evidence here no all-year coast-over-desert lead is settled, in
  this network or the second. The Atlantic coast against the desert is 0.68
  here (0.52-0.97) and the Mediterranean coast 2.20 (1.54-3.51), so the
  pooled level figure is a quiet Atlantic shore and a busy Mediterranean one
  averaged. By season in this network the coast leads in winter and spring
  (4.36 and 2.59; WGLC 2.80 and 3.01) and trails in summer and autumn (0.50
  and 0.71; WGLC 1.36 and 1.37, not repeated). Power: the coast holds 51,012
  counted strokes, about 54,157 at parity with the desert, about 306,530 at
  Algeria's coast/desert ratio of 5.66, about 460,879 at Tunisia's 8.51 and
  about 467,378 at Libya's 8.63 - Morocco's shore, mostly Atlantic and mostly
  desert-backed, is not its neighbours' Mediterranean shore in either
  network.
- **Coast against the sea beside it: leaning to the sea, not settled all
  year, season settled.** 0.95 pooled, 0.94 mean of yearly ratios, above 1
  in 2 of 7 years; WGLC 0.77 on the same years and 0.75 (0.69-0.82) on
  2010-2025. In 83 paired land-sea cells the land is busier in 43 and the
  sea in 40, ratio of means 0.96, and 1,020 of 2,000 random label swaps are
  as large as the observed difference; Atlantic pairs lean land (38 of 68,
  ratio 1.03) and Mediterranean pairs lean sea (5 of 15, ratio 0.87). By
  season both networks agree: sea busier in winter (0.70; WGLC 0.68), land
  busier in summer (1.51; WGLC 1.65), level in spring (0.99; WGLC 0.97). At
  Egypt's coast/sea ratio of 0.62 the coast would hold about 33,434 strokes
  and at Libya's 0.56 about 30,198; it holds 51,012, about 53,926 at parity
  and about 52,308 at Tunisia's 0.97 - in this network Morocco's shore is
  Tunisia's and Algeria's level shore, in WGLC it is nearer Egypt's, and that
  disagreement is why the size is not settled.
- **Anti-Atlas: not settled all year, season settled.** 1.14 pooled, 1.17
  mean of yearly ratios, above 1 in 4 of 7 years, halves 1.13 then 1.15;
  WGLC 0.66 and 0.77 on the longer record. Against the rest of the south it
  leans busy in both (1.39; WGLC 1.12, longer 1.44, ranges spanning or
  touching 1). Its season is settled in both: quiet in winter and spring
  (0.48 and 0.70; WGLC 0.27 and 0.68) and busy in summer (1.91; WGLC 1.52),
  level in autumn (0.88; WGLC 0.78). Chance agrees with caution: 224 of 231
  moved Anti-Atlas outlines do as well against the rest (middle 1.98, 95 %
  range 0.55-2.86, maximum 2.99, range and maximum separate), because most
  other places the outline fits are in the busy north. Power: the Anti-Atlas
  holds 38,182 counted strokes, about 33,485 at parity with the lower land
  and about 61,947 at Libya's high-ground ratio of 1.85 - just above parity,
  which is exactly the not-settled reading. It is the one named range here
  that does not share the Atlas lead, and the map's dark band south of the
  High Atlas is that result.
- **Deep south: leaning busy against the rest of the south, not settled.**
  1.53 pooled against the rest of the south, 1.79 mean of yearly ratios,
  above 1 in 6 of 7 years, but the yearly ratios run 1.15, 0.85, 1.36, 4.61,
  1.45, 1.01 and 2.10, so 2022 carries much of it; WGLC 2.29 (0.99-4.64) on
  the same years and 1.28 (0.61-2.44) longer, both spanning 1. Against the
  whole rest of the country the deep south is settled quiet (0.46; WGLC
  0.36). By season its lead over the rest of the south is autumn and winter
  in this network (1.84 and 6.26) with ranges so wide (0.91-5.01 and
  0.05-16.24, years resampled) that no seasonal figure is settled either;
  in summer it is level (1.03). The far south inside the outline as drawn is
  busier than the desert plain north of it in most years in this network,
  and that is as far as the evidence goes.

The busiest cell centre is 33.375 N, 4.875 W in the Middle Atlas (1.368
strokes per km2 a year, mean elevation 1798 m) in FLASHMAP; WGLC puts its
busiest cell at the same latitude but further east, 33.375 N, 2.375 W (0.225),
so the brightest square is not settled between networks, although the ranking
of all 869 cells is alike (0.89). The quietest cell is 27.875 N, 12.875 W on
the Atlantic side of the south (0.005). By latitude band, 32-33 N and 33-34 N
hold 22.5 % of strokes each and 31-32 N 15.0 %, against 1.4-3.3 % in each band
south of 30 N; by longitude, 6-4 W holds 31.4 % and 16-14 W, the far southern
coast, 7.8 %. Counted strokes by year run from 91,759 in 2020 to 275,774 in
2024, with 2024 and 2025 far above the earlier years, so the storm-day and
year ranges, not the stroke count, are the honest uncertainty, and the
period splits above are read with that in mind. Elevation is from the
Copernicus DEM GLO-90 (European Space Agency, free to use with attribution),
averaged over each 0.1 degree cell and then over the quarter-degree cells;
borders are Natural Earth, taken as drawn. Licence: FLASHMAP CC BY 4.0 in the
record and file, CC BY-SA badge in its README, stricter reading followed;
WGLC CC BY-SA 4.0 followed (record field CC BY, text and README CC BY-SA).
