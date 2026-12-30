# Moldova: does lightning prefer the Codri hills, the Prut and Dniester river corridors, the big reservoirs, or the north over the Bugeac steppe south?

**Answer:** on the year as a whole, nothing here is settled — the map is
remarkably flat — and the one pattern that repeats in both networks is a
seasonal turn: spring leans north and to the hills, autumn goes south to the
Bugeac steppe, the autumn half settled in both networks and the spring half
only leaning. The 64 cells of mean elevation at least 200 m get 0.92 times the
lower land pooled (range 0.77-1.12 spanning 1), 0.94 as a mean of yearly
ratios, ahead in only 5 of 16 years, and every band from 100 m up sits at
0.93 to 1.04 against the under-100 m land band by band, with no step up at any
height. The Codri hills (17 cells, mean elevation 234 m) get 0.92 against the
low land pooled but 1.03 as a mean of yearly ratios, the northern plateau
hills (32 cells) 0.89 either way, and pooled together 0.88 against the rest,
ahead in 3 of 16 years; at coarser cells neither network shows a hill lead
(FLASHMAP 1.06, range 0.62-1.46 spanning 1, on 5 quarter-degree cells against
WGLC 1.06 on the same cells; high ground FLASHMAP 1.02, range 0.61-1.40, on 7
cells), so no annual hill lead is settled. The river corridors are level: the
Prut 0.93 against the rest, the Dniester 1.02, pooled 0.99 (0.93-1.05), and
FLASHMAP leans the same way or quieter (Prut 0.86, Dniester 1.00, pooled 0.94,
range 0.86-1.01, on 20 quarter-degree cells against WGLC 0.91). The two big
reservoirs pooled get 1.05 against the rest (0.93-1.16) but 0.95 as a mean of
yearly ratios, and FLASHMAP puts them at 0.99 (0.79-1.12) on its 2
quarter-degree cells against WGLC 1.15 on the same cells, so that is not
settled either: Costești-Stânca 0.92 here and 1.15 in FLASHMAP's single cell,
Dubăsari 1.14 here and 0.83 in FLASHMAP's single cell, the two reservoirs
disagreeing with the second network in opposite directions. The north against
the south is 0.91 on the year (0.65-1.25), 0.96 as a mean of yearly ratios,
ahead in 6 of 16 years, and FLASHMAP has it the other way round at 1.03
(0.71-1.28, on 18 cells against 7), so no annual north-south lead is settled.
The Bugeac steppe gets 0.97 against the other under-150 m land on the year
(0.75-1.23), 1.22 as a mean of yearly ratios, and FLASHMAP 0.85 (0.58-1.12, on
6 cells). What does repeat is the season: in September to November the north
gets 0.29 times the south here (0.12-0.88) and 0.23 in FLASHMAP (0.13-0.55),
the Bugeac steppe 1.61 against the other low land here (0.76-2.37 spanning 1)
and a settled 1.65 in FLASHMAP (1.16-2.37), and the pooled hills 0.48 here
and 0.47 in FLASHMAP; in March to May it turns round, the north 1.56 against
the south here (0.83-2.39 spanning 1) and 1.96 in FLASHMAP (0.64-2.72
spanning 1), the Bugeac 0.79 here and 0.64 in FLASHMAP (0.48-0.94), the hills
1.04 here and 1.47 in FLASHMAP (0.72-1.74 spanning 1) — leaning north in
spring in both networks, settled south in autumn, and level over the year
because the two seasons cancel. The busiest cell in the country (47.3 N,
28.4 E, 0.71 strokes per km2 a year, mean elevation 156 m) is in the centre,
and the quietest (47.8 N, 28.3 E, 0.25, 140 m) just north of it, which is the
flat map in miniature: the centre-east is brightest on the map and the
north-west and south-west darkest, but no pre-picked feature owns the pattern.

