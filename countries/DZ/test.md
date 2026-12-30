# Algeria: does lightning prefer the Mediterranean coast, the Atlas, Aures and Hoggar high ground, or the Sahara?

Map source, regional totals: Regional-totals check (2026-12-30, French and Arabic: impacts de foudre par wilaya, bilan annuel foudre, and Arabic for lightning count by wilaya): ONM publishes thunderstorm warnings by wilaya, but no lightning totals by wilaya or region, for any year, were found. With no national regional totals to judge the two world grids, the map source stays FLASHMAP for the desert reason above, and WGLC stays the second network.
**In short:** settled first. The Atlas north is busy and the Sahara south of it is
quiet, in both networks. Land north of 35.0 N gets 5.02 times the rest of the
country (range 3.63-7.38, years resampled; WGLC 8.38 on the same cells and years,
the larger figure because WGLC hears the desert worse, below), the Atlas pooled -
Tell Atlas, Saharan Atlas and Aures - gets 5.03 times the lower land (4.02-6.71;
WGLC 6.89), with the Aures highest at 7.90 (WGLC 14.92), the Tell Atlas 6.12
(WGLC 8.31) and the Saharan Atlas 4.00 (WGLC 4.57), and ground of at least 600 m
gets 2.61 times the lower land (2.36-3.10; WGLC 2.99) with the bands rising to
1000-1500 m. South of 32.0 N gets 0.24 times the rest (0.15-0.33; WGLC 0.13), in
every season and every year, and the two Grand Ergs pooled get 0.37 (0.29-0.45;
WGLC 0.49). The coast gets 3.38 times the inland as a whole (2.16-5.26; WGLC 4.40)
and 5.66 times the desert interior (3.23-10.99; WGLC 10.06, the size not settled
between networks, the direction settled in both) - with a geography qualifier:
within the north alone the coast is not busier than the northern inland (0.81),
because the northern inland holds the Atlas; the pooled coast lead is the shore
against a desert inland, and a winter and autumn lead (28.00 and 5.29 against the
inland), not a summer one (1.13). East coast 4.62 against the inland, west coast
2.04, both settled in direction in both networks.

