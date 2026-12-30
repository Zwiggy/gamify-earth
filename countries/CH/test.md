# Switzerland: does lightning prefer the Alps, the Jura, the big lakes, or the Plateau?

**In short:** the southern lowland (Ticino) gets the most, about 2.7 times the Plateau,
and the named high Alps get less than the rest of the country in all three networks
compared here. The rest is not settled. High ground as a whole is level in two
networks (0.96 and 1.02) but gets less than half as much as the lower land in the third,
the German one (0.46), which counts by far the most strokes. The lakes are quiet in this
network and busy in the German one, and the Plateau's low figure turns round there too.

**Answer, in full:** in this network, the middle heights and the southern lowland; not
the highest Alps, and not the western lakes. The bands peak in the middle: cells of mean elevation
1,000-1,500 m get 1.28 times the under-700 m land, then 700-1,000 m 1.17,
1,500-2,000 m 1.21 and at least 2,000 m 0.99, so the pooled high ground (at least
1,500 m, 179 cells) is level with the lower land pooled, 0.96 (range 0.86-1.07),
1.02 as a mean of yearly ratios, ahead in 8 of 16 years — no lead in either network
at coarser cells either (FLASHMAP 1.02, range 0.78-1.32, on 28 quarter-degree cells
against WGLC 0.97 on the same cells and years; a level result in both is not a lead
repeated, it is a lead neither network finds), and that level figure hides a split:
north of 46.35 N the high ground gets 1.08 times the lower land and south of it
0.55. The named Alps pooled are quiet, 0.69 times the rest of the country
(0.63-0.78), ahead in only 1 of 16 years, and FLASHMAP repeats that quietness
settled (0.77, range 0.61-0.92, against WGLC 0.74 on the same 18 cells and years):
the Pennine Alps get 0.57 times the low land, the Bernese 0.77 and the Graubünden
Alps 1.01, and the Jura 0.88 (0.80-0.95). The big lakes pooled are quiet in summer
and level to busy outside it, and split by geography: Geneva 0.65 and Neuchâtel 0.59
times the rest, Constance 0.99, Zurich 1.10 and Lucerne 1.36; pooled they get 0.86
(0.79-0.94), ahead in 2 of 16 years, 0.80 in summer and 1.12-1.53 in the other
seasons, and at coarser cells FLASHMAP only leans the same way (0.89, range
0.76-1.01 spanning 1, on 11 quarter-degree cells against WGLC 0.90), so the pooled
lake quietness rests mostly on this network and on the two western lakes, and a
third network north of 46 N, the DWD grid, reverses it (pooled lakes 1.19, range
1.08-1.30, against WGLC 0.90 on the same cells and years), while agreeing that the
Alps and Jura are quiet (pooled Alps 0.40, high ground 0.46). The
Plateau gets 0.73 times the other under-700 m land, but that other low land is
mostly the southern lowland, which gets 2.68 times the Plateau pooled (2.16-3.57),
ahead in all 16 years, and FLASHMAP repeats it settled on its one southern
quarter-degree cell (3.84, range 2.80-5.62, against WGLC 2.92). The south as a whole
gets 1.15 times the north pooled, but the second network puts it higher on the same
cells and years (FLASHMAP 1.08, range 0.93-1.23, against WGLC 0.85), so that pooled
figure is not settled between networks; what is settled is its shape, a busy southern
lowland (2.80 against the northern low land) under quiet southern high ground (0.58
against the northern high ground).