**Method:** the 391 cells of the grid are grouped by their mean elevation
(`elevation.csv`, from the Copernicus DEM; see below), each band shown
separately so a pooled "hills" figure cannot hide where an effect lives. The
Codri hills (cells centred 46.9-47.6 N, 27.9-28.9 E, mean elevation at least
200 m) and the northern plateau hills (48.0-48.55 N, 26.9-28.3 E, at least
200 m) are tested separately and pooled, the pooled group being their union
and no other hills; the Prut and Dniester corridors are the cells whose centre
lies within 0.12 degrees of a fixed line down each river (the points are in
`test.py`), separately and pooled; the Costești-Stânca reservoir
(47.75-47.95 N, 27.1-27.4 E) and the Dubăsari reservoir (47.2-47.5 N,
29.1-29.4 E), shore and water cells together, separately and pooled; the north
(centres at or north of 47.8 N) against the south (at or south of 46.3 N) and
the centre between them; and the Bugeac steppe (45.4-46.3 N, 28.0-30.0 E,
under 150 m) against the other under-150 m land. All boxes, thresholds and
river lines were fixed in advance from the map of the hills, rivers,
reservoirs and steppe, before any figures were looked at. The border outline
is taken as drawn in the repo border file, the whole of it, including the land
east of the Dniester that the outline includes; no cell is added or removed by
hand. Each comparison is pooled and as a mean of yearly ratios, because
grouping can flip a result. No two elevation bands overlap, so no stroke is
counted twice within either grouping; the reservoir and river groups can share
cells and are never added together. The ranges (95 %) come from resampling
whole years, and separately whole months, 2,000 times. Strokes arrive in
storms, so single strokes are not independent; with monthly data the year and
the month are the clusters that can be resampled. That is the monthly-data
adaptation of resampling whole storm days. Chance: the pooled-hill, Codri,
reservoir, Bugeac and river outlines are each moved to every other place they
fit inside the country outline, range and maximum reported separately; fake
high grounds are same-size sets drawn from the cells under 200 m; fake Codri
hills, pooled hills, reservoirs and river corridors are same-size sets matched
band by band on the real group's elevation bands; fake Bugeacs are same-size
sets from the under-150 m land outside the Bugeac; fake norths are same-size
sets from the rest of the country. The data is a count per month and cell of
about 9 km, so masts cannot be tested; the minimum feature these cells can
show is a hill range, a river corridor, a large reservoir or a steppe. The
numbers per km2 are about four times too low (quality.md); the ratios do not
depend on that.

| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |
|---|---|---|---|---|---|---|---|
| At least 250 m | 8 | 0.39 | 68 | 0.40 | 0.98 | 0.76-1.25 | 0.77-1.22 |
| 200 to 250 m | 56 | 0.38 | 68 | 0.40 | 0.93 | 0.74-1.19 | 0.74-1.16 |
| 150 to 200 m | 116 | 0.40 | 68 | 0.40 | 1.00 | 0.87-1.16 | 0.86-1.17 |
| 100 to 150 m | 143 | 0.42 | 68 | 0.40 | 1.04 | 0.97-1.12 | 0.95-1.15 |
| **At least 200 m, pooled, against under 200 m** | 64 | 0.38 | 327 | 0.41 | 0.92 | 0.77-1.12 | 0.78-1.07 |
| At least 250 m, pooled, against under 250 m | 8 | 0.39 | 383 | 0.41 | 0.97 | 0.82-1.14 | 0.83-1.12 |
| At least 200 m, June to August | 64 | 0.27 | 327 | 0.29 | 0.93 | 0.78-1.13 | 0.77-1.11 |
| At least 200 m, September to November | 64 | 0.02 | 327 | 0.04 | 0.57 | 0.36-0.99 | 0.39-0.92 |
| At least 200 m, December to February | 64 | 0.00 | 327 | 0.00 | 1.98 | 0.00-6.01 | 0.00-6.60 |
| At least 200 m, March to May | 64 | 0.09 | 327 | 0.08 | 1.07 | 0.79-1.44 | 0.78-1.42 |
| Codri hills (at least 200 m in its box) against the under-100 m land | 17 | 0.37 | 68 | 0.40 | 0.92 | 0.74-1.12 | 0.73-1.12 |
| Northern plateau hills (at least 200 m in its box) against the under-100 m land | 32 | 0.36 | 68 | 0.40 | 0.89 | 0.63-1.24 | 0.65-1.19 |
| **Named hills pooled, against under 200 m** | 49 | 0.36 | 327 | 0.41 | 0.89 | 0.72-1.10 | 0.73-1.05 |
| Named hills pooled, against the rest of the country | 49 | 0.36 | 342 | 0.41 | 0.88 | 0.72-1.10 | 0.73-1.04 |
| Named hills pooled, June to August | 49 | 0.26 | 342 | 0.29 | 0.90 | 0.74-1.10 | 0.73-1.07 |
| Named hills pooled, September to November | 49 | 0.02 | 342 | 0.04 | 0.48 | 0.28-0.86 | 0.29-0.84 |
| Named hills pooled, December to February | 49 | 0.00 | 342 | 0.00 | 2.70 | 0.00-8.84 | 0.00-9.25 |
| Named hills pooled, March to May | 49 | 0.09 | 342 | 0.08 | 1.04 | 0.70-1.48 | 0.69-1.47 |
| Named hills pooled against the Bugeac steppe | 49 | 0.36 | 42 | 0.41 | 0.90 | 0.64-1.23 | 0.64-1.22 |
| Prut corridor against the rest of the country | 40 | 0.38 | 351 | 0.41 | 0.93 | 0.78-1.13 | 0.77-1.12 |
| Dniester corridor against the rest of the country | 73 | 0.41 | 318 | 0.40 | 1.02 | 0.94-1.10 | 0.91-1.13 |
| **Pooled river corridors against the rest of the country** | 113 | 0.40 | 278 | 0.41 | 0.99 | 0.93-1.05 | 0.91-1.07 |
| Pooled river corridors, June to August | 113 | 0.28 | 278 | 0.28 | 1.00 | 0.93-1.08 | 0.90-1.11 |
| Pooled river corridors, September to November | 113 | 0.04 | 278 | 0.04 | 0.95 | 0.82-1.17 | 0.78-1.16 |
| Pooled river corridors, December to February | 113 | 0.00 | 278 | 0.00 | 1.35 | 0.21-5.79 | 0.16-6.50 |
| Pooled river corridors, March to May | 113 | 0.08 | 278 | 0.08 | 0.96 | 0.80-1.22 | 0.78-1.23 |
| Costesti-Stanca reservoir cells against the rest of the country | 5 | 0.38 | 386 | 0.41 | 0.92 | 0.74-1.10 | 0.68-1.19 |
| Dubasari reservoir cells against the rest of the country | 7 | 0.46 | 384 | 0.40 | 1.14 | 0.94-1.33 | 0.92-1.36 |
| **Pooled big reservoirs against the rest of the country** | 12 | 0.43 | 379 | 0.40 | 1.05 | 0.93-1.16 | 0.91-1.19 |
| Pooled big reservoirs, June to August | 12 | 0.32 | 379 | 0.28 | 1.15 | 1.04-1.26 | 0.99-1.31 |
| Pooled big reservoirs, September to November | 12 | 0.03 | 379 | 0.04 | 0.66 | 0.43-1.02 | 0.39-0.98 |
| Pooled big reservoirs, December to February | 12 | 0.00 | 379 | 0.00 | 0.00 | 0.00-0.00 | 0.00-0.00 |
| Pooled big reservoirs, March to May | 12 | 0.08 | 379 | 0.08 | 0.92 | 0.62-1.22 | 0.59-1.25 |
| **North (at or north of 47.8 N) against the south (at or south of 46.3 N)** | 94 | 0.37 | 50 | 0.41 | 0.91 | 0.65-1.25 | 0.65-1.28 |
| North against the centre | 94 | 0.37 | 247 | 0.42 | 0.88 | 0.68-1.10 | 0.68-1.09 |
| South against the centre | 50 | 0.41 | 247 | 0.42 | 0.97 | 0.76-1.22 | 0.72-1.28 |
| North against south, June to August | 94 | 0.25 | 50 | 0.27 | 0.92 | 0.64-1.31 | 0.61-1.36 |
| North against south, September to November | 94 | 0.02 | 50 | 0.07 | 0.29 | 0.12-0.88 | 0.12-0.85 |
| North against south, December to February | 94 | 0.00 | 50 | 0.00 | 0.13 | 0.00-0.98 | 0.00-1.01 |
| North against south, March to May | 94 | 0.10 | 50 | 0.06 | 1.56 | 0.83-2.39 | 0.83-2.38 |
| **Bugeac steppe against the other under-150 m land** | 42 | 0.41 | 169 | 0.42 | 0.97 | 0.75-1.23 | 0.72-1.31 |
| Bugeac steppe against the rest of the country | 42 | 0.41 | 349 | 0.41 | 1.00 | 0.79-1.28 | 0.75-1.34 |
| Bugeac steppe against the other low land, June to August | 42 | 0.27 | 169 | 0.29 | 0.93 | 0.63-1.26 | 0.63-1.30 |
| Bugeac steppe against the other low land, September to November | 42 | 0.07 | 169 | 0.04 | 1.61 | 0.76-2.37 | 0.61-3.13 |

