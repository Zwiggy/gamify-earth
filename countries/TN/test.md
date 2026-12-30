# Tunisia: does lightning prefer the coast, the Atlas and Dorsale high ground, or the Sahara south?

Map source, regional totals: Regional-totals check (2026-12-30, French and Arabic: impacts de foudre par gouvernorat, bilan foudre, and Arabic for lightning count by governorate): INM publishes rainfall by governorate, but no lightning totals by governorate or region, for any year, were found. With no national regional totals to judge the two world grids, the map source stays FLASHMAP for the desert reason above, and WGLC stays the second network.
**In short:** settled first. The north and the high ground are busy and the Sahara
south is quiet, in both networks. Land north of 35.5 N gets 3.50 times the rest of
the country (range 2.74-4.15, years resampled; WGLC 2.67 on the same cells and
years), ground of at least 600 m gets 2.69 times the lower land (2.19-3.18; WGLC
2.64), and the named Kroumirie and Dorsale ranges pooled get 2.75 times the lower
land (2.35-3.21; WGLC 2.58) - but that is a seasonal reversal: the high ground is
quiet in winter (0.41; WGLC 0.52) and busy from spring to autumn (3.04, 4.64 and
1.76; WGLC 2.76, 5.05 and 1.91). South of 33.5 N gets 0.14 times the rest
(0.09-0.20; WGLC 0.15) and the deep south 0.08, in every season and every year.
The coast gets 8.51 times the desert interior (5.64-13.28; WGLC 8.14), close to
Libya's 8.63, and 1.79 times the inland as a whole (1.56-2.00; WGLC 1.87) - with
a geography qualifier: within the north alone the coast is not busier than the
northern inland (0.91), because the northern inland holds the ranges; the pooled
coast lead is the east and south coast against a desert inland, and a winter and
autumn lead (5.70 and 2.35), not a spring or summer one (1.12 and 1.06).

The rest is not settled. Coast land against the sea beside it is level in this
network, 0.97 (0.80-1.16), and level in WGLC too, 0.95 (0.76-1.14), although
WGLC's longer 2010-2025 record leans to the sea, 0.87 (0.78-0.98); the season
split is settled in both (land busier in summer, 1.45 and 1.34, sea busier in
autumn, 0.86 and 0.85). So no all-year coast-over-sea lead is settled, unlike
Egypt (0.62) and Libya (0.56), where the sea clearly wins. Djerba is one
quarter-degree cell and Kerkennah has none, so the islands cannot be tested at
this cell size: that one cell gets 0.63 times the mainland here (0.35-1.01) and
0.78 in WGLC on the same years but 1.14 on WGLC's longer record, which counts by
far the most strokes of the three readings - not settled, and stated as one cell,
not as an island result. Cap Bon's lead, 1.80 (1.33-2.35; WGLC 1.80), is leaning
rather than settled: it is six coast cells, its lead is winter and autumn only,
and 43 of 157 moved outlines elsewhere in Tunisia do as well. The centre,
33.5-35.5 N, at 1.14 (1.01-1.31; WGLC 1.47) is a small settled lead over the rest
only because the rest holds the desert; against the north it is quiet (north
against centre 1.98). The Chott el Jerid salt flats are quiet, 0.37 (0.29-0.52;
WGLC 0.39), settled as a place, although 45 of 84 moved outlines are as quiet -
it sits in the quiet south, so the salt itself is not shown to matter.