**Method:** the 490 cells of the grid are grouped by their mean elevation
(`elevation.csv`, from the Copernicus DEM; see below), each band shown separately so
a pooled "mountains" figure cannot hide where an effect lives. Switzerland is a high
country — Monte Rosa is 4,634 m and 111 cells average at least 2,000 m — so the bands
are Switzerland's own: at least 2,000 m, 1,500-2,000, 1,000-1,500 and 700-1,000 m
against the under-700 m land, pooled at least 1,500 m against under 1,500 m. The Jura
(cells centred 46.95-47.65 N, 6.05-7.85 E, mean elevation at least 700 m) and three
named Alpine groups at least 1,500 m — the Bernese Alps (46.35-46.85 N, 7.35-8.35 E),
the Pennine Alps (45.85-46.35 N, 7.05-8.15 E) and the Graubünden Alps (46.35-46.95 N,
9.35-10.45 E) — are tested separately and the Alps pooled. The big lakes are tested by
rectangles fixed in advance following each lake, shore and water cells together, as
the big lakes are tested in North Macedonia, Albania, Armenia and Tanzania: Geneva
(46.15-46.55 N, 6.05-6.95 E, 29 cells), Neuchâtel (46.75-47.15 N, 6.65-7.15 E, 27),
Constance (47.45-47.75 N, 9.05-9.65 E, 13, Swiss shore cells only), Lucerne
(46.85-47.15 N, 8.15-8.65 E, 24) and Zurich (47.25-47.35 N, 8.45-8.95 E, 12),
separately and pooled. The Plateau (mean elevation under 700 m, centres at or north
of 46.85 N, 120 cells) is tested against the other under-700 m land, the southern low
land (under 700 m, centres south of 46.35 N, 10 cells) against the Plateau, and the
south (centres south of 46.35 N, 64 cells) against the north, all heights and within
the high and low land separately. All boxes, the 700 m and 1,500 m thresholds and the
46.35 N split were fixed in advance from the map of the ranges, lakes and Plateau,
before any figures were looked at; the three Alpine boxes do not overlap and the five
lake rectangles do not overlap. Switzerland is landlocked, so there is no coast or
land-sea test here. Each comparison is pooled and as a mean of yearly ratios, because
grouping can flip a result. No two elevation bands overlap, so no stroke is counted
twice within any grouping. The ranges (95 %) come from resampling whole years, and
separately whole months, 2,000 times. Strokes arrive in storms, so single strokes are
not independent; with monthly data the year and the month are the clusters that can be
resampled. That is the monthly-data adaptation of resampling whole storm days, and
both ranges are shown. The data is a count per month and cell of about 9 km, so masts
cannot be tested; the minimum feature these cells can show is a mountain range, a
large lake or a plain. `test.py` does all of it. The numbers per km² are about two
and a half times too low (quality.md); the ratios do not depend on that, though the
under-hearing is worse in the south and west, which quality.md and the second
network below are the controls for.

| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |
|---|---|---|---|---|---|---|---|
| At least 2,000 m | 111 | 0.36 | 150 | 0.36 | 0.99 | 0.87-1.16 | 0.82-1.19 |
| 1,500 to 2,000 m | 68 | 0.44 | 150 | 0.36 | 1.21 | 1.06-1.41 | 1.01-1.42 |
| 1,000 to 1,500 m | 94 | 0.47 | 150 | 0.36 | 1.28 | 1.20-1.43 | 1.15-1.44 |
| 700 to 1,000 m | 67 | 0.42 | 150 | 0.36 | 1.17 | 1.11-1.23 | 1.07-1.28 |
| **At least 1,500 m, pooled, against under 1,500 m** | 179 | 0.39 | 311 | 0.41 | 0.96 | 0.86-1.07 | 0.82-1.09 |
| At least 1,500 m, June to August | 179 | 0.35 | 311 | 0.31 | 1.13 | 1.01-1.26 | 0.99-1.28 |
| At least 1,500 m, September to November | 179 | 0.01 | 311 | 0.03 | 0.55 | 0.34-1.01 | 0.34-0.97 |
| At least 1,500 m, December to February | 179 | 0.00 | 311 | 0.00 | 0.08 | 0.00-0.15 | 0.00-0.15 |
| At least 1,500 m, March to May | 179 | 0.03 | 311 | 0.07 | 0.41 | 0.24-0.61 | 0.22-0.60 |
| Jura (at least 700 m in its box) against the under-700 m land | 25 | 0.32 | 150 | 0.36 | 0.88 | 0.80-0.95 | 0.80-0.96 |
| Jura, June to August | 25 | 0.23 | 150 | 0.27 | 0.85 | 0.77-0.94 | 0.75-0.96 |
| Jura, September to November | 25 | 0.03 | 150 | 0.03 | 1.08 | 0.63-1.46 | 0.66-1.45 |
| Jura, December to February | 25 | 0.00 | 150 | 0.00 | 1.68 | 0.89-2.74 | 0.94-3.05 |
| Jura, March to May | 25 | 0.06 | 150 | 0.07 | 0.87 | 0.72-1.07 | 0.71-1.11 |
| Bernese Alps (at least 1,500 m in its box) against the under-700 m land | 35 | 0.28 | 150 | 0.36 | 0.77 | 0.63-0.94 | 0.61-0.95 |
| Pennine Alps (at least 1,500 m in its box) against the under-700 m land | 39 | 0.21 | 150 | 0.36 | 0.57 | 0.47-0.70 | 0.45-0.71 |
| Graubünden Alps (at least 1,500 m in its box) against the under-700 m land | 53 | 0.37 | 150 | 0.36 | 1.01 | 0.87-1.21 | 0.82-1.21 |
| **Named Alps pooled, against under 1,500 m** | 118 | 0.30 | 311 | 0.41 | 0.74 | 0.66-0.85 | 0.63-0.85 |
| Named Alps pooled, against the rest of the country | 118 | 0.30 | 372 | 0.43 | 0.69 | 0.63-0.78 | 0.61-0.78 |
| Named Alps pooled, June to August | 118 | 0.27 | 372 | 0.34 | 0.80 | 0.71-0.89 | 0.71-0.89 |
| Named Alps pooled, September to November | 118 | 0.01 | 372 | 0.03 | 0.44 | 0.25-0.72 | 0.26-0.71 |
| Named Alps pooled, December to February | 118 | 0.00 | 372 | 0.00 | 0.01 | 0.00-0.02 | 0.00-0.02 |
| Named Alps pooled, March to May | 118 | 0.02 | 372 | 0.07 | 0.27 | 0.13-0.41 | 0.13-0.40 |
| Named Alps pooled against the Plateau | 118 | 0.30 | 120 | 0.34 | 0.89 | 0.76-1.11 | 0.73-1.08 |
| Jura against the named Alps pooled | 25 | 0.32 | 118 | 0.30 | 1.06 | 0.91-1.19 | 0.90-1.26 |
| Lake Geneva cells against the rest of the country | 29 | 0.26 | 461 | 0.41 | 0.65 | 0.57-0.76 | 0.55-0.77 |
| Lake Neuchâtel cells against the rest of the country | 27 | 0.24 | 463 | 0.41 | 0.59 | 0.54-0.65 | 0.51-0.68 |
| Lake Constance cells against the rest of the country | 13 | 0.40 | 477 | 0.40 | 0.99 | 0.78-1.20 | 0.77-1.22 |
| Lake Lucerne cells against the rest of the country | 24 | 0.53 | 466 | 0.39 | 1.36 | 1.13-1.53 | 1.16-1.55 |
| Lake Zurich cells against the rest of the country | 12 | 0.44 | 478 | 0.40 | 1.10 | 0.91-1.26 | 0.88-1.33 |
| **Pooled big lakes against the rest of the country** | 105 | 0.36 | 385 | 0.41 | 0.86 | 0.79-0.94 | 0.79-0.95 |
| Pooled big lakes against the rest, June to August | 105 | 0.27 | 385 | 0.34 | 0.80 | 0.73-0.87 | 0.72-0.87 |
| Pooled big lakes against the rest, September to November | 105 | 0.03 | 385 | 0.02 | 1.21 | 0.70-1.58 | 0.75-1.57 |
| Pooled big lakes against the rest, December to February | 105 | 0.00 | 385 | 0.00 | 1.53 | 0.80-4.30 | 0.81-3.60 |
| Pooled big lakes against the rest, March to May | 105 | 0.06 | 385 | 0.05 | 1.12 | 0.85-1.42 | 0.90-1.38 |
| Plateau against the other under-700 m land | 120 | 0.34 | 30 | 0.46 | 0.73 | 0.56-0.90 | 0.60-0.88 |
| Plateau against the rest of the country | 120 | 0.34 | 370 | 0.42 | 0.80 | 0.66-0.90 | 0.69-0.93 |
| Southern low land against the Plateau | 10 | 0.90 | 120 | 0.34 | 2.68 | 2.16-3.57 | 2.11-3.35 |
| Plateau against the other low land, June to August | 120 | 0.25 | 30 | 0.35 | 0.71 | 0.54-0.88 | 0.56-0.87 |
| Southern low land against the Plateau, June to August | 10 | 0.67 | 120 | 0.25 | 2.73 | 2.21-3.57 | 2.11-3.59 |
| Plateau against the other low land, September to November | 120 | 0.02 | 30 | 0.04 | 0.58 | 0.27-1.12 | 0.24-1.16 |
| Southern low land against the Plateau, September to November | 10 | 0.07 | 120 | 0.02 | 3.22 | 1.71-8.10 | 1.60-8.66 |
| Plateau against the other low land, December to February | 120 | 0.00 | 30 | 0.01 | 0.46 | 0.22-1.46 | 0.23-1.62 |
| Southern low land against the Plateau, December to February | 10 | 0.01 | 120 | 0.00 | 4.18 | 0.35-10.53 | 0.32-10.54 |
| Plateau against the other low land, March to May | 120 | 0.07 | 30 | 0.07 | 0.93 | 0.56-1.44 | 0.57-1.43 |
| Southern low land against the Plateau, March to May | 10 | 0.15 | 120 | 0.07 | 2.25 | 1.22-4.12 | 1.31-4.16 |
| **South of 46.35 N against the north** | 64 | 0.45 | 426 | 0.39 | 1.15 | 1.01-1.35 | 1.01-1.30 |
| South against north, high land only (at least 1,500 m) | 34 | 0.25 | 145 | 0.42 | 0.58 | 0.51-0.66 | 0.51-0.66 |
| South against north, low land only (under 700 m) | 10 | 0.90 | 140 | 0.32 | 2.80 | 2.26-3.66 | 2.27-3.52 |
| South against north, June to August | 64 | 0.37 | 426 | 0.31 | 1.18 | 1.06-1.36 | 1.04-1.34 |
| South against north, September to November | 64 | 0.03 | 426 | 0.02 | 1.22 | 0.76-2.08 | 0.73-2.10 |
| South against north, December to February | 64 | 0.00 | 426 | 0.00 | 1.32 | 0.09-2.61 | 0.11-2.71 |
| South against north, March to May | 64 | 0.05 | 426 | 0.06 | 0.93 | 0.62-1.62 | 0.62-1.54 |
sensitivity high 2010-2017: pooled 1.00
sensitivity high 2018-2025: pooled 0.94