## What the table says, group by group

The hills do not lead on the year, in either network, and the period halves
flip them: the high ground gets 0.83 in 2010-2017 and 1.02 in 2018-2025, the
pooled hills 0.78 and 0.99, the Codri 0.80 and 1.04 against the low land, so
even the direction is not settled. Within the north the high cells get 1.00
against the northern lower land (39 cells against 55) and within the centre
0.93 (25 against 222); there are no high cells in the south to test. The high
ground holds 32,195 counted strokes on 16.2 % of the area: at parity with the
lower land it would hold 34,910, at Hungary's high-ground ratio of 1.25 it
would hold 43,637, and at Romania's at-least-700 m ratio of 1.45 it would
hold 50,619, so a Romania-strength hill effect is ruled out here and a small
one is not — these are 200 m hills, not Carpathians, and the test can only say
they do not behave like mountains. Same-size random sets of cells under 200 m
drawn as fake high grounds get a middle figure of 1.01 against the rest (95 %
range 0.97 to 1.07, maximum 1.10) and all 2,000 of them are as high as the
real high ground's 0.92; elevation-matched fake pooled hills get a middle
0.93 (0.90 to 0.95, maximum 0.96), all 2,000 as high as the real 0.88; and
the pooled-hill outline moved to the 19 other places it fits inside the
country gets a middle 0.88, a 95 % range of 0.87 to 0.94 and a maximum of
0.95, with 8 of the 19 as high as the real one. The Codri outline moved to 87
other places gets a middle 0.99 (0.90 to 1.21, maximum 1.26), 81 of them as
high as the real 0.91. By season the hills are an autumn-quiet, spring-level
group: pooled hills 0.90 in June to August, 0.48 in September to November,
1.04 in March to May, and FLASHMAP repeats the autumn quietness (0.47, range
0.28-1.03, on 5 cells) and leans busy in spring (1.47, range 0.72-1.74).

The rivers are level, and that is the most settled annual figure here because
the corridors are large: pooled 113 cells holding 28.7 % of the strokes on
28.9 % of the area, 0.99 pooled (0.93-1.05), 1.03 as a mean of yearly ratios,
ahead in 7 of 16 years, both halves near level (1.01 and 0.96), north of
47 N 1.00 and south of it 0.97. The Prut corridor (40 cells, mean elevation
104 m) leans quiet at 0.93 and the Dniester corridor (73 cells, 140 m) leans
busy at 1.02, and FLASHMAP leans the same way on both (0.86 on 6 cells and
1.00 on 14 cells) with the pooled figure a little quieter (0.94, range
0.86-1.01, on 20 cells against WGLC 0.91 on the same cells), so a river lead
is not settled and a small river quietness in the second network is only
leaning. Elevation-matched fake river corridors get a middle 0.99 (0.96 to
1.03, maximum 1.05), 1,278 of 2,000 as high as the real one; the pooled
corridor outline fits nowhere else inside the country, the Prut outline fits
in 2 other places and both do better (middle 1.00, maximum 1.03), and the
Dniester outline fits in 1 other place at 1.01. At parity the corridors would
hold 61,874 counted strokes against the 61,086 they hold. By season the
corridors are level in summer (1.00), a little quiet in autumn (0.95 here,
0.83 in FLASHMAP) and spring (0.96 here, 0.84 in FLASHMAP).