The rest is not settled. The Hoggar and the Tassili n'Ajjer are the contradicting
cases, and they are named here rather than buried: in this network the Hoggar gets
1.58 times the lower land (0.85-2.05, years resampled, spanning 1) and the Tassili
1.53 (0.59-2.26), but WGLC, which counts cloud and ground together and counts by
far the fewest strokes here (0.33 times FLASHMAP's ground strokes alone), puts
both at level, 0.96 and 1.02 on the same cells and years and 1.02 and 1.06 on its
longer 2010-2025 record. The FLASHMAP lead is also a period split, not a steady
one: Hoggar against the lower land is 0.72 in 2019-2022 and 2.16 in 2023-2025,
above 1 in only 4 of 7 years, and the same flip holds for the Tassili (above 1 in
4 of 7). What is settled for the Hoggar is the season: quiet in winter and spring
(0.06 and 0.57 against the lower land; WGLC 0.07 and 0.53) and busy in summer and
autumn (1.83 and 1.82; WGLC 1.42 and 1.22), and leaning busy against the rest of
the south (1.72; WGLC 1.34). No all-year Hoggar or Tassili lead over the lower
land is settled. Coast land against the sea beside it leans to the sea but is not
settled on the same years: 0.93 in this network (0.83-1.02) and 0.89 in WGLC
(0.81-1.01), both ranges spanning 1, although WGLC's longer record is 0.74
(0.67-0.82); the season split is settled in both (sea busier in winter, 0.69 and
0.67, land busier in summer, 1.28 and 1.60). That is nearer Tunisia's level shore
(0.97) than Egypt's (0.62) or Libya's (0.56), where the sea clearly wins. The
deep south, south of 25.0 N, at 0.85 against the rest in this network
(0.55-1.08) against WGLC's 0.39 is not settled in size: it holds the Hoggar, and
the two networks hear it very differently. The ergs are settled quiet as places,
although 76 of 211 moved erg outlines elsewhere in Algeria are as high and the
moved middle is 0.35, so the sand itself is not shown to matter beyond sitting in
the quiet desert.

**Method:** four questions, all picked from the geography before any Algeria group
figures were looked at, boxes and thresholds fixed in advance and stated in
`test.py`. The data is FLASHMAP ground strokes per day on 0.25 degree cells (about
28 km north-south and 24 to 27 km east-west), 2019-2025, lat/lon read as south-west
cell corners, and the test runs on those native quarter-degree cells (3,413 land
cells), not on the finer 0.1 degree grid.csv, whose blocks only share the same
counts out. Nothing here can see a mast, a peak or a town; the minimum feature
these cells can show is a coast, a range, a sand sea or a desert region tens of
kilometres wide. A cell counts as Algeria if its centre is inside the repo border
outline, taken as drawn (one ring of 381 points; Western Sahara and Morocco are
neighbour outlines in the sea test below, also exactly as drawn, which says
nothing about who should govern anywhere); its height is the mean of the 0.1
degree cells of `elevation.csv` whose centres lie in it, and 3,405 of the 3,413
land cells have a height that way. (1) The coast against the inland and against the
sea beside it: a coast cell is a land cell with a sea cell among its four
neighbours (sea is inside no outline that reaches this box - Algeria, Tunisia,
Libya, Morocco, Western Sahara, Mali, Niger, Mauritania, Spain, France, Italy and
Malta - and connected to the edge of the box; all 651 such cells are sea, so no
inland sliver is counted as sea), west coast at centre longitude under 3.0 E (20
cells), east coast at least 3.0 E (22 cells). Each coast cell is paired with its
first sea neighbour to the south, east, north or west, in that order, and the swap
control flips each pair's land-minus-sea difference at random. (2) The Sahara
against the rest: south of 32.0 N (2,704 cells), the deep south south of 25.0 N
(897), the centre 32.0-35.0 N (464), the north at least 35.0 N (245), and the
desert interior (south of 32.0 N, not coast, mean elevation under 1000 m, 2,474
cells, so the Hoggar and Tassili high ground is not in it); the coast is also
compared with the desert interior, as in Tunisia, Libya and Egypt. (3) The high
ground by elevation band, each band separate so a pooled figure cannot hide where
an effect lives, pooled at least 600 m (1,160 cells), at least 1000 m (402) and at
least 1500 m (21), and named ranges in boxes fixed in advance, each against the
lower land (mean elevation under 600 m) and pooled: the Tell Atlas (centre at
least 35.0 N, under 5.5 E, at least 600 m, 92 cells), the Saharan Atlas
(32.0-35.0 N, 3.0 W to 5.5 E, at least 600 m, 261), the Aures (34.5-36.25 N, at
least 5.5 E, at least 600 m, 61), those three pooled as the Atlas (414), the
Hoggar (22.0-25.5 N, 4.0-8.5 E, at least 1000 m, 148) and the Tassili n'Ajjer
(24.0-27.0 N, 8.0-12.0 E, at least 600 m, 86), and all named ranges pooled (637).
(4) The Grand Erg Oriental (28.5-33.0 N, 3.5-9.0 E, mean elevation under 600 m,
387 cells) and the Grand Erg Occidental (27.5-31.0 N, 2.5 W to 2.0 E, under 600 m,
238), separately and pooled, against the rest. Groups overlap (all 637 range cells
are high cells, 546 erg cells are desert interior, 122 Hoggar cells are deep
south, 3 coast cells are high, no south cell is coast); no two elevation bands
overlap, so no stroke is counted twice there. Each comparison is pooled and as a
mean of yearly ratios, because grouping can flip a result, with the years above 1
counted. The ranges (95 %) come from resampling whole storm days (2,557 days; the
daily data's own clusters, since strokes arrive in storms), and separately whole
years and whole months, 2,000 times each. Seasonal, period-half and regional
splits are shown for the main comparisons. Chance: the Aures, Hoggar, Tassili,
pooled-erg and coast outlines are moved to every other place they fit inside the
country (the south outline fits nowhere else, stated rather than a range
invented), with the 95 % range and the maximum reported separately; fake coast and
erg sets are same-size sets matched band by band on elevation, fake range, Atlas
and Hoggar sets are matched sets from all the land (they hold the highest cells),
and fake high grounds are drawn from the cells under 600 m. `test.py` does all of
it on FLASHMAP; `second.py` repeats every comparison in WGLC on the same cells and
years and on WGLC's longer 2010-2025 record. WGLC counts 0.33 times FLASHMAP's
ground strokes alone although it counts cloud and ground together, and it hears
the deep south worst (0.17 of FLASHMAP south of 25.0 N against 0.47 north of
35.0 N), so its north-against-south and coast-against-desert figures run larger;
the two rank the 3,413 cells alike (rank correlation 0.80) and put the busiest
cell in the same place, and where they do not agree, the claim is marked not
settled above. September holds 28.5 % of the grid's strokes and August 25.1 %, so
all months are used; a single-season grid would miss the winter coast or the
summer Hoggar.

| Cells | Cells | Strokes per km2 a year | Other cells | Strokes per km2 a year | Times the other cells | Range, storm days resampled | Range, years resampled | Range, months resampled |
|---|---|---|---|---|---|---|---|---|
| **Coast, against the inland** | 42 | 0.822 | 3371 | 0.243 | 3.38 | 2.80-4.04 | 2.16-5.26 | 2.34-4.93 |
| West coast, against the inland | 20 | 0.496 | 3371 | 0.243 | 2.04 | 1.56-2.59 | 1.31-3.08 | 1.30-3.21 |
| East coast, against the inland | 22 | 1.122 | 3371 | 0.243 | 4.62 | 3.71-5.75 | 2.84-7.20 | 3.12-6.75 |
| **Coast land cells, against the adjacent sea** | 42 | 0.822 | 42 | 0.887 | 0.93 | 0.83-1.03 | 0.83-1.02 | 0.80-1.04 |
| West coast, against its adjacent sea | 20 | 0.496 | 20 | 0.498 | 0.99 | 0.86-1.13 | 0.87-1.18 | 0.82-1.17 |
| East coast, against its adjacent sea | 22 | 1.122 | 22 | 1.245 | 0.90 | 0.80-1.02 | 0.77-1.02 | 0.77-1.02 |
| Coast against inland, December to February | 42 | 0.101 | 3371 | 0.004 | 28.00 | 19.33-41.02 | 16.77-53.11 | 14.65-56.92 |
| Coast against adjacent sea, December to February | 42 | 0.101 | 42 | 0.146 | 0.69 | 0.59-0.80 | 0.59-0.82 | 0.57-0.83 |
| Coast against inland, March to May | 42 | 0.139 | 3371 | 0.038 | 3.62 | 2.79-4.67 | 2.74-4.89 | 2.59-5.34 |
| Coast against adjacent sea, March to May | 42 | 0.139 | 42 | 0.123 | 1.13 | 0.94-1.34 | 0.91-1.41 | 0.94-1.40 |
| Coast against inland, June to August | 42 | 0.131 | 3371 | 0.116 | 1.13 | 0.87-1.43 | 0.69-1.72 | 0.73-1.70 |
| Coast against adjacent sea, June to August | 42 | 0.131 | 42 | 0.102 | 1.28 | 1.09-1.51 | 1.05-1.58 | 1.04-1.59 |
| Coast against inland, September to November | 42 | 0.451 | 3371 | 0.085 | 5.29 | 3.81-7.06 | 2.64-9.90 | 2.63-9.50 |
| Coast against adjacent sea, September to November | 42 | 0.451 | 42 | 0.516 | 0.87 | 0.75-1.04 | 0.66-1.03 | 0.67-1.05 |
| **South of 32.0 N, against the rest** | 2704 | 0.154 | 709 | 0.642 | 0.24 | 0.21-0.28 | 0.15-0.33 | 0.16-0.34 |
| Deep south, south of 25.0 N, against the rest | 897 | 0.221 | 2516 | 0.260 | 0.85 | 0.73-0.99 | 0.55-1.08 | 0.57-1.15 |
| Centre, 32.0 to 35.0 N, against the rest | 464 | 0.464 | 2949 | 0.218 | 2.13 | 1.88-2.42 | 1.82-2.66 | 1.69-2.71 |
| North, at least 35.0 N, against the rest | 245 | 0.989 | 3168 | 0.197 | 5.02 | 4.38-5.74 | 3.63-7.38 | 3.70-6.86 |
| North against centre | 245 | 0.989 | 464 | 0.464 | 2.13 | 1.88-2.43 | 1.79-2.57 | 1.80-2.56 |
| Centre against south | 464 | 0.464 | 2704 | 0.154 | 3.01 | 2.55-3.52 | 2.31-4.51 | 2.16-4.40 |
| **Coast, against the desert interior** | 42 | 0.822 | 2474 | 0.145 | 5.66 | 4.57-6.96 | 3.23-10.99 | 3.54-9.83 |
| West coast, against the desert interior | 20 | 0.496 | 2474 | 0.145 | 3.42 | 2.54-4.62 | 1.99-6.44 | 1.95-5.95 |
| East coast, against the desert interior | 22 | 1.122 | 2474 | 0.145 | 7.73 | 5.94-9.95 | 4.32-14.25 | 4.66-12.86 |
| South against rest, December to February | 2704 | 0.002 | 709 | 0.015 | 0.15 | 0.09-0.24 | 0.04-0.30 | 0.05-0.29 |
| Coast against desert interior, December to February | 42 | 0.101 | 2474 | 0.002 | 42.03 | 25.29-76.98 | 19.36-200.23 | 17.00-151.11 |
| South against rest, March to May | 2704 | 0.016 | 709 | 0.134 | 0.12 | 0.09-0.16 | 0.09-0.18 | 0.08-0.18 |
| Coast against desert interior, March to May | 42 | 0.139 | 2474 | 0.016 | 8.54 | 5.85-12.17 | 5.80-13.66 | 5.42-15.10 |
| South against rest, June to August | 2704 | 0.085 | 709 | 0.242 | 0.35 | 0.29-0.44 | 0.20-0.50 | 0.22-0.53 |
| Coast against desert interior, June to August | 42 | 0.131 | 2474 | 0.081 | 1.62 | 1.18-2.15 | 0.90-2.99 | 0.91-2.95 |
| South against rest, September to November | 2704 | 0.050 | 709 | 0.251 | 0.20 | 0.15-0.27 | 0.09-0.40 | 0.08-0.39 |
| Coast against desert interior, September to November | 42 | 0.451 | 2474 | 0.045 | 9.93 | 6.68-14.64 | 3.88-26.59 | 3.88-26.76 |
| At least 1500 m, against under 100 m | 21 | 0.448 | 59 | 0.233 | 1.93 | 1.41-2.59 | 1.02-3.03 | 1.04-3.04 |
| 1000 to 1500 m, against under 100 m | 381 | 0.510 | 59 | 0.233 | 2.19 | 1.74-2.77 | 1.59-2.99 | 1.66-2.87 |
| 600 to 1000 m, against under 100 m | 758 | 0.376 | 59 | 0.233 | 1.61 | 1.31-2.05 | 1.31-2.06 | 1.33-2.01 |
| 300 to 600 m, against under 100 m | 1595 | 0.172 | 59 | 0.233 | 0.74 | 0.60-0.94 | 0.53-0.99 | 0.55-1.00 |
| 100 to 300 m, against under 100 m | 591 | 0.124 | 59 | 0.233 | 0.53 | 0.44-0.66 | 0.42-0.68 | 0.43-0.67 |
| **At least 600 m, pooled, against under 600 m** | 1160 | 0.421 | 2245 | 0.161 | 2.61 | 2.35-2.91 | 2.36-3.10 | 2.22-3.12 |
| At least 1000 m, pooled, against under 1000 m | 402 | 0.507 | 3003 | 0.215 | 2.36 | 2.13-2.60 | 2.18-2.56 | 2.06-2.69 |
| At least 1500 m, pooled, against under 1500 m | 21 | 0.448 | 3384 | 0.248 | 1.81 | 1.48-2.18 | 1.05-2.37 | 1.14-2.49 |
| Tell Atlas, against the lower land | 92 | 0.986 | 2245 | 0.161 | 6.12 | 5.04-7.34 | 4.36-9.09 | 4.31-8.49 |
| Saharan Atlas, against the lower land | 261 | 0.645 | 2245 | 0.161 | 4.00 | 3.42-4.64 | 3.32-5.32 | 3.09-5.32 |
| Aures, against the lower land | 61 | 1.272 | 2245 | 0.161 | 7.90 | 6.77-9.20 | 6.11-10.55 | 6.02-10.51 |
| **Atlas pooled, against the lower land** | 414 | 0.811 | 2245 | 0.161 | 5.03 | 4.39-5.75 | 4.02-6.71 | 3.85-6.55 |
| Hoggar, against the lower land | 148 | 0.255 | 2245 | 0.161 | 1.58 | 1.25-1.98 | 0.85-2.05 | 0.86-2.30 |
| Hoggar, against the rest of the south | 148 | 0.255 | 2556 | 0.148 | 1.72 | 1.38-2.09 | 1.10-2.06 | 1.07-2.39 |
| Tassili n Ajjer, against the lower land | 86 | 0.246 | 2245 | 0.161 | 1.53 | 1.07-2.09 | 0.59-2.26 | 0.73-2.39 |
| **Named ranges pooled, against the lower land** | 637 | 0.601 | 2245 | 0.161 | 3.73 | 3.29-4.22 | 3.19-4.69 | 3.02-4.62 |
| Named ranges pooled, against all the rest | 637 | 0.601 | 2776 | 0.172 | 3.50 | 3.13-3.92 | 2.95-4.52 | 2.85-4.40 |
| At least 600 m against lower, December to February | 1160 | 0.004 | 2245 | 0.005 | 0.88 | 0.62-1.24 | 0.68-1.28 | 0.67-1.26 |
| Atlas against lower land, December to February | 414 | 0.009 | 2245 | 0.005 | 1.86 | 1.19-2.77 | 1.18-3.04 | 1.24-2.94 |
| Hoggar against lower land, December to February | 148 | 0.000 | 2245 | 0.005 | 0.06 | 0.01-0.13 | 0.00-0.10 | 0.00-0.11 |
| At least 600 m against lower, March to May | 1160 | 0.069 | 2245 | 0.024 | 2.84 | 2.22-3.61 | 2.17-3.80 | 2.04-3.69 |
| Atlas against lower land, March to May | 414 | 0.163 | 2245 | 0.024 | 6.70 | 5.16-8.46 | 4.92-9.34 | 4.86-8.76 |
| Hoggar against lower land, March to May | 148 | 0.014 | 2245 | 0.024 | 0.57 | 0.33-0.91 | 0.32-0.91 | 0.28-0.96 |
| At least 600 m against lower, June to August | 1160 | 0.189 | 2245 | 0.078 | 2.41 | 2.08-2.81 | 2.09-3.00 | 1.89-3.26 |
| Atlas against lower land, June to August | 414 | 0.332 | 2245 | 0.078 | 4.25 | 3.55-5.10 | 3.11-6.22 | 2.94-6.45 |
| Hoggar against lower land, June to August | 148 | 0.143 | 2245 | 0.078 | 1.83 | 1.25-2.53 | 0.99-2.34 | 0.93-3.22 |
| At least 600 m against lower, September to November | 1160 | 0.159 | 2245 | 0.054 | 2.96 | 2.42-3.56 | 2.45-3.77 | 2.36-3.84 |
| Atlas against lower land, September to November | 414 | 0.306 | 2245 | 0.054 | 5.69 | 4.38-7.18 | 3.51-8.95 | 3.29-9.01 |
| Hoggar against lower land, September to November | 148 | 0.098 | 2245 | 0.054 | 1.82 | 1.26-2.49 | 0.55-2.80 | 0.55-2.93 |
| Grand Erg Oriental, against the rest | 387 | 0.097 | 3026 | 0.268 | 0.36 | 0.26-0.48 | 0.25-0.46 | 0.23-0.51 |
| Grand Erg Occidental, against the rest | 238 | 0.118 | 3175 | 0.259 | 0.45 | 0.33-0.61 | 0.33-0.56 | 0.32-0.61 |
| Ergs pooled, against the rest | 625 | 0.105 | 2788 | 0.281 | 0.37 | 0.29-0.46 | 0.29-0.45 | 0.28-0.48 |
| Ergs pooled against rest, December to February | 625 | 0.004 | 2788 | 0.005 | 0.81 | 0.40-1.36 | 0.24-1.25 | 0.25-1.38 |
| Hoggar against rest of south, December to February | 148 | 0.000 | 2556 | 0.002 | 0.12 | 0.02-0.28 | 0.00-0.19 | 0.02-0.30 |
| Ergs pooled against rest, March to May | 625 | 0.028 | 2788 | 0.042 | 0.66 | 0.44-0.94 | 0.31-1.09 | 0.35-1.20 |
| Hoggar against rest of south, March to May | 148 | 0.014 | 2556 | 0.017 | 0.84 | 0.50-1.30 | 0.49-1.32 | 0.44-1.42 |
| Ergs pooled against rest, June to August | 625 | 0.036 | 2788 | 0.134 | 0.27 | 0.17-0.39 | 0.13-0.39 | 0.14-0.39 |
| Hoggar against rest of south, June to August | 148 | 0.143 | 2556 | 0.082 | 1.75 | 1.23-2.35 | 1.06-2.10 | 0.94-2.84 |
| Ergs pooled against rest, September to November | 625 | 0.038 | 2788 | 0.101 | 0.37 | 0.24-0.54 | 0.23-0.54 | 0.22-0.54 |
| Hoggar against rest of south, September to November | 148 | 0.098 | 2556 | 0.047 | 2.06 | 1.49-2.72 | 0.79-2.70 | 0.77-2.79 |

The second network, on the same 3,413 quarter-degree cells (`second.py`; ranges
resample whole years). FLASHMAP is the map network; WGLC is the check, and its
longer record is shown so seven FLASHMAP years cannot hide a longer-run pattern:

| Comparison | Cells | FLASHMAP 2019-2025 | Range, years | WGLC same cells and years | Range, years | WGLC 2010-2025 | Range, years |
|---|---|---|---|---|---|---|---|
| Coast against inland | 42 | 3.38 | 2.17-5.29 | 4.40 | 3.29-6.07 | 5.48 | 4.36-7.09 |
| West coast against inland | 20 | 2.04 | 1.32-3.11 | 2.13 | 1.80-2.59 | 2.83 | 2.28-3.76 |
| East coast against inland | 22 | 4.62 | 2.94-7.30 | 6.49 | 4.62-9.44 | 7.92 | 6.03-10.43 |
| Coast land against adjacent sea | 42 | 0.93 | 0.84-1.01 | 0.89 | 0.81-1.01 | 0.74 | 0.67-0.82 |
| South of 32.0 N against rest | 2704 | 0.24 | 0.15-0.34 | 0.13 | 0.10-0.16 | 0.13 | 0.11-0.15 |
| Deep south against rest | 897 | 0.85 | 0.56-1.08 | 0.39 | 0.29-0.47 | 0.40 | 0.33-0.47 |
| Centre against rest | 464 | 2.13 | 1.82-2.66 | 2.58 | 2.35-2.87 | 2.53 | 2.37-2.74 |
| North against rest | 245 | 5.02 | 3.57-7.53 | 8.38 | 7.13-10.21 | 8.78 | 7.76-10.07 |
| Coast against desert interior | 42 | 5.66 | 3.28-10.99 | 10.06 | 7.17-15.48 | 12.79 | 9.56-17.26 |
| At least 600 m against lower | 1160 | 2.61 | 2.36-3.07 | 2.99 | 2.57-3.64 | 2.96 | 2.67-3.29 |
| At least 1000 m against lower | 402 | 2.36 | 2.17-2.57 | 2.37 | 2.15-2.63 | 2.42 | 2.23-2.65 |
| At least 1500 m against lower | 21 | 1.81 | 1.10-2.37 | 1.34 | 1.05-1.64 | 1.56 | 1.25-1.93 |
| Tell Atlas against lower land | 92 | 6.12 | 4.38-9.02 | 8.31 | 6.80-10.78 | 8.28 | 7.27-9.65 |
| Saharan Atlas against lower land | 261 | 4.00 | 3.30-5.30 | 4.57 | 3.71-5.63 | 4.41 | 3.81-5.10 |
| Aures against lower land | 61 | 7.90 | 6.19-10.66 | 14.92 | 11.85-19.43 | 14.95 | 13.01-17.33 |
| Atlas pooled against lower land | 414 | 5.03 | 4.04-6.71 | 6.89 | 5.62-8.74 | 6.79 | 5.95-7.74 |
| Hoggar against lower land | 148 | 1.58 | 0.87-2.06 | 0.96 | 0.66-1.22 | 1.02 | 0.77-1.28 |
| Hoggar against rest of south | 148 | 1.72 | 1.10-2.06 | 1.34 | 0.95-1.74 | 1.47 | 1.12-1.85 |
| Tassili against lower land | 86 | 1.53 | 0.60-2.24 | 1.02 | 0.50-1.67 | 1.06 | 0.73-1.43 |
| Named ranges pooled against lower land | 637 | 3.73 | 3.20-4.68 | 4.68 | 3.92-5.74 | 4.64 | 4.13-5.27 |
| Grand Erg Oriental against rest | 387 | 0.36 | 0.26-0.46 | 0.55 | 0.37-0.79 | 0.49 | 0.37-0.63 |
| Grand Erg Occidental against rest | 238 | 0.45 | 0.33-0.56 | 0.46 | 0.29-0.60 | 0.40 | 0.26-0.51 |
| Ergs pooled against rest | 625 | 0.37 | 0.29-0.44 | 0.49 | 0.35-0.65 | 0.43 | 0.33-0.52 |

Per claim, settled, leaning or not settled, with the coarse-cell context (3,413
quarter-degree cells in all; the second network is on the same cells, so there is
no coarser-repeat excuse here - where WGLC's range spans 1 or points the other
way, that is said):

- **North and Atlas busy, Sahara south quiet: settled.** North against rest 5.02
  pooled, 5.79 mean of yearly ratios, above 1 in 7 of 7 years (north against
  centre 2.13, centre against south 3.01); south against rest 0.24 pooled, 0.23
  mean of yearly ratios, above 1 in 0 of 7 years, and 0.15, 0.12, 0.35 and 0.20 by
  season. WGLC repeats both larger (8.38 and 0.13; longer record 8.78 and 0.13),
  because it hears the desert worse - the direction is settled, the exact size is
  network-dependent and is qualified that way. The south holds 2,016,514 counted
  strokes on 80.5 % of the land area; at the rest's density it would hold about
  8,390,576, so its quiet is measured, not missing. The period halves differ in
  size (south 0.14 in 2019-2022, 0.36 in 2023-2025; coast against desert 10.53
  then 3.20) but never in direction for these claims. Morocco, across the western
  border, is still dark on the board, so there is no Moroccan figure to compare;
  Spain across the sea has pooled peaks at 1.31 in its own test, far under the
  Atlas figure here, and Tunisia's north is 3.50 and Libya's coast against its
  interior 8.63 in theirs.
- **High ground and the Atlas ranges busy: settled, with the winter qualifier.**
  At least 600 m 2.61 pooled, 2.73 mean of yearly ratios, above 1 in 7 of 7 years;
  the bands rise with height against under 100 m (100-300 m 0.53 and 300-600 m
  0.74, 600-1000 m 1.61, 1000-1500 m 2.19, at least 1500 m 1.93 on 21 cells), so
  the pooled figure is not one tall subset hiding: the 600-1000 m and 1000-1500 m
  bands carry it, and the highest band, all of it in the Hoggar, is lower than
  1000-1500 m. WGLC bands agree in direction (0.46, 0.46, 1.31, 1.65) except the
  highest band at 1.06. Tell Atlas 6.12, Saharan Atlas 4.00 and Aures 7.90
  separately, Atlas pooled 5.03, above 1 in 7 of 7 years each; WGLC 8.31, 4.57,
  14.92 and 6.89. Winter is the exception for pooled high ground in both networks
  (0.88 and 0.75, spanning 1) although the Atlas alone stays busy in winter (1.86;
  WGLC 1.54, spanning 1); spring to autumn the Atlas is 6.70, 4.25 and 5.69.
  Within regions the high lead is 1.61 in the north, 2.97 in the centre and 1.53
  in the south, and the Atlas lead 1.58 in the north against 2.97 in the centre:
  the pooled figures are not one region's artefact, but they are smaller inside
  the north, where the lower land is also Atlas foothills and coast. Fake high
  grounds from the under-600 m cells reach at most 0.59 (middle 0.55, 95 % range
  0.52-0.57) and elevation-matched fake Atlas sets at most 2.21 (middle 1.93,
  range 1.78-2.10, maximum reported separately from the range), none as high as
  the real 2.60 and 4.57 against the rest; 5 of 2,355 moved Aures outlines do as
  well (middle 0.57, range 0.22-4.05, maximum 5.92). Power: the high cells hold
  2,310,318 counted strokes; at parity with the lower land they would hold about
  884,464, at Libya's high-ground ratio of 1.85 about 1,636,259 and at Tunisia's
  2.69 about 2,379,209 - Algeria's high ground sits near Tunisia's, well above
  Libya's, and the Atlas would hold about 390,210 at Spain's pooled-peaks ratio
  of 1.31 against the 1,498,168 counted.
- **Coast against desert and inland: settled, with the geography qualifier.**
  Coast against desert interior 5.66 pooled, 7.11 mean of yearly ratios, above 1
  in 7 of 7 years; WGLC 10.06, longer record 12.79. In this network that is below
  Tunisia's 8.51 and Libya's 8.63, and the power check says the same: the coast
  holds 150,344 counted strokes, about 26,541 at the desert's density, about
  225,861 at Tunisia's ratio and 229,046 at Libya's; in WGLC, which hears the
  desert interior far worse, the same coast is above both neighbours. The size is
  therefore not settled between networks, only the direction. Coast against
  inland 3.38 pooled, 3.64 mean of yearly ratios, 7 of 7 years, WGLC 4.40 - but
  split by region it is 0.81 in the north (41 coast cells against 204 inland) and
  by season 28.00 in winter, 5.29 in autumn, 3.62 in spring and 1.13 in summer
  (WGLC 22.14, 6.24, 3.70 and 1.22). Read it as: the shore is busy when the inland
  is desert or when autumn and winter storms come off the sea, not as the shore
  beating the Atlas behind it. East coast 4.62 and west coast 2.04 against the
  inland separately (WGLC 6.49 and 2.13), each above 1 in 7 of 7 years.
  Elevation-matched fake coasts from the inland reach at most 1.05 (middle 0.63,
  range 0.49-0.85) and none of 695 moved coast outlines does as well (middle 0.43,
  range 0.25-0.89, maximum 1.09), against the real 3.38.
- **Coast against the sea beside it: leaning to the sea, not settled all year,
  season settled.** 0.93 pooled, 0.95 mean of yearly ratios, above 1 in 2 of 7
  years; WGLC 0.89 on the same years and 0.74 (0.67-0.82) on 2010-2025. In 42
  paired land-sea cells the land is busier in 16 and the sea in 26, ratio of
  means 0.92, and 71 of 2,000 random label swaps are as large as the observed
  difference; west coast pairs are level (9 of 20, ratio 0.99) and east coast
  pairs lean sea (7 of 22, ratio 0.89, 52 swaps as large). By season both
  networks agree: sea busier in winter (0.69; WGLC 0.67) and autumn (0.87; WGLC
  0.80), land busier in summer (1.28; WGLC 1.60) and leaning land in spring (1.13;
  WGLC 1.21). At Egypt's coast/sea ratio of 0.62 the coast would hold about
  100,644 strokes and at Libya's 0.56 about 90,904; it holds 150,344, about
  162,329 at parity - Algeria's shore is not Egypt's or Libya's shore in either
  network, and is close to Tunisia's level 0.97.
- **Hoggar and Tassili: not settled all year, season settled for the Hoggar.**
  Hoggar against the lower land 1.58 pooled, 1.29 mean of yearly ratios, above 1
  in 4 of 7 years, halves 0.72 then 2.16; WGLC 0.96 and 1.02 on the longer record.
  Tassili 1.53 pooled, 1.18 mean, 4 of 7 years; WGLC 1.02 and 1.06. The
  contradicting network is WGLC and its weight is stated in the opening: it
  counts cloud and ground together yet counts only 0.33 times FLASHMAP's ground
  strokes, and only 0.17 in the deep south, so it may simply not hear the Hoggar
  storms - but on the evidence here the all-year lead rests on one network and on
  the later years, so it is not settled, in this network or the second. Against
  the rest of the south the Hoggar leans busy in both (1.72; WGLC 1.34, longer
  record 1.47), and its season is settled in both: winter 0.06 and spring 0.57
  against the lower land, summer 1.83 and autumn 1.82 (WGLC 0.07, 0.53, 1.42 and
  1.22). Chance agrees with caution: 217 of 1,637 moved Hoggar outlines and 331
  of 1,920 moved Tassili outlines do as well against the rest (middles 0.50 and
  0.54, 95 % ranges 0.25-3.17 and 0.25-3.24, maxima 4.34 and 4.15, range and
  maximum separate), and every elevation-matched fake Hoggar set from all the land
  is higher (middle 2.11), because matched high cells elsewhere are mostly Atlas.
  Power: the Hoggar holds 186,479 counted strokes, about 117,798 at parity with
  the lower land and about 217,926 at Libya's high-ground ratio of 1.85 - between
  the two, which is exactly the not-settled reading.
- **The Grand Ergs: settled quiet as places, sand not shown.** Ergs pooled 0.37
  pooled, 0.37 mean of yearly ratios, above 1 in 0 of 7 years, WGLC 0.49 and 0.43
  on the longer record; Grand Erg Oriental 0.36 (WGLC 0.55) and Grand Erg
  Occidental 0.45 (WGLC 0.46) separately. By season the quiet is summer and autumn
  (0.27 and 0.37; WGLC 0.30 and 0.41), not winter (0.81; WGLC 1.19, spanning 1).
  But 76 of 211 moved erg outlines are as high (middle 0.35, range 0.28-0.49,
  maximum 0.55), because much of the desert is as quiet, although every
  elevation-matched fake erg set from the rest of the land is higher (middle
  0.65). Nothing here separates the sand seas from the desert around them.
- **Deep south: not settled in size.** 0.85 pooled against the rest, 0.80 mean of
  yearly ratios, above 1 in 3 of 7 years, halves rising with the Hoggar years;
  WGLC 0.39 and 0.40 on the longer record. It is quieter than the north in both
  networks and busier than the erg desert in this one; how much quieter than the
  country as a whole depends on which network hears the Hoggar, so no single
  deep-south figure is settled.

The busiest cell centre is 35.375 N, 6.875 E in the Aures (2.124 strokes per km2 a
year, mean elevation 1245 m) in FLASHMAP, and WGLC puts its busiest cell in the
same place (1.244), so the brightest square is settled between networks, as is the
ranking of all 3,413 cells (0.80). The quietest cell is 23.625 N, 11.625 E on the
Libyan border in the south-east (0.015). By latitude band, 35-36 N holds 14.7 % of
strokes, 34-35 N 12.4 % and 36-37 N 11.5 %, against 2.9-5.3 % in each band south
of 32 N; by longitude, 2-4 E holds 22.4 % and 10-12 E only 0.5 %. Counted strokes
by year run from 303,313 in 2022 to 982,177 in 2025, with 2024 and 2025 far above
the earlier years, so the storm-day and year ranges, not the stroke count, are the
honest uncertainty, and the Hoggar period split above is read with that in mind.
Elevation is from the Copernicus DEM GLO-90 (European Space Agency, free to use
with attribution), averaged over each 0.1 degree cell and then over the
quarter-degree cells; borders are Natural Earth, taken as drawn. Licence:
FLASHMAP CC BY 4.0 in the record and file, CC BY-SA badge in its README, stricter
reading followed; WGLC CC BY-SA 4.0 followed (record field CC BY, text and README
CC BY-SA).