The middle heights carry the country, and the highest ground does not. Pooled at
least 1,500 m is 0.96, 1.02 as a mean of yearly ratios, ahead in 8 of 16 years, in
both period halves level (1.00 in 2010-2017, 0.94 in 2018-2025), holding 94,903
counted strokes on 36.7 % of the area; within the west of 8.2 E it is 0.82 and within
the east 0.83, each against that half's lower land, so the pooled level figure is the
busy east's lower land and high land cancelling, not a lead anywhere. North of
46.35 N the high ground gets 1.08 and south of it 0.55. Season by season the pooled
high ground leads only in summer (1.13), when almost all of Switzerland's lightning
falls, and is quiet in spring (0.41), autumn (0.55) and winter (0.08, almost no
strokes). That is unlike Austria across the eastern border, where the highest quarter
gets 1.42 times the lowest quarter in hours with lightning (1.58 in summer, 0.80 in
April-May, countries/AT), and unlike Hungary's high ground at 1.25; it is closer to
North Macedonia's level high ground (1.02). At parity with the lower land the high
cells would hold about 99,175 counted strokes, at Hungary's high-ground ratio of 1.25
times the lower land about 123,969 and at Austria's 1.42 about 140,829, against the
94,903 counted, so an Austrian- or Hungarian-sized lead is ruled out in this network,
not merely unseen; the second network's level figure with a range spanning 1
(1.02, 0.78-1.32) does not by itself rule one out, and the third network north of
46 N puts the high ground quieter still (below). The map shows the same thing: the
brightest ground is Ticino in the south and the eastern Prealps, the busiest single
cell is at 46.1 N, 9.0 E (1.45 strokes per km² a year, mean elevation 1,133 m, in
Ticino), and the darkest ground is the high Pennine and Bernese Alps, the quietest
cell at 46.0 N, 7.7 E (0.07 per km² a year, mean elevation 2,448 m).

The named ranges are not one effect either. The Pennine Alps get 0.57 pooled, 0.81
mean of yearly, ahead in 4 of 16 years, both halves 0.60 and 0.56; the Bernese Alps
0.77 pooled, 0.90 mean of yearly, ahead in 5 of 16 years (halves 0.73 and 0.78); the
Graubünden Alps 1.01 pooled, 1.10 mean of yearly, ahead in 7 of 16 years, but
falling between halves (1.22 then 0.94), so their level figure is the least settled
of the three. Pooled, the named Alps are 0.69 against the rest, 0.73 mean of yearly,
ahead in 1 of 16 years, both halves 0.74 and 0.68, quiet in every season (summer
0.80, autumn 0.44, spring 0.27, winter 0.01 on almost no strokes), and 0.89 against
the Plateau. The Jura gets 0.88 pooled, 0.94 mean of yearly, ahead in 5 of 16 years,
both halves 0.89 and 0.87, quiet in summer (0.85) and spring (0.87) and level in
autumn (1.08, wide range); against the pooled named Alps the Jura gets 1.06. So the
order in this network is middle heights and eastern ranges busiest, the Jura and
Bernese quieter, the high Pennine Alps quietest — height alone, read either way,
does not explain it, and the elevation-matched fake Alps below are the control.