The reservoirs are the opposite of settled: pooled 12 cells, 1.05 pooled
(0.93-1.16) but 0.95 as a mean of yearly ratios, ahead in 7 of 16 years, both
halves just above level (1.07 and 1.04), summer 1.15 (1.04-1.26) and autumn
0.66, and FLASHMAP at 0.99 (0.79-1.12) on 2 quarter-degree cells against
WGLC 1.15 on the same cells and years, with the summer figure repeated
(FLASHMAP 1.09) and the autumn quietness settled in the second network (0.39,
range 0.26-0.69). Separately they disagree with FLASHMAP in opposite
directions on single coarse cells, Costești-Stânca 0.92 here (halves 0.73 and
1.13) against FLASHMAP 1.15, Dubăsari 1.14 here (halves 1.31 and 0.97)
against FLASHMAP 0.83, so neither reservoir's annual figure is settled.
Elevation-matched fake reservoirs get a middle 1.02 (0.92 to 1.13, maximum
1.22), 545 of 2,000 as high as the real 1.05, and the reservoir outline moved
to the 7 other places it fits gets a middle 1.01, a 95 % range of 0.84 to
1.13 and a maximum of 1.13, 2 of the 7 as high. What the pooled figure does
rule out is lake quietness of the North Macedonian kind: the reservoirs hold
6,837 counted strokes, at parity they would hold 6,488, at North Macedonia's
pooled-lakes ratio of 0.59 they would hold 3,828, and at Hungary's Lake
Balaton ratio of 0.93 they would hold 6,034.

The north-south turn is the result, and it is seasonal, not annual. On the
year the north (94 cells, mean elevation 189 m) gets 0.91 against the south
(50 cells, 107 m), 0.88 against the centre, and the south 0.97 against the
centre, all ranges spanning 1, the halves moving from 0.82 to 1.00, and
FLASHMAP's annual figure the other way round (1.03, range 0.71-1.28, on 18
cells against 7, against WGLC 1.08 on the same cells), so no annual lead is
settled in either direction; same-size fake norths drawn from the rest of the
country get a middle 1.02 against the south (1.00 to 1.05, maximum 1.08), all
2,000 as high as the real 0.91. By season it turns: north against south 0.92
in June to August, 0.29 in September to November (0.12-0.88) and 1.56 in
March to May (0.83-2.39), and FLASHMAP repeats both ends, autumn settled at
0.23 (0.13-0.55) and spring leaning at 1.96 (0.64-2.72), with the Bugeac
steppe carrying the southern autumn (1.61 here, settled 1.65 in FLASHMAP,
range 1.16-2.37, on 6 cells) and going quiet in spring (0.79 here, 0.64 in
FLASHMAP, range 0.48-0.94). The Bugeac's annual figure is level either way
(0.97 here, 0.85 in FLASHMAP), its halves 1.02 and 0.93, all 42 of its cells
west of 29 E so there is no east-west split to show, fake Bugeacs get a middle
1.01 (0.95 to 1.06, maximum 1.11) with 1,729 of 2,000 as high as the real
one, and its outline moved to 54 other places gets a middle 1.01 (0.90 to
1.12, maximum 1.13), 30 as high. At parity the Bugeac would hold 24,065
counted strokes against the 23,450 it holds; at Romania's Danube-delta ratio
of 0.51 it would hold 12,273 and at Slovenia's Pannonian-plain ratio of 0.57
it would hold 13,717, so this steppe is not a quiet plain or delta on the
year — it is a spring-quiet, autumn-busy one, and the autumn is where its
strokes are. Winter figures rest on almost no strokes in either network and
settle nothing.

## The second network