**Method:** four questions, all picked from the geography before any Tunisia
figures were looked at. The data is FLASHMAP ground strokes per day on 0.25 degree
cells (about 28 by 24 km), 2019-2025, lat/lon read as south-west cell corners, and
the test runs on those native quarter-degree cells (250 land cells), not on the
finer 0.1 degree grid.csv, whose blocks only share the same counts out. Nothing
here can see a mast, a peak or a town; the minimum feature these cells can show is
a coast, a range, a peninsula or a desert region tens of kilometres wide. A cell
counts as Tunisia if its centre is inside the repo border outline (mainland,
Djerba and Kerkennah rings as drawn); its height is the mean of the 0.1 degree
cells of `elevation.csv` whose centres lie in it, and 247 of the 250 land cells
have a height that way. (1) The coast against the inland and against the sea
beside it: a coast cell is a land cell with a sea cell among its four neighbours
(sea is inside no outline that reaches this box - Tunisia, Algeria, Libya, Italy
and Malta - and connected to the edge of the box; all 134 such cells are sea, so
no inland sliver is counted as sea), north coast at centre latitude at least
36.0 N (16 cells), east coast below that (17 cells). Each coast cell is paired
with its first sea neighbour to the north, east, south or west, and the swap
control flips each pair's land-minus-sea difference at random. (2) The Sahara
south against the rest: south of 33.5 N (99 cells), the deep south south of
32.0 N (25), the centre 33.5-35.5 N (87), the north at least 35.5 N (64), and the
desert interior (south of 33.5 N, not coast, mean elevation under 600 m, 96
cells); the coast is also compared with the desert interior, as in Libya and
Egypt. (3) The high ground by elevation band, each band separate so a pooled
figure cannot hide where an effect lives, pooled at least 600 m (23 cells) and at
least 1000 m (2 cells), and two named ranges in boxes fixed in advance: the
Kroumirie and north-western mountains (centre at least 36.25 N, at most 9.5 E,
mean elevation at least 300 m, 10 cells) and the Dorsale (34.75-36.25 N,
8.0-10.5 E, at least 300 m, 37 cells), each against the lower land and pooled.
(4) Cap Bon (at least 36.5 N and at least 10.25 E, 6 cells), the Chott el Jerid
(33.5-34.25 N, 7.75-9.25 E, 18 cells) and Djerba and Kerkennah from their own
border rings (1 cell and 0 cells at this size), against the rest or the mainland.
Groups overlap (all 6 Cap Bon cells are coast cells, 1 coast cell is the Djerba
cell, 22 range cells are high cells, 3 south cells are coast cells; no coast cell
is high and no Chott cell is desert interior); no two elevation bands overlap, so
no stroke is counted twice there. Each comparison is pooled and as a mean of
yearly ratios, because grouping can flip a result, with the years above 1
counted. The ranges (95 %) come from resampling whole storm days (2,557 days; the
daily data's own clusters, since strokes arrive in storms), and separately whole
years and whole months, 2,000 times each. Seasonal, period-half and regional
splits are shown for the main comparisons. Chance: the Cap Bon, Chott and pooled
island outlines are moved to every other place they fit inside the country (the
coast and south outlines fit nowhere else, stated rather than a range invented),
with the 95 % range and the maximum reported separately; fake coast, range, Cap
Bon and island sets are same-size sets matched band by band on elevation, fake
high grounds are drawn from the cells under 600 m, and fake desert patches the
size of the south from the rest of the land. `test.py` does all of it on FLASHMAP;
`second.py` repeats every comparison in WGLC on the same cells and years and on
WGLC's longer 2010-2025 record. WGLC counts 0.62 times FLASHMAP's ground strokes
alone although it counts cloud and ground together, so its scale is too low, but
the two rank the 250 cells alike (rank correlation 0.97) and agree on almost
every ratio below; where they do not, the claim is marked not settled above.
September holds 36.1 % of the grid's strokes and August 21.8 %, so all months are
used; a single-season grid would miss the winter coast and the summer ranges.

| Cells | Cells | Strokes per km2 a year | Other cells | Strokes per km2 a year | Times the other cells | Range, storm days resampled | Range, years resampled | Range, months resampled |
|---|---|---|---|---|---|---|---|---|
| **Coast, against the inland** | 33 | 1.125 | 217 | 0.629 | 1.79 | 1.50-2.11 | 1.56-2.00 | 1.44-2.17 |
| North coast, against the inland | 16 | 1.339 | 217 | 0.629 | 2.13 | 1.67-2.68 | 1.70-2.54 | 1.63-2.68 |
| East coast, against the inland | 17 | 0.929 | 217 | 0.629 | 1.48 | 1.16-1.87 | 1.17-1.79 | 1.07-1.93 |
| **Coast land cells, against the adjacent sea** | 33 | 1.125 | 34 | 1.163 | 0.97 | 0.85-1.10 | 0.80-1.16 | 0.82-1.12 |
| North coast, against its adjacent sea | 16 | 1.339 | 17 | 1.253 | 1.07 | 0.90-1.25 | 0.86-1.33 | 0.88-1.26 |
| East coast, against its adjacent sea | 17 | 0.929 | 17 | 1.075 | 0.86 | 0.72-1.04 | 0.70-1.06 | 0.68-1.09 |
| Coast against inland, December to February | 33 | 0.095 | 217 | 0.017 | 5.70 | 3.94-8.90 | 3.06-9.59 | 3.41-9.00 |
| Coast against adjacent sea, December to February | 33 | 0.095 | 34 | 0.110 | 0.86 | 0.71-1.03 | 0.67-1.05 | 0.70-1.01 |
| Coast against inland, March to May | 33 | 0.109 | 217 | 0.097 | 1.12 | 0.82-1.48 | 0.95-1.31 | 0.87-1.50 |
| Coast against adjacent sea, March to May | 33 | 0.109 | 34 | 0.090 | 1.21 | 1.00-1.48 | 1.00-1.46 | 0.99-1.51 |
| Coast against inland, June to August | 33 | 0.237 | 217 | 0.223 | 1.06 | 0.68-1.49 | 0.67-1.36 | 0.65-1.40 |
| Coast against adjacent sea, June to August | 33 | 0.237 | 34 | 0.163 | 1.45 | 1.18-1.95 | 1.17-1.69 | 1.20-1.71 |
| Coast against inland, September to November | 33 | 0.685 | 217 | 0.292 | 2.35 | 1.87-2.93 | 1.91-2.94 | 1.79-3.15 |
| Coast against adjacent sea, September to November | 33 | 0.685 | 34 | 0.799 | 0.86 | 0.71-1.03 | 0.70-1.07 | 0.64-1.05 |
| **South of 33.5 N, against the rest** | 99 | 0.147 | 151 | 1.063 | 0.14 | 0.10-0.19 | 0.09-0.20 | 0.09-0.21 |
| Deep south, south of 32.0 N, against the rest | 25 | 0.064 | 225 | 0.766 | 0.08 | 0.05-0.12 | 0.04-0.12 | 0.05-0.13 |
| Centre, 33.5 to 35.5 N, against the rest | 87 | 0.753 | 163 | 0.661 | 1.14 | 0.93-1.40 | 1.01-1.31 | 0.97-1.32 |
| North, at least 35.5 N, against the rest | 64 | 1.494 | 186 | 0.427 | 3.50 | 2.79-4.39 | 2.74-4.15 | 2.77-4.35 |
| North against centre | 64 | 1.494 | 87 | 0.753 | 1.98 | 1.60-2.50 | 1.64-2.31 | 1.61-2.41 |
| Centre against south | 87 | 0.753 | 99 | 0.147 | 5.12 | 3.70-7.26 | 3.74-7.59 | 3.62-7.49 |
| **Coast, against the desert interior** | 33 | 1.125 | 96 | 0.132 | 8.51 | 6.05-12.36 | 5.64-13.28 | 5.76-13.44 |
| North coast, against the desert interior | 16 | 1.339 | 96 | 0.132 | 10.13 | 6.79-15.06 | 6.03-17.28 | 6.22-16.69 |
| East coast, against the desert interior | 17 | 0.929 | 96 | 0.132 | 7.03 | 5.06-10.18 | 5.09-10.31 | 4.82-10.90 |
| South against rest, December to February | 99 | 0.012 | 151 | 0.037 | 0.31 | 0.08-0.77 | 0.08-0.74 | 0.08-0.67 |
| Coast against desert interior, December to February | 33 | 0.095 | 96 | 0.010 | 9.81 | 4.17-39.95 | 3.55-48.46 | 4.03-44.47 |
| South against rest, March to May | 99 | 0.030 | 151 | 0.145 | 0.20 | 0.12-0.32 | 0.12-0.32 | 0.12-0.32 |
| Coast against desert interior, March to May | 33 | 0.109 | 96 | 0.030 | 3.66 | 2.22-6.70 | 2.27-6.61 | 2.31-6.46 |
| South against rest, June to August | 99 | 0.041 | 151 | 0.350 | 0.12 | 0.03-0.23 | 0.04-0.24 | 0.02-0.28 |
| Coast against desert interior, June to August | 33 | 0.237 | 96 | 0.036 | 6.62 | 3.53-18.90 | 3.66-17.54 | 3.11-28.84 |
| South against rest, September to November | 99 | 0.064 | 151 | 0.531 | 0.12 | 0.07-0.19 | 0.07-0.16 | 0.07-0.18 |
| Coast against desert interior, September to November | 33 | 0.685 | 96 | 0.057 | 12.00 | 7.51-20.88 | 7.52-25.70 | 7.33-22.75 |
| At least 1000 m, against under 100 m | 2 | 1.666 | 68 | 0.662 | 2.52 | 1.85-3.43 | 1.71-3.28 | 1.61-3.65 |
| 600 to 1000 m, against under 100 m | 21 | 1.605 | 68 | 0.662 | 2.42 | 1.91-3.10 | 1.91-3.05 | 1.76-3.38 |
| 300 to 600 m, against under 100 m | 63 | 0.705 | 68 | 0.662 | 1.07 | 0.88-1.32 | 0.92-1.22 | 0.88-1.34 |
| 100 to 300 m, against under 100 m | 93 | 0.479 | 68 | 0.662 | 0.72 | 0.63-0.83 | 0.60-0.86 | 0.60-0.88 |
| **At least 600 m, pooled, against under 600 m** | 23 | 1.610 | 224 | 0.598 | 2.69 | 2.27-3.20 | 2.19-3.18 | 2.09-3.45 |
| At least 1000 m, pooled, against under 1000 m | 2 | 1.666 | 245 | 0.683 | 2.44 | 1.87-3.21 | 1.76-3.06 | 1.78-3.12 |
| Kroumirie and north-west, against the lower land | 10 | 1.264 | 161 | 0.556 | 2.27 | 1.78-2.90 | 1.82-2.70 | 1.82-2.83 |
| Dorsale, against the lower land | 37 | 1.602 | 161 | 0.556 | 2.88 | 2.40-3.47 | 2.44-3.34 | 2.35-3.68 |
| **Named ranges pooled, against the lower land** | 47 | 1.531 | 161 | 0.556 | 2.75 | 2.33-3.33 | 2.35-3.21 | 2.26-3.38 |
| Named ranges pooled, against all the rest | 47 | 1.531 | 203 | 0.504 | 3.04 | 2.54-3.62 | 2.62-3.48 | 2.52-3.74 |
| At least 600 m against lower, December to February | 23 | 0.011 | 224 | 0.028 | 0.41 | 0.15-0.78 | 0.18-0.63 | 0.20-0.68 |
| Named ranges against lower land, December to February | 47 | 0.028 | 161 | 0.031 | 0.89 | 0.58-1.31 | 0.68-1.12 | 0.72-1.24 |
| At least 600 m against lower, March to May | 23 | 0.253 | 224 | 0.083 | 3.04 | 2.21-4.19 | 1.90-4.00 | 1.90-4.23 |
| Named ranges against lower land, March to May | 47 | 0.229 | 161 | 0.073 | 3.12 | 2.36-4.19 | 2.07-4.43 | 1.98-4.52 |
| At least 600 m against lower, June to August | 23 | 0.785 | 224 | 0.169 | 4.64 | 3.69-5.84 | 3.86-5.56 | 3.70-5.92 |
| Named ranges against lower land, June to August | 47 | 0.641 | 161 | 0.142 | 4.53 | 3.32-6.58 | 3.59-5.87 | 3.28-6.55 |
| At least 600 m against lower, September to November | 23 | 0.560 | 224 | 0.317 | 1.76 | 1.33-2.30 | 1.27-2.41 | 1.20-2.49 |
| Named ranges against lower land, September to November | 47 | 0.633 | 161 | 0.310 | 2.04 | 1.55-2.65 | 1.64-2.55 | 1.60-2.56 |
| Cap Bon, against the rest | 6 | 1.226 | 244 | 0.680 | 1.80 | 1.36-2.31 | 1.33-2.35 | 1.39-2.31 |
| Chott el Jerid, against the rest | 18 | 0.270 | 232 | 0.726 | 0.37 | 0.27-0.49 | 0.29-0.52 | 0.25-0.53 |
| Djerba, against the mainland | 1 | 0.437 | 249 | 0.694 | 0.63 | 0.32-0.97 | 0.35-1.01 | 0.31-1.05 |
| Kerkennah, against the mainland | 0 | - | 249 | - | - | - | - | - |
| Islands pooled, against the mainland | 1 | 0.437 | 249 | 0.694 | 0.63 | 0.33-1.02 | 0.33-0.99 | 0.33-1.02 |
| Islands pooled, against all the rest | 1 | 0.437 | 249 | 0.694 | 0.63 | 0.34-1.01 | 0.34-1.00 | 0.32-1.07 |
| Cap Bon against rest, December to February | 6 | 0.122 | 244 | 0.024 | 4.98 | 2.36-8.79 | 1.80-8.02 | 2.14-9.94 |
| Islands against mainland, December to February | 1 | 0.018 | 249 | 0.027 | 0.66 | 0.22-1.30 | 0.11-1.83 | 0.18-1.40 |
| Cap Bon against rest, March to May | 6 | 0.105 | 244 | 0.098 | 1.06 | 0.59-1.68 | 0.65-1.56 | 0.69-1.48 |
| Islands against mainland, March to May | 1 | 0.029 | 249 | 0.099 | 0.29 | 0.10-0.57 | 0.12-0.48 | 0.11-0.47 |
| Cap Bon against rest, June to August | 6 | 0.245 | 244 | 0.225 | 1.09 | 0.59-1.78 | 0.63-1.57 | 0.62-1.64 |
| Islands against mainland, June to August | 1 | 0.088 | 249 | 0.226 | 0.39 | 0.02-0.96 | 0.01-0.90 | 0.01-0.96 |
| Cap Bon against rest, September to November | 6 | 0.754 | 244 | 0.333 | 2.27 | 1.49-3.24 | 1.43-3.59 | 1.64-3.39 |
| Islands against mainland, September to November | 1 | 0.302 | 249 | 0.343 | 0.88 | 0.37-1.60 | 0.47-1.59 | 0.35-1.78 |

The second network, on the same 250 quarter-degree cells (`second.py`; ranges
resample whole years). FLASHMAP is the map network; WGLC is the check, and its
longer record is shown so seven FLASHMAP years cannot hide a longer-run pattern:

| Comparison | Cells | FLASHMAP 2019-2025 | Range, years | WGLC same cells and years | Range, years | WGLC 2010-2025 | Range, years |
|---|---|---|---|---|---|---|---|
| Coast against inland | 33 | 1.79 | 1.56-2.00 | 1.87 | 1.34-2.42 | 2.16 | 1.76-2.59 |
| North coast against inland | 16 | 2.13 | 1.73-2.52 | 1.95 | 1.49-2.45 | 2.48 | 1.95-3.15 |
| East coast against inland | 17 | 1.48 | 1.17-1.78 | 1.80 | 1.08-2.60 | 1.87 | 1.41-2.39 |
| Coast land against adjacent sea | 33 | 0.97 | 0.80-1.16 | 0.95 | 0.76-1.14 | 0.87 | 0.78-0.98 |
| South of 33.5 N against rest | 99 | 0.14 | 0.09-0.20 | 0.15 | 0.10-0.22 | 0.17 | 0.13-0.23 |
| Deep south against rest | 25 | 0.08 | 0.03-0.12 | 0.07 | 0.03-0.12 | 0.09 | 0.05-0.13 |
| Centre against rest | 87 | 1.14 | 1.02-1.31 | 1.47 | 1.22-1.72 | 1.40 | 1.20-1.62 |
| North against rest | 64 | 3.50 | 2.76-4.14 | 2.67 | 2.36-2.99 | 2.65 | 2.31-3.04 |
| Coast against desert interior | 33 | 8.51 | 5.73-13.28 | 8.14 | 5.14-12.89 | 7.85 | 5.95-10.69 |
| At least 600 m against lower | 23 | 2.69 | 2.23-3.18 | 2.64 | 1.94-3.50 | 2.27 | 1.85-2.80 |
| At least 1000 m against lower | 2 | 2.44 | 1.81-3.07 | 2.39 | 1.67-3.21 | 2.21 | 1.75-2.66 |
| Kroumirie against lower land | 10 | 2.27 | 1.85-2.70 | 1.77 | 1.25-2.43 | 1.56 | 1.25-1.92 |
| Dorsale against lower land | 37 | 2.88 | 2.46-3.34 | 2.79 | 2.07-3.78 | 2.33 | 1.87-2.90 |
| Named ranges pooled against lower land | 47 | 2.75 | 2.36-3.21 | 2.58 | 1.95-3.45 | 2.16 | 1.76-2.70 |
| Cap Bon against rest | 6 | 1.80 | 1.33-2.37 | 1.80 | 1.37-2.42 | 2.60 | 1.82-3.66 |
| Chott el Jerid against rest | 18 | 0.37 | 0.28-0.51 | 0.39 | 0.27-0.53 | 0.47 | 0.34-0.64 |
| Djerba against mainland | 1 | 0.63 | 0.34-0.99 | 0.78 | 0.53-1.07 | 1.14 | 0.80-1.54 |

Per claim, settled, leaning or not settled, with the coarse-cell context (250
quarter-degree cells in all; the second network is on the same cells, so there is
no coarser-repeat excuse here - where WGLC's range spans 1, that is said):

- **North busy, south quiet: settled.** North against rest 3.50 pooled
  (north against centre 1.98, centre against south 5.12); south against rest 0.14 pooled, 0.15 mean of yearly
  ratios, above 1 in 0 of 7 years, and 0.31, 0.20, 0.12 and 0.12 by season.
  WGLC repeats both (2.67 and 0.15; longer record 2.65 and 0.17). The south
  holds 66,527 counted strokes on 40.4 % of the land area; at the rest's density
  it would hold about 480,492, so its quiet is measured, not missing. The period
  halves differ in size (south 0.09 in 2019-2022, 0.21 in 2023-2025; coast
  against desert 13.50 then 5.34) but never in direction.
- **High ground and named ranges busy, with a winter reversal: settled.** At
  least 600 m 2.69 pooled, 2.70 mean of yearly ratios, above 1 in 7 of 7 years;
  the bands rise with height (100-300 m 0.72 and 300-600 m 1.07 against under
  100 m, 600-1000 m 2.42, at least 1000 m 2.52 on 2 cells), so the pooled figure
  is not one tall subset hiding: the 600-1000 m band alone carries it. WGLC
  bands agree (0.70, 1.00, 2.30). Kroumirie 2.27 and Dorsale 2.88 separately,
  pooled 2.75, above 1 in 7 of 7 years each; WGLC 1.77, 2.79 and 2.58. Winter
  is the exception in both networks (high 0.41 and 0.52; ranges 0.89 and 0.90,
  spanning 1), summer the peak (4.64 and 5.05; ranges 4.53 and 4.91). Within
  regions the high lead is smaller in the north (1.25 on 12 cells) than the
  centre (2.16 on 11), and the ranges lead likewise (1.15 north, 2.48 centre):
  the pooled figure is a centre-and-north figure, not a desert one - there is no
  high ground in the south to test. Fake high grounds from the under-600 m cells
  reach at most 1.53 (middle 0.84, 95 % range 0.53-1.22) and elevation-matched
  fake ranges at most 2.41 (middle 1.89, range 1.66-2.17, maximum reported
  separately from the range), none as high as the real 2.68 and 3.04 against the
  rest. Power: the high cells hold 163,110 counted strokes; at parity with the
  lower land they would hold about 60,604, and at Libya's high-ground ratio of
  1.85 about 112,117 - Tunisia's high ground is busier than Libya's, and far
  busier than Spain's pooled peaks at 1.31 (the ranges would hold about 150,340
  at that ratio; they hold 315,901).
- **Coast against desert and inland: settled, with the geography qualifier.**
  Coast against desert interior 8.51 pooled, 11.99 mean of yearly ratios, above
  1 in 7 of 7 years; WGLC 8.14, longer record 7.85. That is Libya's coast
  against interior (8.63) almost exactly, and the power check says the same: the
  coast holds 163,302 counted strokes, about 19,194 at the desert's density and
  about 165,643 at Libya's ratio. Coast against inland 1.79 pooled, 1.76 mean
  of yearly ratios, 7 of 7 years, WGLC 1.87 - but split by region it is 0.91 in
  the north (19 coast cells against 45 inland), 1.07 in the centre and 4.76 in
  the south (3 coast cells against 96 desert inland cells), and by season 5.70
  in winter, 2.35 in autumn, 1.12 in spring and 1.06 in summer (WGLC 6.44, 2.79,
  0.89 and 0.93). Read it as: the shore is busy when the inland is desert or
  when autumn and winter storms come off the sea, not as the shore beating the
  Dorsale behind it. North coast 2.13 and east coast 1.48 against the inland
  separately (WGLC 1.95 and 1.80; east coast above 1 in only 5 of 7 years here,
  so its lead is leaning on its own). Elevation-matched fake coasts from the
  inland reach at most 0.96 (middle 0.63, range 0.44-0.84), none as high as 1.79.
  The coast outline fits nowhere else inside Tunisia, so there is no moved-coast
  range; the fake sets carry that control.
- **Coast against the sea beside it: not settled all year, season settled.**
  0.97 pooled, 1.03 mean of yearly ratios, above 1 in 5 of 7 years; WGLC 0.95
  on the same years and 0.87 (0.78-0.98) on 2010-2025. In 33 paired land-sea
  cells the land is busier in 17 and the sea in 16, ratio of means 1.06, and 448
  of 2,000 random label swaps are as large as the observed difference; north
  coast pairs lean land (11 of 16, ratio 1.13, 145 swaps as large) and east
  coast pairs lean sea (6 of 17, ratio 0.97). By season both networks agree:
  land busier in summer (1.45; WGLC 1.34) and spring (1.21; WGLC 1.39), sea
  busier in autumn (0.86; WGLC 0.85) and winter (0.86; WGLC 0.90, spanning 1).
  At Egypt's coast/sea ratio of 0.62 the coast would hold about 104,637 strokes;
  it holds 163,302, about 168,770 at parity - Tunisia's shore is not Egypt's or
  Libya's (0.56) shore, in this network or the second.
- **Cap Bon: leaning.** 1.80 pooled, 1.90 mean of yearly ratios, above 1 in 6 of
  7 years, WGLC 1.80 and 2.60 on the longer record; but six cells, all coast,
  winter 4.98 and autumn 2.27 against spring 1.06 and summer 1.09, halves 2.11
  then 1.40, 43 of 157 moved outlines as high (middle 0.56, 95 % range
  0.10-2.82, maximum 3.22, range and maximum separate), and elevation-matched
  fake Cap Bons reach 1.80 or more in 25 of 2,000 sets. A busy autumn-winter
  peninsula, not a settled Cap Bon effect beyond being coast.
- **Chott el Jerid: settled quiet as a place, salt not shown.** 0.37 pooled,
  0.40 mean of yearly ratios, above 1 in 0 of 7 years, WGLC 0.39 and 0.47; but
  45 of 84 moved outlines are as quiet (middle 0.50, range 0.13-2.82, maximum
  2.97), because much of the south is as quiet. Nothing here separates the salt
  flats from the desert around them.
- **Islands: not settled, and barely testable.** Djerba is 1 quarter-degree cell
  (1,963 counted strokes, 0.63 pooled, 0.68 mean of yearly ratios, above 1 in 2
  of 7 years; WGLC 0.78 same years, 1.14 longer record) and Kerkennah's ring
  holds no cell centre, so it has no figure at all; the pooled-islands outline
  moved elsewhere is as high in 122 of 249 places and as low in 127. One cell is
  not an island test, and the longer WGLC record, which counts the most strokes,
  points the other way.

The busiest cell centre is 35.875 N, 9.125 E in the Dorsale (2.528 strokes per
km2 a year, mean elevation 852 m) in FLASHMAP; WGLC puts its busiest cell on the
east coast at 35.125 N, 10.875 E (2.253), so the single brightest square is not
settled between networks, although they rank all 250 cells alike (0.97). The
quietest cell is 31.875 N, 9.125 E in the deep south (0.030). By latitude band,
35-36 N holds 35.9 % of strokes and 36-37 N 31.2 %, against 0.3 % at 30-31 N and
0.7 % at 31-32 N. Counted strokes by year run from 64,223 in 2022 to 171,992 in
2019, with the ten busiest days holding 19.7 % of all strokes and 1,490 of 2,557
days holding none in Tunisia, so the storm-day ranges, not the stroke count, are
the honest uncertainty. Elevation is from the Copernicus DEM GLO-90 (European
Space Agency, free to use with attribution), averaged over each 0.1 degree cell
and then over the quarter-degree cells; borders are Natural Earth, taken as
drawn. Licence: FLASHMAP CC BY 4.0 in the record and file, CC BY-SA badge in its
README, stricter reading followed; WGLC CC BY-SA 4.0 followed (record field CC
BY, text and README CC BY-SA).