The lakes split west against east, and the pooled figure should not be read without
that split. Lake Geneva's 29 cells get 0.65 pooled, 0.69 mean of yearly, ahead in 1
of 16 years, quieter in the second half (0.59 against 0.79); Lake Neuchâtel's 27
cells get 0.59, 0.57 mean of yearly, ahead in none of 16 years, both halves 0.58 and
0.60. Lake Constance gets 0.99, 0.90 mean of yearly, ahead in 7 of 16 years, halves
0.90 and 1.03 — level, and not settled. Lake Zurich gets 1.10, 1.01 mean of yearly,
ahead in 9 of 16 years, halves 0.91 and 1.17. Lake Lucerne gets 1.36, 1.31 mean of
yearly, ahead in 12 of 16 years, both halves 1.30 and 1.38, but its rectangle holds
Prealpine shore hills as well as water, so that lead is a place lead before it is a
lake lead. Pooled, the five lakes get 0.86, 0.84 mean of yearly, ahead in 2 of 16
years, both halves 0.85 and 0.87, holding 50,553 counted strokes on 21.4 % of the
area; west of 8.2 E the pooled lakes get 0.90 against that half's rest and east of it
0.90, so the pooled quietness is not a west-only artefact within this network, even
though the two quietest lakes are the western ones. Season by season the pooled lakes
are quiet in summer (0.80) and level to busy in spring (1.12), autumn (1.21) and
winter (1.53, wide range, very few strokes). At parity with the rest the pooled lake
cells would hold about 58,538 counted strokes and at North Macedonia's pooled-lakes
ratio of 0.59 times the rest about 34,538, against the 50,553 counted, so a
Macedonian-style quiet lake is ruled out for the pooled Swiss lakes in this network,
while Geneva and Neuchâtel on their own sit near that figure. A lake that drew storms
the way the busy African lakes of countries/TZ do would not look like this either.
The third network disagrees about the pooled lakes (below), so this is the claim to
hold most loosely.

The Plateau is quiet only against a busy comparison. Its 120 cells get 0.73 against
the other under-700 m land pooled, 0.64 mean of yearly, ahead in 2 of 16 years,
halves 0.57 and 0.81, holding 54,272 counted strokes on 24.3 % of the area, and 0.80
against the rest of the country; at parity with the other low land it would hold
about 74,374 counted strokes. But the other low land is 30 cells, a third of them the
southern lowland, and split by geography the Plateau figure flips: west of 8.2 E the
Plateau gets 1.26 against that half's other low land and east of it 0.32, on only 7
comparison cells in the east. The southern lowland's 10 cells get 2.68 times the
Plateau pooled, 4.03 mean of yearly, ahead in all 16 years, halves 3.42 and 2.43,
and lead in every season (summer 2.73, spring 2.25, autumn 3.22, winter 4.18 on very
few strokes). The south as a whole gets 1.15 against the north pooled, 1.41 mean of
yearly, ahead in 13 of 16 years, halves 1.34 and 1.07; split by height it is two
opposite figures, the southern low land 2.80 against the northern low land and the
southern high ground 0.58 against the northern high ground. So the busy south is a
lowland, Ticino, under quiet high Alps, and the Plateau's quietness and the south's
lead are the same map read from two ends; the moved outlines and fake controls below,
and the other networks, are the controls for that.