FLASHMAP ground strokes (GLD360, daily, 0.25 degrees, 2019-2025), read with
lat and lon as the south-west corners of its cells, on the 68 quarter-degree
cells whose centre is inside the outline, 63 of them with height known from
`elevation.csv`. WGLC has 0.24 times FLASHMAP's ground strokes here, the two
rank the cells alike (rank correlation 0.85), and they do not agree on the
busiest cell (quality.md). Per claim: the high ground and pooled hills show no
lead at coarser cells in either network (FLASHMAP 1.02 and 1.06, ranges
spanning 1, on 7 and 5 cells), so the annual hill question is not settled and
rests on neither network; the river corridors lean quiet in FLASHMAP (pooled
0.94, range 0.86-1.01, on 20 cells) where WGLC on the same cells is 0.91, so
level-to-quiet is the shared reading; the reservoirs are level in FLASHMAP
(0.99, range 0.79-1.12, on 2 cells) against WGLC 1.15 on the same cells, not
settled; the north against the south is level-to-north in FLASHMAP on the
year (1.03) where the full WGLC record leans south (0.91), not settled; and
the seasonal turn repeats, autumn settled in both networks (north against
south 0.23 in FLASHMAP, Bugeac 1.65 settled, hills 0.47, reservoirs 0.39
settled) and spring leaning north in both (1.96 in FLASHMAP, ranges spanning
1). Across the borders, on the quarter-degree cells inside Moldova's bounding
box, WGLC/FLASHMAP is 0.28 on 63 Romanian cells and 0.24 on 59 Ukrainian
cells at similar FLASHMAP densities (1.61 and 1.67 ground strokes per km2 a
year against Moldova's 1.57), so the flat annual map and the seasonal turn are
not a border effect of either network, and Romania's settled Carpathian lead
(1.45 at at least 700 m, countries/RO) simply has no Moldovan counterpart at
200 m.

| Cells | Season | Cells | Other cells | FLASHMAP | Range | WGLC, same cells and years | Range |
|---|---|---|---|---|---|---|---|
| Mean height at least 200 m, against lower | All year | 7 | 56 | 1.02 | 0.61-1.40 | 1.06 | 0.63-1.43 |
| Mean height at least 200 m, against lower | June to August | 7 | 56 | 1.03 | 0.60-1.48 | 1.09 | 0.66-1.54 |
| Mean height at least 200 m, against lower | September to November | 7 | 56 | 0.43 | 0.27-0.89 | 0.42 | 0.25-1.09 |
| Mean height at least 200 m, against lower | December to February | 7 | 56 | 0.35 | 0.00-5.42 | 0.00 | 0.00-0.00 |
| Mean height at least 200 m, against lower | March to May | 7 | 56 | 1.35 | 0.70-1.58 | 1.37 | 0.76-1.63 |
| Codri hills, against the under-100 m land | All year | 2 | 11 | 1.12 | 0.76-1.62 | 1.22 | 0.75-1.93 |
| Codri hills, against the under-100 m land | June to August | 2 | 11 | 1.09 | 0.78-1.96 | 1.29 | 0.93-2.41 |
| Codri hills, against the under-100 m land | September to November | 2 | 11 | 0.50 | 0.23-1.58 | 0.38 | 0.09-2.66 |
| Codri hills, against the under-100 m land | December to February | 2 | 11 | 0.00 | 0.00-0.00 | 0.00 | 0.00-0.00 |
| Codri hills, against the under-100 m land | March to May | 2 | 11 | 2.16 | 0.74-3.47 | 2.08 | 0.78-3.17 |
| Northern plateau hills, against the under-100 m land | All year | 3 | 11 | 0.99 | 0.39-1.62 | 1.05 | 0.41-1.73 |
| Northern plateau hills, against the under-100 m land | June to August | 3 | 11 | 0.96 | 0.39-1.64 | 1.07 | 0.47-1.71 |
| Northern plateau hills, against the under-100 m land | September to November | 3 | 11 | 0.22 | 0.10-0.54 | 0.18 | 0.12-0.38 |
| Northern plateau hills, against the under-100 m land | December to February | 3 | 11 | 0.42 | 0.00-11.38 | 0.00 | 0.00-0.00 |
| Northern plateau hills, against the under-100 m land | March to May | 3 | 11 | 2.12 | 0.48-3.50 | 2.23 | 0.42-4.02 |
| Named hills pooled, against the rest | All year | 5 | 58 | 1.06 | 0.62-1.46 | 1.06 | 0.63-1.43 |
| Named hills pooled, against the rest | June to August | 5 | 58 | 1.05 | 0.63-1.50 | 1.09 | 0.68-1.54 |
| Named hills pooled, against the rest | September to November | 5 | 58 | 0.47 | 0.28-1.03 | 0.40 | 0.23-1.14 |
| Named hills pooled, against the rest | December to February | 5 | 58 | 0.51 | 0.00-7.85 | 0.00 | 0.00-0.00 |
| Named hills pooled, against the rest | March to May | 5 | 58 | 1.47 | 0.72-1.74 | 1.38 | 0.73-1.63 |
| Prut corridor, against the rest | All year | 6 | 57 | 0.86 | 0.71-1.08 | 0.90 | 0.74-1.12 |
| Prut corridor, against the rest | June to August | 6 | 57 | 0.90 | 0.71-1.16 | 0.94 | 0.72-1.21 |
| Prut corridor, against the rest | September to November | 6 | 57 | 0.87 | 0.70-1.25 | 0.96 | 0.53-1.39 |
| Prut corridor, against the rest | December to February | 6 | 57 | 0.85 | 0.00-14.10 | 0.00 | 0.00-0.00 |
| Prut corridor, against the rest | March to May | 6 | 57 | 0.65 | 0.53-1.04 | 0.75 | 0.61-1.14 |
| Dniester corridor, against the rest | All year | 14 | 49 | 1.00 | 0.82-1.14 | 0.94 | 0.76-1.08 |
| Dniester corridor, against the rest | June to August | 14 | 49 | 1.02 | 0.80-1.16 | 0.98 | 0.76-1.13 |
| Dniester corridor, against the rest | September to November | 14 | 49 | 0.85 | 0.71-0.99 | 0.75 | 0.52-0.81 |
| Dniester corridor, against the rest | December to February | 14 | 49 | 2.11 | 0.00-3.84 | 2.62 | 0.00-5.27 |
| Dniester corridor, against the rest | March to May | 14 | 49 | 0.96 | 0.85-1.34 | 0.89 | 0.65-1.23 |
| Pooled river corridors, against the rest | All year | 20 | 43 | 0.94 | 0.86-1.01 | 0.91 | 0.82-0.99 |
| Pooled river corridors, against the rest | June to August | 20 | 43 | 0.98 | 0.87-1.04 | 0.96 | 0.86-1.03 |
| Pooled river corridors, against the rest | September to November | 20 | 43 | 0.83 | 0.69-1.01 | 0.79 | 0.55-0.94 |
| Pooled river corridors, against the rest | December to February | 20 | 43 | 1.82 | 0.43-3.38 | 1.60 | 0.00-3.22 |
| Pooled river corridors, against the rest | March to May | 20 | 43 | 0.84 | 0.74-1.18 | 0.81 | 0.70-1.12 |
| Costesti-Stanca reservoir, against the rest | All year | 1 | 62 | 1.15 | 0.80-1.46 | 1.32 | 1.02-1.55 |
| Costesti-Stanca reservoir, against the rest | June to August | 1 | 62 | 1.34 | 0.86-1.82 | 1.69 | 1.22-2.23 |
| Costesti-Stanca reservoir, against the rest | September to November | 1 | 62 | 0.35 | 0.09-0.72 | 0.18 | 0.07-0.47 |
| Costesti-Stanca reservoir, against the rest | December to February | 1 | 62 | 0.00 | 0.00-0.00 | 0.00 | 0.00-0.00 |
| Costesti-Stanca reservoir, against the rest | March to May | 1 | 62 | 0.65 | 0.51-1.16 | 0.73 | 0.31-1.05 |
| Dubasari reservoir, against the rest | All year | 1 | 62 | 0.83 | 0.52-1.22 | 0.97 | 0.51-1.52 |
| Dubasari reservoir, against the rest | June to August | 1 | 62 | 0.84 | 0.47-1.26 | 1.03 | 0.43-1.72 |
| Dubasari reservoir, against the rest | September to November | 1 | 62 | 0.44 | 0.30-0.67 | 0.41 | 0.26-0.62 |
| Dubasari reservoir, against the rest | December to February | 1 | 62 | 2.70 | 0.00-4.34 | 0.00 | 0.00-0.00 |
| Dubasari reservoir, against the rest | March to May | 1 | 62 | 1.01 | 0.27-1.44 | 1.09 | 0.37-1.38 |
| Pooled big reservoirs, against the rest | All year | 2 | 61 | 0.99 | 0.79-1.12 | 1.15 | 0.85-1.35 |
| Pooled big reservoirs, against the rest | June to August | 2 | 61 | 1.09 | 0.91-1.29 | 1.36 | 1.08-1.63 |
| Pooled big reservoirs, against the rest | September to November | 2 | 61 | 0.39 | 0.26-0.69 | 0.30 | 0.24-0.46 |
| Pooled big reservoirs, against the rest | December to February | 2 | 61 | 1.34 | 0.00-2.14 | 0.00 | 0.00-0.00 |
| Pooled big reservoirs, against the rest | March to May | 2 | 61 | 0.83 | 0.50-1.13 | 0.91 | 0.44-1.10 |
| North, against the south | All year | 18 | 7 | 1.03 | 0.71-1.28 | 1.08 | 0.62-1.49 |
| North, against the south | June to August | 18 | 7 | 1.09 | 0.81-1.36 | 1.26 | 1.00-1.47 |
| North, against the south | September to November | 18 | 7 | 0.23 | 0.13-0.55 | 0.17 | 0.11-0.66 |
| North, against the south | December to February | 18 | 7 | 0.05 | 0.00-0.81 | 0.00 | 0.00-0.00 |
| North, against the south | March to May | 18 | 7 | 1.96 | 0.64-2.72 | 1.96 | 0.55-3.20 |
| Bugeac steppe, against the other under-150 m land | All year | 6 | 26 | 0.85 | 0.58-1.12 | 0.90 | 0.55-1.31 |
| Bugeac steppe, against the other under-150 m land | June to August | 6 | 26 | 0.78 | 0.53-1.11 | 0.76 | 0.44-1.15 |
| Bugeac steppe, against the other under-150 m land | September to November | 6 | 26 | 1.65 | 1.16-2.37 | 1.92 | 1.00-2.59 |
| Bugeac steppe, against the other under-150 m land | December to February | 6 | 26 | 2.12 | 0.85-12.74 | 0.00 | 0.00-0.00 |
| Bugeac steppe, against the other under-150 m land | March to May | 6 | 26 | 0.64 | 0.48-0.94 | 0.71 | 0.55-1.03 |

## Elevation, and reproducing this

`elevation.csv` is the mean, 90th percentile and maximum elevation and the
above-sea-level share of sampled points in each grid cell, from the Copernicus
DEM GLO-90 (European Space Agency, free to use with attribution; tiles
N45-N48, E026-E030), sampled every tenth point in each direction. The highest
sampled point is 428 m and the highest cell mean 276 m. Sampled points above
sea level count as land, so reservoir surfaces count too.

`python3 test.py FILE` (the WGLC file `fetch.py` keeps) prints every figure
above from the first table; `python3 second.py WGLC FLASHMAP` prints the
second table and the border-strip figures. Licence: WGLC CC BY-SA 4.0 followed
(the record field says CC BY, the text and README say CC BY-SA, the stricter
one followed as in VE, CY, ME, GR, AM, GE, AZ, LB, IL, AL, BA, HR, RS, MK, BG,
RO, HU and SI). FLASHMAP CC BY 4.0 in record and file, CC BY-SA in its README.
Borders: Natural Earth, public domain.