**Compared with chance.** The Jura outline fits in 174 other places inside the
country outline; those get a middle figure of 0.97 against the rest of the country, a
95 % range of 0.66 to 1.42 and a maximum of 1.52, and 145 are as high as the real
Jura's 0.78 against the rest — range and maximum reported separately, and the Jura
sits at the quiet end of what same-shaped patches do, not beyond it. The pooled-Alps
outline and the pooled-lake outline fit nowhere else inside Switzerland, so they have
no moved-outline control; their controls are the elevation-matched fakes below. The
Geneva outline fits in 181 other places (middle 1.01, 95 % range 0.65 to 1.39,
maximum 1.47) and 177 are as high as the real Geneva's 0.65: almost any same-shaped
patch of Swiss land is busier than the Geneva cells. The Constance outline fits in
297 other places (middle 0.91, range 0.48 to 1.83, maximum 2.44) and 115 are as high
as the real 0.99, the middle of chance, as a level lake should be. The Plateau
outline fits in 17 other places (middle 1.00, range 0.94 to 1.08, maximum 1.08) and
all 17 are as high as the real Plateau's 0.80 against the rest. Same-size random sets
of cells under 1,500 m drawn as fake high grounds get a middle figure of 1.03 against
the rest, a 95 % range of 0.94 to 1.12 and a maximum of 1.17, and 1,874 of the 2,000
are as high as the real high ground's 0.96: the high ground is quieter than most
same-size sets of lower land, which is the level-to-quiet result stated plainly.
Same-size sets matched band by band on the pooled Alps' elevation bands, drawn as
fake pooled Alps from all the land (the pooled cells hold most of Switzerland's
highest cells, so a matched set cannot be drawn from outside them alone), get a
middle figure of 0.95, a range of 0.88 to 1.01 and a maximum of 1.08, and all 2,000
are as high as the real 0.69: land of the named Alps' height elsewhere is level, and
these ranges themselves are quiet. Same-size elevation-matched sets from the non-lake
land drawn as fake pooled lakes get a middle figure of 1.05, a range of 0.94 to 1.16
and a maximum of 1.22, and all 2,000 are as high as the real pooled lakes' 0.86. The
Plateau is most of the low land, so no same-size fake Plateau fits in the low land
outside it (30 cells outside, 120 in the Plateau); the moved Plateau outline above is
its control.

**Second network.** FLASHMAP ground strokes on quarter-degree cells, 2019-2025,
lat/lon read as south-west cell corners, repeat the test on the same cells and years
(`second.py`); the country is 75 quarter-degree cells there against 490 cells of
0.1 degree here, so every group is far coarser — 28 high cells, 18 pooled-Alps cells,
11 pooled-lake cells, 1 southern-lowland cell and no Lake Zurich cell at all — and
ranges are given wherever a claim is settled or only leaning. High cells (mean height
at least 1,500 m) get 1.02 in FLASHMAP (range 0.78-1.32) against WGLC 0.97
(0.84-1.13) all year and 1.11 against 1.15 in summer, quiet in spring in both (0.46
against 0.41): no high-ground lead in either network, which is agreement on a null,
not a lead repeated. The Jura gets 0.81 (0.67-0.98) against WGLC 0.84 on 4 cells, the
Bernese Alps 0.81 against 0.77, the Pennine Alps 0.63 (0.37-0.89) against 0.47, the
Graubünden Alps 0.95 against 1.00, and pooled the named Alps get 0.77 (0.61-0.92)
against 0.74 all year and 0.83 against 0.86 in summer — the Alps' quietness repeats
settled. Lake Geneva's 2 quarter-degree cells get 0.84 (0.74-0.96) against WGLC 0.64
and Lake Neuchâtel's 4 cells 0.71 (0.59-0.85) against 0.59, quieter in both networks
though less quiet in FLASHMAP; Lake Constance's single cell gets 0.98 against 0.85,
level in both; Lake Lucerne's 4 cells get 1.10 (0.91-1.28) against 1.41, busy in
both but settled in neither at this size; Lake Zurich has no quarter-degree cell, so
its 1.10 rests on this network alone. Pooled, the lakes get 0.89 (0.76-1.01) against
WGLC 0.90 all year and 0.85 against 0.81 in summer, busy outside summer in both —
leaning the same way, with the FLASHMAP range spanning 1. The Plateau gets 0.42
against WGLC 0.57 against the other low land, but that comparison is 15 cells against
2 at this size and should not be leaned on. The southern lowland's single cell gets
3.84 (2.80-5.62) against WGLC 2.92 against the Plateau, settled in both. The south
as a whole gets 1.08 (0.93-1.23) in FLASHMAP against WGLC 0.85 (0.72-1.06) on the
same cells and years, so the pooled south-against-north figure differs between
networks and is not settled; the southern-lowland lead inside it is. The two
networks rank the 75 quarter-degree cells alike (rank correlation 0.87) and put the
busiest cell in the same place, in Ticino (centre 46.125 N, 8.875 E); the east is
busier than the west in both (FLASHMAP 1.87 against 1.22 strokes per km² a year east
and west of 8.2 E; WGLC 0.77 against 0.46).

**Third network, north only.** The DWD monthly grid (LINET, 0.05 degrees, CC BY 4.0,
the GAPS clue's source) covers 5-15 E, 46-56 N, so for Switzerland it holds only the
part at or north of 46 N — all 73 quarter-degree cells with height known have their
south edge at or north of 46 N, but the 9 grid cells south of 46 N, holding 2.7 % of
the counted strokes, are outside it, and its years cannot be compared with each
other (countries/DE/quality.md). On the same cells and years, 2019-2025, it counts
2,258,650 strokes there against WGLC's 163,734 and FLASHMAP's 407,207 ground strokes,
cloud strokes probably included, and it ranks the northern cells less alike
(rank correlation 0.63 against WGLC). It agrees on the mountains and disagrees on
the lakes and Plateau: high cells get 0.46 (range 0.35-0.59) against WGLC 0.97, the
Jura 0.71 (0.58-0.88) against 0.84 and the pooled named Alps 0.40 (0.31-0.51)
against 0.74, quieter in DWD than in either other network; but the pooled lakes get
1.19 (1.08-1.30) against WGLC 0.90 and the Plateau 2.07 against 0.57 against the
other low land's 2 cells. So the Alps' and Jura's quietness is the settled,
three-network result; the pooled lakes' quietness and the Plateau's quietness are
not settled across networks and rest on WGLC, leaning FLASHMAP, against DWD. Whether
that is LINET hearing cloud strokes over the Plateau and lakes that WWLLN misses, or
WWLLN under-hearing the west (quality.md), these grids cannot say; MeteoSwiss's own
THX strokes could.

**What could mislead.**

- **Height and place are tangled.** The busy ground is Ticino and the eastern
  Prealps, the quiet ground the high western Alps and the western lakes, and the
  Plateau comparison land is mostly the busy south. The elevation-matched fake Alps
  and lakes, the fake high grounds, the moved outlines and the north/south and
  east/west splits are the controls for that, and they say the named Alps are quiet
  for their height and the pooled lakes quiet for theirs in this network, while the
  Plateau figure flips by geography and the third network reverses it.
- **The lake rectangles are shore and water together.** A cell is about 8 by 11 km,
  so every lake cell holds shore hills or farmland as well as water, Lucerne's
  Prealpine shores most of all, and its strokes are divided by the whole cell area.
  The elevation-matched fake lakes and the moved Geneva and Constance outlines are
  the controls; a pure-water test would need finer data than any of these grids has.
- **Winter is almost empty.** November to March holds about 1.4 % of the grid's
  strokes, so the winter ratios rest on very few counted strokes and their ranges are
  wide; they are shown, not leaned on. The spring and autumn figures rest on more,
  and the second network repeats their direction.
- **The network changed under the map.** Counted strokes run from 1,271 in 2011 to
  36,798 in 2023 (quality.md), so pooled figures are carried by the busy later years;
  the mean of yearly ratios, the years-above-1 counts and the period halves are shown
  beside every pooled figure for that reason, and where they disagree — the high
  ground pooled 0.96 against mean-of-yearly 1.02, the south 1.15 against 1.41 — the
  disagreement is part of the result.
- **Elevation is a cell mean, and the range boxes are boxes.** A cell of mean
  2,000 m contains valleys and ridges, and a box edge cuts a range where the map
  does; nothing here can see a single peak, mast or slope. The pooled Alps group
  deliberately excludes high ground outside the three boxes, which is why the
  fake-Alps control matters.

Elevation: Copernicus DEM GLO-90, European Space Agency, free to use with attribution,
https://spacedata.copernicus.eu/collections/copernicus-digital-elevation-model .
`elevation.csv` gives, for each grid cell, the share of sampled points that are land
and the mean, 90th percentile and highest elevation of those points from the DEM;
sampled points above sea level count as land, so the lake surfaces count too.
The highest sampled point is 4,294 m; Monte Rosa, at 4,634 m, falls between samples.
FLASHMAP: https://zenodo.org/records/18925362 . DWD:
https://opendata.dwd.de/climate_environment/CDC/grids_europe/monthly/lightning/ .
