# France: does lightning prefer the Massif Central, Pyrenees and Alps, the Atlantic or Mediterranean coast, Corsica, or the big lakes?

**Answer:** the mountains, the Mediterranean coast and Corsica get the most. The Atlantic side and the north get the least.

| | FLASHMAP, 2019-2025 | Range | WGLC, same cells and years | Range |
|---|---|---|---|---|
| Ground of 1,000 m or more against lower | 1.53 | 1.32-1.90 | 2.00 | 1.63-2.55 |
| The five named ranges together against the rest | 1.44 | 1.24-1.76 | 1.63 | 1.36-1.99 |
| French Alps against land under 300 m | 1.83 | 1.41-2.59 | 2.67 | 1.99-3.86 |
| Massif Central against land under 300 m | 1.72 | 1.44-2.16 | 1.78 | 1.43-2.25 |
| Jura against land under 300 m | 1.48 | 1.24-1.79 | 1.88 | 1.61-2.21 |
| Pyrenees against land under 300 m | 1.46 | 1.24-1.70 | 1.98 | 1.51-2.56 |
| Vosges against land under 300 m | 1.39 | 0.92-2.02 | 1.93 | 1.13-3.05 |
| Corsica against the mainland | 2.72 | 2.26-3.28 | 4.38 | 3.30-5.92 |
| Mediterranean coast against inland | 2.38 | 1.64-3.47 | 3.02 | 2.03-4.25 |
| Atlantic, Channel and North Sea coast against inland | 0.43 | 0.36-0.53 | 0.38 | 0.32-0.43 |
| All coasts together against inland | 1.06 | 0.87-1.30 | 1.35 | 1.03-1.77 |
| North of 46.5 N against the south | 0.46 | 0.36-0.58 | 0.39 | 0.26-0.55 |
| The big lakes together against the rest | 1.22 | 0.98-1.54 | 1.45 | 1.19-1.76 |

- **High ground** gets about 1.5 times the lightning of lower land. The Alps, the Massif Central, the Jura and the Pyrenees each
  lead; the Vosges are not settled (the range includes 1).
- **Corsica and the Mediterranean coast** lead clearly, and the Atlantic side trails clearly, in both networks. WGLC makes Corsica's
  lead too large: against France's own network it hears Corsica far better than the mainland.
- **Not settled:** all coasts taken together, and the lakes.
- **The German grid disagrees** about the few high cells it covers in the east (0.56, 3 cells).

The table is from `second.py`. The map is drawn from FLASHMAP, because it matches Météorage's regional totals for 2025 evenly (2.0 to
2.5 strokes per flash in every region) and WGLC does not (0.31 to 1.36); see `regions.py` and `quality.md`. Everything below is the
pull request's fuller test on WGLC's finer grid (`test.py`, 2010-2025); "this network" and "this grid" there mean WGLC, and its
sizes for the south, Corsica and the mountains are likely too large.

**The WGLC test, in full:** in this network, the south, the high ground and Corsica, in summer inland and in
autumn and winter on the Mediterranean coast; the Atlantic coast and the
northern plain are quiet, and the pooled coast and pooled lake figures are
not settled because the second network does not settle them. Metropolitan
France and Corsica only: the border outline as drawn also holds overseas
departments, which are in the map but not in this test (quality.md). Per claim, with the
second network beside each: the pooled high ground (at least 1,000 m, 460
cells) is busy all year, 2.32 against the lower land pooled (range
2.01-2.78), ahead in all 16 years, and FLASHMAP repeats that lead settled
on coarser cells (1.53, range 1.32-1.90, on 73 quarter-degree cells against
WGLC 2.00 on the same cells and years) — settled busy, though its size rests
on this network, which under-hears the low north and west most (quality.md),
and the DWD grid in the east and north, on only 3 high quarter-degree cells,
puts that subset the other way (0.56, below). The bands rise with height
and do not peak in the middle: 300-600 m cells get 1.70 times the under-300 m
land, 600-1,000 m cells 2.37, 1,000-1,500 m cells 2.93 and at least 1,500 m
cells 2.96. That all-year lead is a summer figure above all: June to August
2.86 here and 1.80 in FLASHMAP, settled in both; September to November 1.49
here against FLASHMAP 0.99 spanning 1, so an autumn high-ground lead is
leaning, not settled; December to February the high ground leans quiet,
0.82 here (0.66-0.96) and 0.68 spanning 1 in FLASHMAP; March to May leans
busy in both. Geography qualifies it: within the south the high ground gets
1.50 against the southern lower land, within the north 2.66 on only 6 high
cells, and on Corsica 1.06 against the rest of the island. The named ranges
pooled get 1.80 against the rest (1.59-2.06), ahead in all 16 years,
repeated settled (FLASHMAP 1.44, range 1.24-1.76, on 124 cells) — settled
busy, summer settled in both (2.08; FLASHMAP 1.60), autumn and spring
leaning, winter not settled. Separately the Pyrenees get 3.00 against the low
land (FLASHMAP 1.46 settled on 14 cells), the French Alps 2.98 (FLASHMAP
1.83 settled on 36 cells), the Massif Central 1.86 (FLASHMAP 1.72 settled on
63 cells) and the Jura 1.55 (FLASHMAP 1.48 settled on 6 cells), all settled
busy; the Vosges get 1.55 here and 1.39 spanning 1 in FLASHMAP on 5 cells,
so their lead is leaning in the two world networks, though the DWD grid in
the east backs it settled there (1.74, below). Against elevation-matched
fake ranges, though, the named ranges are quieter than same-height land
elsewhere (chance section), so height and place, not the range names, carry
most of the pooled figure. The coast split is the sharpest in the country:
the 185 Atlantic coast cells (Channel and North Sea coast included) get 0.30
against the inland, ahead in 0 of 16 years, FLASHMAP 0.43 settled quiet on
60 cells — settled quiet all year, and in every season but winter, when it
leans busy in both (1.59 here, FLASHMAP 1.67 spanning 1); the 51
Mediterranean coast cells get 2.56 against the inland, ahead in 15 of 16
years, FLASHMAP 2.38 settled on 15 cells — settled busy, above all in
autumn (6.50 here, FLASHMAP 6.38) and winter (6.96; FLASHMAP 4.38), leaning
busy in summer and spring. Pooled, the 274 coast cells get 1.22 here
(1.02-1.43) against FLASHMAP 1.06 spanning 1 on 85 cells, so the all-year
pooled coast lead is not settled and should not be read without the
Atlantic-Mediterranean split; its season is settled in both, busy in autumn
(2.72; FLASHMAP 2.04) and winter (4.24; FLASHMAP 3.03) and quiet in spring
(0.69; FLASHMAP 0.73), leaning quiet in summer. The mainland coast alone
gets 0.86 against the mainland inland and the Corsican coast 0.79 against
the Corsican inland, the latter on this network only, leaning quiet. In 263
paired land-sea cells the land gets 1.05 times the sea beside it, inside the
label-swap chance range (middle 1.00, 95 % range 0.94 to 1.06, maximum
1.11, 99 of 2,000 swaps as high), so no land-over-sea lead is settled here;
the pairs split 1.10 Atlantic, 1.05 Mediterranean and 1.04 Corsican, and the
pooled figure flips to the sea in autumn (0.98) and winter (0.97). Corsica
gets 4.35 against the mainland pooled (3.51-5.41), ahead in all 16 years,
and FLASHMAP repeats the lead settled at a smaller size (2.72, range
2.26-3.28, on 13 cells against WGLC 4.38 on the same cells and years) —
settled busy, its size resting on this network; summer (3.77; FLASHMAP
2.56), autumn (8.05; FLASHMAP 3.90) and winter (9.26; FLASHMAP 6.89) are
settled in both, spring leaning (2.10 here, FLASHMAP 1.11 spanning 1). The
five big lakes pooled get 1.42 against the rest (1.18-1.71), ahead in 13 of
16 years, but FLASHMAP only leans the same way on 5 coarse cells (1.22,
range 0.98-1.54 spanning 1, against WGLC 1.45), and Lake Der-Chantecoq has
no quarter-degree cells at all, so the pooled lake lead is leaning, not
settled; summer leans busy in both (1.73; FLASHMAP 1.44 spanning 1) and no
other season is settled. Separately Serre-Poncon gets 2.16 here and 1.78 in
FLASHMAP on its single coarse cell, leaning busy; Geneva 1.22, Annecy 1.31
and Bourget 1.13 all span 1 in FLASHMAP, and Der-Chantecoq 0.75 rests on
this network alone, so no single lake's all-year figure is settled. The lake
rectangles hold the foothills around the water (mean elevation 954 m), and
elevation-matched fake lakes do as well (chance section), so this is a
foothill-place figure before it is a lake figure, as in Switzerland and
Italy. The pooled plains get 0.77 against the other under-300 m land
(0.66-0.87), ahead in only 2 of 16 years, FLASHMAP 0.82 settled quiet on
215 cells — settled quiet all year, but the split matters: the northern
plain gets 0.66 here and 0.68 in FLASHMAP, settled quiet, while the Landes
plain gets 1.17 spanning 1 here and 1.30 settled busy in FLASHMAP, so the
pooled quietness is a northern-plain figure. Their autumn quietness is
settled in both (0.29; FLASHMAP 0.34); summer leans quiet and winter and
spring are not settled. The north of 46.5 N gets 0.33 against the south
pooled (0.25-0.42), ahead in 0 of 16 years, FLASHMAP 0.46 settled on 543
cells — settled quiet all year, in summer, autumn and winter settled in
both and spring leaning; its size is the figure most exposed to this
network under-hearing the north and west, so the direction is settled and
the size is not.

**Method:** the 6,424 cells of the grid are grouped by their mean elevation
(`elevation.csv`, from the Copernicus DEM; see below), each band shown separately
so a pooled "mountains" figure cannot hide where an effect lives. France is a high
country in the south and east — Mont Blanc is 4,808 m and 184 cells average at
least 1,500 m — so the bands are France's own: at least 1,500 m, 1,000-1,500,
600-1,000 and 300-600 m against the under-300 m land, pooled at least 1,000 m
against under 1,000 m. The Pyrenees (cells centred 42.3-43.4 N, 1.9 W-3.3 E, mean
elevation at least 1,000 m, 88 cells), the French Alps (43.9-46.5 N, 5.7-7.9 E, at
least 1,000 m, 215 cells), the Massif Central (43.4-46.9 N, 1.8-4.9 E, at least
600 m, its own lower threshold because much of it stands between 600 and 1,000 m,
404 cells), the Jura (46.5-47.8 N, 5.0-6.9 E, at least 600 m, 43 cells) and the
Vosges (47.8-48.9 N, 6.6-7.6 E, at least 600 m, 24 cells) are tested separately
and pooled. Coast cells (274) are land cells with a sea cell among their four
neighbours, sea being cells inside no country outline in the repo border file
and connected to the edge of the box, so a sliver between simplified border
rings inland does not make a coast; they are split into the Mediterranean coast
(mainland coast south of 43.9 N and east of 2.9 E, 51 cells), the Atlantic coast
(the other mainland coast, Channel and North Sea coast included, 185 cells) and
the Corsican coast (37 cells), compared with the inland, and land against sea is
paired, each coast cell with the sea cell two cells away in the first compass
direction that is sea, in a fixed order, and no sea cell used twice, chance being
swapping the land and sea labels inside the pairs, as in Italy and Croatia.
Corsica (95 cells) is taken from its own ring in the repo border outline and
compared with the mainland ring's 6,328 cells; Ile d'Oleron, one cell, is in
neither group. The five big lakes are tested by rectangles fixed in advance
following each lake, shore and water cells together, French land cells only, as
the big lakes are tested in Switzerland, Slovenia and Italy: Lake Geneva
(46.2-46.55 N, 6.05-6.95 E, the French shore, 14 cells), Lake Annecy
(45.75-46.0 N, 6.1-6.35 E, 9 cells), Lake Bourget (45.6-45.85 N, 5.8-6.0 E, 6
cells), Lake Der-Chantecoq (48.5-48.65 N, 4.65-4.85 E, 6 cells) and Lake
Serre-Poncon (44.45-44.65 N, 6.25-6.55 E, 12 cells), separately and pooled;
their rectangles hold the foothills around the water, mean elevation 954 m,
which is stated wherever a lake figure is read. Two plains are tested separately
and pooled, the northern plain (under 200 m, 48.0-50.6 N, 0.5 W-5.5 E, 1,033
cells) and the Landes plain (under 200 m, 43.4-45.6 N, 1.6 W-0.3 E, 338 cells),
against the other under-300 m land and against the rest of the country. The
north of the country (centres at or north of 46.5 N, 3,414 cells) is tested
against the south, all heights together, within the high and low land
separately, and on the mainland only. All boxes, the 1,000 m, 600 m and 200 m
thresholds and the 46.5 N split were fixed in advance from the map of the
ranges, coasts, island, lakes and plains, before any figures were looked at;
the five range boxes do not overlap and the five lake rectangles do not
overlap. Each comparison is pooled and as a mean of yearly ratios, because
grouping can flip a result. No two elevation bands overlap, so no stroke is
counted twice within any grouping. The ranges (95 %) come from resampling whole
years, and separately whole months, 2,000 times. Strokes arrive in storms, so
single strokes are not independent; with monthly data the year and the month
are the clusters that can be resampled. That is the monthly-data adaptation of
resampling whole storm days, and both ranges are shown. The data is a count per
month and cell of about 9 km, so masts cannot be tested; the minimum feature
these cells can show is a mountain range, a coastline, a large island, a large
lake or a plain. `test.py` does all of it. The numbers per km² are about three
fold too low (quality.md); the ratios do not depend on that, but their sizes
do depend on where the network under-hears most, which is why the second
network's figure stands beside every claim.

| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |
|---|---|---|---|---|---|---|---|
| At least 1,500 m | 184 | 0.50 | 4289 | 0.17 | 2.96 | 2.44-3.72 | 2.45-3.52 |
| 1,000 to 1,500 m | 276 | 0.49 | 4289 | 0.17 | 2.93 | 2.52-3.59 | 2.54-3.39 |
| 600 to 1,000 m | 568 | 0.40 | 4289 | 0.17 | 2.37 | 2.14-2.69 | 2.13-2.64 |
| 300 to 600 m | 1107 | 0.29 | 4289 | 0.17 | 1.70 | 1.61-1.82 | 1.58-1.83 |
| **At least 1,000 m, pooled, against under 1,000 m** | 460 | 0.49 | 5964 | 0.21 | 2.32 | 2.01-2.78 | 2.04-2.62 |
| At least 1,000 m, June to August | 460 | 0.36 | 5964 | 0.12 | 2.86 | 2.35-3.49 | 2.45-3.36 |
| At least 1,000 m, September to November | 460 | 0.07 | 5964 | 0.04 | 1.49 | 1.20-1.87 | 1.22-1.80 |
| At least 1,000 m, December to February | 460 | 0.00 | 5964 | 0.00 | 0.82 | 0.66-0.96 | 0.58-1.09 |
| At least 1,000 m, March to May | 460 | 0.07 | 5964 | 0.04 | 1.74 | 1.35-2.33 | 1.36-2.28 |
| Pyrenees (in its box, at its threshold) against the under-300 m land | 88 | 0.50 | 4289 | 0.17 | 3.00 | 2.39-3.65 | 2.50-3.59 |
| French Alps (in its box, at its threshold) against the under-300 m land | 215 | 0.50 | 4289 | 0.17 | 2.98 | 2.41-3.81 | 2.49-3.60 |
| Massif Central (in its box, at its threshold) against the under-300 m land | 404 | 0.31 | 4289 | 0.17 | 1.86 | 1.59-2.15 | 1.61-2.14 |
| Jura (in its box, at its threshold) against the under-300 m land | 43 | 0.26 | 4289 | 0.17 | 1.55 | 1.31-1.78 | 1.28-1.86 |
| Vosges (in its box, at its threshold) against the under-300 m land | 24 | 0.26 | 4289 | 0.17 | 1.55 | 1.06-2.24 | 1.11-2.11 |
| **Named ranges pooled, against under 1,000 m** | 774 | 0.38 | 5964 | 0.21 | 1.80 | 1.59-2.05 | 1.63-2.00 |
| Named ranges pooled, against the rest of the country | 774 | 0.38 | 5650 | 0.21 | 1.80 | 1.59-2.06 | 1.62-2.00 |
| Named ranges pooled, June to August | 774 | 0.26 | 5650 | 0.12 | 2.08 | 1.75-2.47 | 1.83-2.39 |
| Named ranges pooled, September to November | 774 | 0.06 | 5650 | 0.04 | 1.47 | 1.13-1.83 | 1.13-1.86 |
| Named ranges pooled, December to February | 774 | 0.00 | 5650 | 0.00 | 0.78 | 0.45-1.09 | 0.48-1.05 |
| Named ranges pooled, March to May | 774 | 0.06 | 5650 | 0.04 | 1.40 | 1.19-1.66 | 1.20-1.65 |
| Named ranges pooled against the pooled plains | 774 | 0.38 | 1371 | 0.14 | 2.75 | 2.28-3.44 | 2.33-3.32 |
| **Coast cells against the inland** | 274 | 0.28 | 6150 | 0.23 | 1.22 | 1.02-1.43 | 1.01-1.49 |
| Coast against the inland, June to August | 274 | 0.12 | 6150 | 0.14 | 0.86 | 0.68-1.09 | 0.67-1.09 |
| Coast against the inland, September to November | 274 | 0.12 | 6150 | 0.04 | 2.72 | 2.14-3.60 | 1.95-3.82 |
| Coast against the inland, December to February | 274 | 0.01 | 6150 | 0.00 | 4.24 | 2.88-6.74 | 3.00-6.41 |
| Coast against the inland, March to May | 274 | 0.03 | 6150 | 0.04 | 0.69 | 0.55-0.90 | 0.54-0.90 |
| Atlantic coast against the inland | 185 | 0.07 | 6150 | 0.23 | 0.30 | 0.27-0.34 | 0.26-0.36 |
| Mediterranean coast against the inland | 51 | 0.59 | 6150 | 0.23 | 2.56 | 1.98-3.13 | 1.98-3.20 |
| Corsican coast against the Corsican inland | 37 | 0.83 | 58 | 1.05 | 0.79 | 0.68-0.94 | 0.67-0.95 |
| Mainland coast against mainland inland | 236 | 0.19 | 6092 | 0.22 | 0.86 | 0.72-0.99 | 0.72-1.01 |
| Atlantic coast against the inland, June to August | 185 | 0.04 | 6150 | 0.14 | 0.28 | 0.22-0.33 | 0.21-0.35 |
| Atlantic coast against the inland, September to November | 185 | 0.01 | 6150 | 0.04 | 0.26 | 0.19-0.36 | 0.19-0.37 |
| Atlantic coast against the inland, December to February | 185 | 0.01 | 6150 | 0.00 | 1.59 | 1.05-2.56 | 1.03-2.48 |
| Atlantic coast against the inland, March to May | 185 | 0.01 | 6150 | 0.04 | 0.33 | 0.26-0.42 | 0.24-0.43 |
| Mediterranean coast against the inland, June to August | 51 | 0.24 | 6150 | 0.14 | 1.68 | 1.08-2.42 | 1.07-2.46 |
| Mediterranean coast against the inland, September to November | 51 | 0.28 | 6150 | 0.04 | 6.50 | 5.26-8.27 | 5.17-8.26 |
| Mediterranean coast against the inland, December to February | 51 | 0.02 | 6150 | 0.00 | 6.96 | 4.21-10.24 | 4.42-10.84 |
| Mediterranean coast against the inland, March to May | 51 | 0.05 | 6150 | 0.04 | 1.17 | 0.74-1.84 | 0.74-1.80 |
| **Corsica against the mainland** | 95 | 0.96 | 6328 | 0.22 | 4.35 | 3.51-5.41 | 3.23-5.61 |
| Corsica against the rest of the country | 95 | 0.96 | 6329 | 0.22 | 4.35 | 3.55-5.34 | 3.26-5.61 |
| Corsica against the mainland, June to August | 95 | 0.51 | 6328 | 0.14 | 3.77 | 2.78-4.98 | 2.50-5.19 |
| Corsica against the mainland, September to November | 95 | 0.34 | 6328 | 0.04 | 8.05 | 4.97-11.92 | 4.51-13.34 |
| Corsica against the mainland, December to February | 95 | 0.03 | 6328 | 0.00 | 9.26 | 4.99-17.11 | 4.96-18.08 |
| Corsica against the mainland, March to May | 95 | 0.09 | 6328 | 0.04 | 2.10 | 1.35-3.10 | 1.31-3.12 |
| Corsica high ground (at least 1,000 m) against Corsica low land (under 300 m) | 17 | 1.01 | 28 | 0.81 | 1.25 | 0.95-1.62 | 0.93-1.68 |
| Lake Geneva cells against the rest of the country | 14 | 0.29 | 6410 | 0.23 | 1.22 | 1.03-1.45 | 0.99-1.47 |
| Lake Annecy cells against the rest of the country | 9 | 0.31 | 6415 | 0.23 | 1.31 | 1.03-1.64 | 1.04-1.60 |
| Lake Bourget cells against the rest of the country | 6 | 0.26 | 6418 | 0.23 | 1.13 | 0.98-1.30 | 0.88-1.42 |
| Lake Der-Chantecoq cells against the rest of the country | 6 | 0.18 | 6418 | 0.23 | 0.75 | 0.54-1.04 | 0.51-1.03 |
| Lake Serre-Poncon cells against the rest of the country | 12 | 0.50 | 6412 | 0.23 | 2.16 | 1.65-2.79 | 1.71-2.68 |
| **Pooled big lakes against the rest of the country** | 47 | 0.33 | 6377 | 0.23 | 1.42 | 1.18-1.71 | 1.21-1.65 |
| Pooled big lakes against the rest, June to August | 47 | 0.24 | 6377 | 0.14 | 1.73 | 1.35-2.21 | 1.43-2.07 |
| Pooled big lakes against the rest, September to November | 47 | 0.04 | 6377 | 0.05 | 0.81 | 0.49-1.20 | 0.48-1.18 |
| Pooled big lakes against the rest, December to February | 47 | 0.00 | 6377 | 0.00 | 0.80 | 0.27-1.47 | 0.27-1.66 |
| Pooled big lakes against the rest, March to May | 47 | 0.05 | 6377 | 0.04 | 1.12 | 0.79-1.46 | 0.79-1.54 |
| Northern plain against the other under-300 m land | 1033 | 0.12 | 3256 | 0.18 | 0.66 | 0.56-0.77 | 0.55-0.77 |
| Landes plain against the other under-300 m land | 338 | 0.19 | 3951 | 0.17 | 1.17 | 0.95-1.37 | 0.92-1.43 |
| **Pooled plains against the other under-300 m land** | 1371 | 0.14 | 2918 | 0.18 | 0.77 | 0.66-0.87 | 0.66-0.87 |
| Pooled plains against the rest of the country | 1371 | 0.14 | 5053 | 0.26 | 0.54 | 0.45-0.61 | 0.46-0.62 |
| Pooled plains against the other low land, June to August | 1371 | 0.09 | 2918 | 0.10 | 0.89 | 0.75-1.00 | 0.76-1.02 |
| Pooled plains against the other low land, September to November | 1371 | 0.01 | 2918 | 0.04 | 0.29 | 0.19-0.38 | 0.18-0.40 |
| Pooled plains against the other low land, December to February | 1371 | 0.00 | 2918 | 0.00 | 0.73 | 0.43-1.19 | 0.42-1.22 |
| Pooled plains against the other low land, March to May | 1371 | 0.04 | 2918 | 0.03 | 1.07 | 0.88-1.27 | 0.89-1.23 |
| **North of 46.5 N against the south** | 3414 | 0.12 | 3010 | 0.36 | 0.33 | 0.25-0.42 | 0.27-0.40 |
| North against south, high land only (at least 1,000 m) | 6 | 0.31 | 454 | 0.50 | 0.62 | 0.48-0.79 | 0.48-0.80 |
| North against south, low land only (under 300 m) | 2936 | 0.11 | 1353 | 0.29 | 0.37 | 0.29-0.46 | 0.30-0.46 |
| North against south, mainland only | 3414 | 0.12 | 2914 | 0.34 | 0.35 | 0.27-0.44 | 0.29-0.42 |
| North against south, June to August | 3414 | 0.08 | 3010 | 0.21 | 0.36 | 0.27-0.48 | 0.28-0.47 |
| North against south, September to November | 3414 | 0.01 | 3010 | 0.08 | 0.15 | 0.08-0.23 | 0.08-0.23 |
| North against south, December to February | 3414 | 0.00 | 3010 | 0.01 | 0.28 | 0.18-0.46 | 0.17-0.46 |
| North against south, March to May | 3414 | 0.03 | 3010 | 0.06 | 0.48 | 0.36-0.64 | 0.36-0.64 |

The pooled and mean-of-yearly figures, with years above 1: high ground pooled
2.32, mean of yearly 2.74, ahead in 16 of 16 years; Pyrenees 3.00 and 3.14,
16 of 16; French Alps 2.98 and 4.25, 16 of 16; Massif Central 1.86 and 1.93,
16 of 16; Jura 1.55 and 1.54, 12 of 16; Vosges 1.55 and 1.54, 10 of 16;
named ranges pooled 1.80 and 1.95, 16 of 16; coast 1.22 and 1.34, 13 of 16;
Atlantic coast 0.30 and 0.28, 0 of 16; Mediterranean coast 2.56 and 2.84, 15
of 16; Corsica 4.35 and 4.99, 16 of 16; Lake Geneva 1.22 and 1.22, 10 of 16;
Lake Annecy 1.31 and 1.37, 10 of 16; Lake Bourget 1.13 and 1.13, 12 of 16;
Lake Der-Chantecoq 0.75 and 0.84, 4 of 16; Lake Serre-Poncon 2.16 and 2.51,
14 of 16; pooled lakes 1.42 and 1.53, 13 of 16; northern plain 0.66 and
0.65, 2 of 16; Landes plain 1.17 and 1.01, 7 of 16; pooled plains 0.77 and
0.72, 2 of 16; north against south 0.33 and 0.32, 0 of 16. No pooled figure
flips against its mean of yearly ratios, though the French Alps and Corsica
means sit well above their pooled figures because the quiet early years,
when this network heard least, weigh more in the mean.

Sensitivity, period halves 2010-2017 and 2018-2025, pooled: high ground 2.76
and 2.04; Pyrenees 4.07 and 2.34; French Alps 3.61 and 2.59; Massif Central
2.15 and 1.69; Jura 1.20 and 1.76; Vosges 1.13 and 1.80; pooled ranges 2.07
and 1.63; coast 1.25 and 1.21; Atlantic coast 0.31 and 0.30; Mediterranean
coast 2.81 and 2.39; Corsica 4.38 and 4.32; Lake Geneva 1.27 and 1.19; Lake
Annecy 1.40 and 1.25; Lake Bourget 1.08 and 1.16; Lake Der-Chantecoq 0.76
and 0.75; Lake Serre-Poncon 2.28 and 2.08; pooled lakes 1.48 and 1.38;
northern plain 0.68 and 0.64; Landes plain 1.08 and 1.22; pooled plains 0.77
and 0.77; north against south 0.26 and 0.38. The southern high-ground and
range leads shrink in the second half and the northern Jura and Vosges leads
grow, which is the network hearing the north better over time as much as the
weather (quality.md), and one more reason the sizes, not the directions, are
the unsettled part. Geography splits, pooled: high ground north of 46.5 N
2.66 (6 cells against 3,408) and south of it 1.50 (454 against 2,556); high
ground on the mainland 2.35 and on Corsica 1.06 (17 cells against 78), so the
high-ground lead is a mainland, above all a southern, figure; pooled ranges
north of 46.5 N 2.27 and south 1.14; coast north of 46.5 N 0.46 (147 cells)
and south 1.50, mainland coast 0.86 and Corsican coast 0.79; north against
south on the mainland only 0.35, much the same as with Corsica in.

**Compared with chance.** The pooled-range, coast and Atlantic-coast outlines
each span so much of the country that they fit in no other place inside the
metropolitan outline at all, so a moved-outline range and maximum do not exist
for them and the fake controls below carry those three claims; that is stated
rather than a range being invented. The pooled-lake outline fits in 1,796
other places: middle 0.81, 95 % range 0.48 to 2.03, maximum 2.33, with 280
of the 1,796 as high as the real 1.42 — a lake-shaped patch placed in the
south-east does as well, as the leaning pooled figure says. The Corsica
outline fits in 3,899 other places: middle 0.64, 95 % range 0.30 to 2.50,
maximum 3.90, none as high as the real 4.35. The pooled-plain outline fits in
only 6 other places: middle 0.64, 95 % range 0.62 to 0.68, maximum 0.68,
all 6 as high as the real 0.54 against the rest — a plain-shaped patch is
quiet wherever it is put, so the moved outline alone does not settle the
plains either, and with 6 places it is barely a control. The
Mediterranean-coast outline fits in 2,175 other places: middle 0.61, 95 %
range 0.36 to 2.15, maximum 3.54, with 24 of the 2,175 as high as the real
2.57 against the rest. Fake high grounds, 2,000 same-size sets drawn from the
cells under 1,000 m: middle 0.90, 95 % range 0.82 to 0.99, maximum 1.06,
none as high as the real 2.32 — the high ground is busier than any same-size
set of lower cells. Fake pooled ranges, 2,000 elevation-band-matched sets
from all the land: middle 2.22, 95 % range 2.16 to 2.28, maximum 2.31, all
2,000 as high as the real 1.80 — matched on elevation, fake ranges do
better than the named ones, because the busiest high cells in the south-east
sit outside the range boxes or in their foothills, so the pooled range
figure is an elevation-and-place figure, not a range-name figure. Fake
pooled lakes, 2,000 elevation-band-matched sets from the non-lake land:
middle 1.71, 95 % range 1.41 to 2.06, maximum 2.37, 1,943 of 2,000 as high
as the real 1.42 — the lakes are quieter than fake foothill sets of the same
heights, which is why no lake lead is settled. Fake Corsicas, 2,000
elevation-band-matched sets from all the land: middle 1.35, 95 % range 1.15
to 1.59, maximum 1.84, none as high as the real 4.35. Fake pooled plains,
2,000 same-size sets from the under-300 m land outside the plains: middle
1.12, 95 % range 1.05 to 1.19, maximum 1.25, all 2,000 as high as the real
0.77. Fake coasts, 2,000 same-size sets from inland cells under 500 m:
middle 0.77, 95 % range 0.69 to 0.86, maximum 0.93, none as high as the real
1.22 in this network, with the same FLASHMAP all-year caveat as the coast
itself. Land-sea label swaps are above: middle 1.00, 95 % range 0.94 to
1.06, maximum 1.11, 99 of 2,000 as high as the real 1.05, inside the chance
range.

**Second network.** FLASHMAP ground strokes on quarter-degree cells, 2019-2025,
lat and lon read as south-west cell corners, the same boxes and thresholds on
1,020 quarter-degree cells with height known, ranges from resampling the seven
years 2,000 times (`second.py`). Every claim's second-network figure and cell
count is in the Answer above; the full table is below. Lake Der-Chantecoq has
no quarter-degree cells, so that claim rests on the first network alone and
is marked leaning or not settled wherever it appears. The DWD monthly grid
(LINET) is a third network in the east and north only, east of 5 E and north
of 46 N: 119 of the 1,020 quarter-degree cells, holding 753 of the 6,424 grid
cells and 9.0 % of the counted strokes, and it disagrees with both world
networks there — it ranks those cells unlike WGLC (rank correlation -0.04)
and unlike FLASHMAP (-0.25), where Italy's and Switzerland's DWD subsets
rank alike at 0.79 and 0.63. There it puts the high ground quiet (0.56,
range 0.48-0.68, on 3 cells, against WGLC 1.52 on the same cells and years),
the French Alps quiet (0.49 on 2 cells) and the Jura quiet (0.66 on 6
cells), the Vosges busy (1.74, range 1.32-2.15, on 5 cells, agreeing with
the world networks' leaning lead), the named ranges pooled level (1.06,
range 0.95-1.20 spanning 1, on 13 cells) and the pooled lakes quiet (0.46
on 2 cells). It has no coast cells and no northern-plain cells in that
subset, so it says nothing about the coast or the plains, and its
north-against-south figure inside the subset (2.25) compares the east's
north with the east's Alpine south, not with the country. The DWD subset is
small and its counting changed over the years (countries/DE/quality.md), so
it does not overturn the two world networks' settled directions; what it
does is mark the east-and-north high-ground, Alps, Jura and lake figures as
not settled across all three networks, and that is stated wherever they
appear.

| Cells | Season | Cells | Other cells | FLASHMAP | Range | WGLC, same cells and years | Range |
|---|---|---|---|---|---|---|---|
| Mean height at least 1000 m, against lower | All year | 73 | 947 | 1.53 | 1.32-1.90 | 2.00 | 1.63-2.55 |
| Mean height at least 1000 m, against lower | June to August | 73 | 947 | 1.80 | 1.51-2.27 | 2.54 | 1.87-3.48 |
| Mean height at least 1000 m, against lower | September to November | 73 | 947 | 0.99 | 0.76-1.40 | 1.29 | 0.92-1.86 |
| Mean height at least 1000 m, against lower | December to February | 73 | 947 | 0.68 | 0.42-1.11 | 0.75 | 0.49-1.07 |
| Mean height at least 1000 m, against lower | March to May | 73 | 947 | 1.08 | 0.80-1.50 | 1.41 | 0.91-1.89 |
| Pyrenees, against the under-300 m land | All year | 14 | 671 | 1.46 | 1.24-1.70 | 1.98 | 1.51-2.56 |
| Pyrenees, against the under-300 m land | June to August | 14 | 671 | 1.77 | 1.47-2.09 | 2.58 | 1.72-3.73 |
| Pyrenees, against the under-300 m land | September to November | 14 | 671 | 0.82 | 0.45-1.56 | 0.94 | 0.42-1.99 |
| Pyrenees, against the under-300 m land | December to February | 14 | 671 | 1.04 | 0.19-2.39 | 1.41 | 0.34-2.42 |
| Pyrenees, against the under-300 m land | March to May | 14 | 671 | 1.09 | 0.70-1.57 | 1.56 | 0.93-2.22 |
| French Alps, against the under-300 m land | All year | 36 | 671 | 1.83 | 1.41-2.59 | 2.67 | 1.99-3.86 |
| French Alps, against the under-300 m land | June to August | 36 | 671 | 2.34 | 1.74-3.49 | 3.64 | 2.38-6.00 |
| French Alps, against the under-300 m land | September to November | 36 | 671 | 0.87 | 0.60-1.36 | 1.49 | 0.85-2.71 |
| French Alps, against the under-300 m land | December to February | 36 | 671 | 0.50 | 0.10-1.05 | 0.66 | 0.09-1.61 |
| French Alps, against the under-300 m land | March to May | 36 | 671 | 1.04 | 0.65-1.72 | 1.56 | 0.73-2.60 |
| Massif Central, against the under-300 m land | All year | 63 | 671 | 1.72 | 1.44-2.16 | 1.78 | 1.43-2.25 |
| Massif Central, against the under-300 m land | June to August | 63 | 671 | 1.76 | 1.44-2.29 | 1.69 | 1.28-2.35 |
| Massif Central, against the under-300 m land | September to November | 63 | 671 | 1.96 | 1.45-2.97 | 2.66 | 1.50-4.63 |
| Massif Central, against the under-300 m land | December to February | 63 | 671 | 1.55 | 0.17-3.60 | 0.91 | 0.21-1.90 |
| Massif Central, against the under-300 m land | March to May | 63 | 671 | 1.10 | 0.60-1.61 | 1.18 | 0.78-1.48 |
| Jura, against the under-300 m land | All year | 6 | 671 | 1.48 | 1.24-1.79 | 1.88 | 1.61-2.21 |
| Jura, against the under-300 m land | June to August | 6 | 671 | 1.73 | 1.19-2.45 | 2.13 | 1.54-3.30 |
| Jura, against the under-300 m land | September to November | 6 | 671 | 0.85 | 0.30-1.43 | 1.53 | 0.37-2.69 |
| Jura, against the under-300 m land | December to February | 6 | 671 | 1.87 | 0.67-3.28 | 2.61 | 0.81-3.96 |
| Jura, against the under-300 m land | March to May | 6 | 671 | 1.33 | 0.53-2.26 | 1.56 | 0.76-2.45 |
| Vosges, against the under-300 m land | All year | 5 | 671 | 1.39 | 0.92-2.02 | 1.93 | 1.13-3.05 |
| Vosges, against the under-300 m land | June to August | 5 | 671 | 1.93 | 1.31-2.68 | 2.88 | 1.92-4.85 |
| Vosges, against the under-300 m land | September to November | 5 | 671 | 0.31 | 0.10-0.80 | 0.41 | 0.11-0.99 |
| Vosges, against the under-300 m land | December to February | 5 | 671 | 0.41 | 0.10-0.75 | 0.50 | 0.14-0.78 |
| Vosges, against the under-300 m land | March to May | 5 | 671 | 0.69 | 0.28-1.29 | 1.18 | 0.38-2.17 |
| Named ranges pooled, against the rest | All year | 124 | 896 | 1.44 | 1.24-1.76 | 1.63 | 1.36-1.99 |
| Named ranges pooled, against the rest | June to August | 124 | 896 | 1.60 | 1.34-1.99 | 1.84 | 1.43-2.40 |
| Named ranges pooled, against the rest | September to November | 124 | 896 | 1.19 | 0.94-1.69 | 1.51 | 0.95-2.33 |
| Named ranges pooled, against the rest | December to February | 124 | 896 | 0.92 | 0.30-1.68 | 0.74 | 0.32-1.03 |
| Named ranges pooled, against the rest | March to May | 124 | 896 | 1.04 | 0.76-1.31 | 1.21 | 0.89-1.46 |
| Coast cells, against the inland | All year | 85 | 935 | 1.06 | 0.87-1.30 | 1.35 | 1.03-1.77 |
| Coast cells, against the inland | June to August | 85 | 935 | 0.81 | 0.58-1.04 | 1.00 | 0.74-1.32 |
| Coast cells, against the inland | September to November | 85 | 935 | 2.04 | 1.52-2.64 | 2.82 | 1.83-3.92 |
| Coast cells, against the inland | December to February | 85 | 935 | 3.03 | 2.08-4.56 | 3.47 | 2.32-4.99 |
| Coast cells, against the inland | March to May | 85 | 935 | 0.73 | 0.59-0.86 | 0.82 | 0.60-1.14 |
| Atlantic coast, against the inland | All year | 60 | 935 | 0.43 | 0.36-0.53 | 0.38 | 0.32-0.43 |
| Atlantic coast, against the inland | June to August | 60 | 935 | 0.41 | 0.32-0.54 | 0.33 | 0.25-0.39 |
| Atlantic coast, against the inland | September to November | 60 | 935 | 0.40 | 0.26-0.62 | 0.40 | 0.25-0.64 |
| Atlantic coast, against the inland | December to February | 60 | 935 | 1.67 | 1.01-2.76 | 1.80 | 0.98-2.95 |
| Atlantic coast, against the inland | March to May | 60 | 935 | 0.54 | 0.38-0.72 | 0.42 | 0.27-0.57 |
| Mediterranean coast, against the inland | All year | 15 | 935 | 2.38 | 1.64-3.47 | 3.02 | 2.03-4.25 |
| Mediterranean coast, against the inland | June to August | 15 | 935 | 1.37 | 0.84-2.13 | 1.80 | 1.20-2.76 |
| Mediterranean coast, against the inland | September to November | 15 | 935 | 6.38 | 4.01-9.21 | 7.99 | 5.38-10.20 |
| Mediterranean coast, against the inland | December to February | 15 | 935 | 4.38 | 2.95-6.22 | 5.44 | 3.42-8.06 |
| Mediterranean coast, against the inland | March to May | 15 | 935 | 1.23 | 0.64-1.85 | 1.65 | 0.68-2.78 |
| Corsica, against the mainland | All year | 13 | 1007 | 2.72 | 2.26-3.28 | 4.38 | 3.30-5.92 |
| Corsica, against the mainland | June to August | 13 | 1007 | 2.56 | 1.71-3.46 | 4.22 | 2.56-6.11 |
| Corsica, against the mainland | September to November | 13 | 1007 | 3.90 | 1.92-6.06 | 6.88 | 2.63-11.63 |
| Corsica, against the mainland | December to February | 13 | 1007 | 6.89 | 4.20-10.36 | 7.64 | 4.51-12.37 |
| Corsica, against the mainland | March to May | 13 | 1007 | 1.11 | 0.53-1.81 | 1.94 | 0.85-2.81 |
| Lake Geneva, against the rest | All year | 2 | 1018 | 1.08 | 0.76-1.50 | 1.17 | 0.96-1.48 |
| Lake Geneva, against the rest | June to August | 2 | 1018 | 1.36 | 0.81-2.01 | 1.53 | 1.00-2.25 |
| Lake Geneva, against the rest | September to November | 2 | 1018 | 0.48 | 0.16-0.86 | 0.58 | 0.16-1.10 |
| Lake Geneva, against the rest | December to February | 2 | 1018 | 1.06 | 0.41-2.44 | 1.28 | 0.24-3.69 |
| Lake Geneva, against the rest | March to May | 2 | 1018 | 0.57 | 0.37-0.82 | 0.75 | 0.22-1.22 |
| Lake Annecy, against the rest | All year | 1 | 1019 | 1.12 | 0.86-1.41 | 1.18 | 0.94-1.48 |
| Lake Annecy, against the rest | June to August | 1 | 1019 | 1.28 | 0.81-1.86 | 1.40 | 0.97-1.95 |
| Lake Annecy, against the rest | September to November | 1 | 1019 | 0.56 | 0.19-1.09 | 0.91 | 0.18-1.69 |
| Lake Annecy, against the rest | December to February | 1 | 1019 | 1.89 | 0.49-3.65 | 0.56 | 0.00-1.91 |
| Lake Annecy, against the rest | March to May | 1 | 1019 | 1.20 | 0.72-1.59 | 0.87 | 0.63-1.21 |
| Lake Bourget, against the rest | All year | 1 | 1019 | 1.02 | 0.91-1.15 | 1.34 | 1.05-1.71 |
| Lake Bourget, against the rest | June to August | 1 | 1019 | 1.12 | 0.84-1.42 | 1.44 | 1.02-1.91 |
| Lake Bourget, against the rest | September to November | 1 | 1019 | 0.90 | 0.28-1.56 | 1.69 | 0.22-3.37 |
| Lake Bourget, against the rest | December to February | 1 | 1019 | 1.36 | 0.50-2.12 | 1.33 | 0.30-2.65 |
| Lake Bourget, against the rest | March to May | 1 | 1019 | 0.63 | 0.45-0.88 | 0.60 | 0.24-0.89 |
| Lake Der-Chantecoq, against the rest | no quarter-degree cells | 0 | 1020 | - | - | - | - |
| Lake Serre-Poncon, against the rest | All year | 1 | 1019 | 1.78 | 1.27-2.52 | 2.33 | 1.50-3.32 |
| Lake Serre-Poncon, against the rest | June to August | 1 | 1019 | 2.05 | 1.36-3.12 | 2.69 | 1.59-4.23 |
| Lake Serre-Poncon, against the rest | September to November | 1 | 1019 | 1.15 | 0.53-2.49 | 1.78 | 0.31-4.44 |
| Lake Serre-Poncon, against the rest | December to February | 1 | 1019 | 2.39 | 0.00-5.41 | 3.99 | 0.00-9.26 |
| Lake Serre-Poncon, against the rest | March to May | 1 | 1019 | 1.31 | 0.68-2.11 | 1.76 | 0.57-3.86 |
| Pooled big lakes, against the rest | All year | 5 | 1015 | 1.22 | 0.98-1.54 | 1.45 | 1.19-1.76 |
| Pooled big lakes, against the rest | June to August | 5 | 1015 | 1.44 | 0.99-2.01 | 1.73 | 1.20-2.38 |
| Pooled big lakes, against the rest | September to November | 5 | 1015 | 0.72 | 0.35-1.17 | 1.11 | 0.42-1.90 |
| Pooled big lakes, against the rest | December to February | 5 | 1015 | 1.56 | 0.57-2.32 | 1.70 | 0.54-2.70 |
| Pooled big lakes, against the rest | March to May | 5 | 1015 | 0.86 | 0.71-1.08 | 0.95 | 0.58-1.26 |
| Northern plain, against the other under-300 m land | All year | 165 | 506 | 0.68 | 0.53-0.86 | 0.67 | 0.54-0.85 |
| Northern plain, against the other under-300 m land | June to August | 165 | 506 | 0.81 | 0.61-1.00 | 0.77 | 0.61-0.99 |
| Northern plain, against the other under-300 m land | September to November | 165 | 506 | 0.27 | 0.16-0.39 | 0.26 | 0.09-0.49 |
| Northern plain, against the other under-300 m land | December to February | 165 | 506 | 0.38 | 0.18-0.80 | 0.34 | 0.12-0.89 |
| Northern plain, against the other under-300 m land | March to May | 165 | 506 | 0.90 | 0.54-1.50 | 0.89 | 0.59-1.42 |
| Landes plain, against the other under-300 m land | All year | 50 | 621 | 1.30 | 1.09-1.52 | 1.23 | 0.87-1.55 |
| Landes plain, against the other under-300 m land | June to August | 50 | 621 | 1.40 | 1.28-1.52 | 1.20 | 0.85-1.51 |
| Landes plain, against the other under-300 m land | September to November | 50 | 621 | 0.71 | 0.42-1.25 | 0.60 | 0.29-1.19 |
| Landes plain, against the other under-300 m land | December to February | 50 | 621 | 3.32 | 1.44-6.57 | 3.11 | 0.90-6.58 |
| Landes plain, against the other under-300 m land | March to May | 50 | 621 | 1.83 | 1.15-2.47 | 1.83 | 1.33-2.35 |
| Pooled plains, against the other under-300 m land | All year | 215 | 456 | 0.82 | 0.66-0.99 | 0.79 | 0.62-0.94 |
| Pooled plains, against the other under-300 m land | June to August | 215 | 456 | 0.96 | 0.77-1.15 | 0.87 | 0.68-1.03 |
| Pooled plains, against the other under-300 m land | September to November | 215 | 456 | 0.34 | 0.23-0.46 | 0.31 | 0.16-0.47 |
| Pooled plains, against the other under-300 m land | December to February | 215 | 456 | 1.05 | 0.44-1.92 | 0.95 | 0.31-1.83 |
| Pooled plains, against the other under-300 m land | March to May | 215 | 456 | 1.19 | 0.97-1.49 | 1.17 | 0.92-1.53 |
| North of 46.5 N, against the south | All year | 543 | 477 | 0.46 | 0.36-0.58 | 0.39 | 0.26-0.55 |
| North of 46.5 N, against the south | June to August | 543 | 477 | 0.53 | 0.41-0.66 | 0.46 | 0.29-0.67 |
| North of 46.5 N, against the south | September to November | 543 | 477 | 0.22 | 0.13-0.34 | 0.18 | 0.07-0.32 |
| North of 46.5 N, against the south | December to February | 543 | 477 | 0.26 | 0.14-0.52 | 0.24 | 0.12-0.46 |
| North of 46.5 N, against the south | March to May | 543 | 477 | 0.63 | 0.39-1.03 | 0.52 | 0.36-0.87 |

| Cells (east of 5 E, north of 46 N only) | Season | Cells | Other cells | DWD | Range | WGLC, same cells and years | Range |
|---|---|---|---|---|---|---|---|
| Mean height at least 1000 m, against lower | All year | 3 | 116 | 0.56 | 0.48-0.68 | 1.52 | 1.20-2.13 |
| Mean height at least 1000 m, against lower | June to August | 3 | 116 | 0.56 | 0.46-0.70 | 1.58 | 1.19-2.35 |
| Mean height at least 1000 m, against lower | September to November | 3 | 116 | 0.61 | 0.31-1.07 | 1.91 | 0.65-3.48 |
| Mean height at least 1000 m, against lower | December to February | 3 | 116 | 0.79 | 0.50-1.81 | 1.70 | 1.03-2.37 |
| Mean height at least 1000 m, against lower | March to May | 3 | 116 | 0.49 | 0.30-0.71 | 1.09 | 0.64-1.52 |
| French Alps, against the under-300 m land | All year | 2 | 53 | 0.49 | 0.40-0.61 | 1.78 | 1.37-2.53 |
| French Alps, against the under-300 m land | June to August | 2 | 53 | 0.53 | 0.43-0.66 | 1.92 | 1.29-3.11 |
| French Alps, against the under-300 m land | September to November | 2 | 53 | 0.39 | 0.19-0.96 | 1.91 | 0.48-5.67 |
| French Alps, against the under-300 m land | December to February | 2 | 53 | 0.57 | 0.27-3.06 | 1.23 | 0.41-6.86 |
| French Alps, against the under-300 m land | March to May | 2 | 53 | 0.27 | 0.16-0.48 | 1.20 | 0.44-2.24 |
| Jura, against the under-300 m land | All year | 6 | 53 | 0.66 | 0.58-0.77 | 1.67 | 1.24-2.36 |
| Jura, against the under-300 m land | June to August | 6 | 53 | 0.61 | 0.52-0.71 | 1.42 | 1.11-2.01 |
| Jura, against the under-300 m land | September to November | 6 | 53 | 1.00 | 0.45-1.70 | 3.73 | 0.84-7.93 |
| Jura, against the under-300 m land | December to February | 6 | 53 | 1.14 | 0.67-3.89 | 3.60 | 1.77-7.10 |
| Jura, against the under-300 m land | March to May | 6 | 53 | 0.83 | 0.34-1.34 | 1.68 | 0.96-2.37 |
| Vosges, against the under-300 m land | All year | 5 | 53 | 1.74 | 1.32-2.15 | 1.71 | 1.16-2.50 |
| Vosges, against the under-300 m land | June to August | 5 | 53 | 1.92 | 1.50-2.32 | 1.91 | 1.26-2.83 |
| Vosges, against the under-300 m land | September to November | 5 | 53 | 0.99 | 0.38-2.28 | 0.99 | 0.32-2.13 |
| Vosges, against the under-300 m land | December to February | 5 | 53 | 0.60 | 0.14-1.18 | 0.69 | 0.20-2.64 |
| Vosges, against the under-300 m land | March to May | 5 | 53 | 0.91 | 0.36-1.83 | 1.27 | 0.37-2.56 |
| Named ranges pooled, against the rest | All year | 13 | 106 | 1.06 | 0.95-1.20 | 1.57 | 1.29-1.92 |
| Named ranges pooled, against the rest | June to August | 13 | 106 | 1.10 | 0.97-1.26 | 1.58 | 1.26-1.99 |
| Named ranges pooled, against the rest | September to November | 13 | 106 | 0.90 | 0.51-1.38 | 1.97 | 0.76-3.12 |
| Named ranges pooled, against the rest | December to February | 13 | 106 | 0.81 | 0.54-1.72 | 1.53 | 0.90-2.06 |
| Named ranges pooled, against the rest | March to May | 13 | 106 | 0.85 | 0.55-1.14 | 1.36 | 0.99-1.66 |
| Coast cells, against the inland | no quarter-degree cells | 0 | 119 | - | - | - | - |
| Pooled big lakes, against the rest | All year | 2 | 117 | 0.46 | 0.35-0.60 | 1.24 | 0.91-1.81 |
| Pooled big lakes, against the rest | June to August | 2 | 117 | 0.48 | 0.35-0.64 | 1.31 | 0.80-2.22 |
| Pooled big lakes, against the rest | September to November | 2 | 117 | 0.50 | 0.24-0.89 | 1.48 | 0.50-3.10 |
| Pooled big lakes, against the rest | December to February | 2 | 117 | 0.74 | 0.35-2.53 | 1.53 | 0.36-5.52 |
| Pooled big lakes, against the rest | March to May | 2 | 117 | 0.27 | 0.13-0.44 | 0.83 | 0.23-1.40 |
| Northern plain, against the other under-300 m land | no quarter-degree cells | 0 | 53 | - | - | - | - |
| North of 46.5 N, against the south | All year | 106 | 13 | 2.25 | 1.61-2.90 | 0.85 | 0.52-1.23 |
| North of 46.5 N, against the south | June to August | 106 | 13 | 2.30 | 1.60-2.98 | 0.90 | 0.50-1.41 |
| North of 46.5 N, against the south | September to November | 106 | 13 | 1.68 | 1.06-2.70 | 0.46 | 0.27-1.05 |
| North of 46.5 N, against the south | December to February | 106 | 13 | 1.13 | 0.33-3.10 | 0.58 | 0.14-1.44 |
| North of 46.5 N, against the south | March to May | 106 | 13 | 2.63 | 1.73-3.85 | 1.06 | 0.75-1.49 |

**What could mislead.** The scale is about three fold too low and unevenly so:
this data has 0.29 times FLASHMAP's ground strokes alone in 2019-2025, and
the ratio runs from 0.37 south of 44.0 N down to 0.25 from 46.5 to 49.0 N
and 0.27 north of 49.0 N, and from 0.25 west of 3.0 E to 0.38 east of 6.0 E
and 0.45 on Corsica, so this network under-hears the north and west most, in
exactly the direction that deepens the Atlantic-coast, northern-plain and
north-against-south quietness and flatters Corsica and the Mediterranean
coast — which is why those figures are only called settled where FLASHMAP,
on the same cells, settles them too, and their sizes are not settled even
then. Summer is under-weighted (the ratio is 0.23-0.26 in June to September
against 0.43-0.58 in October to May), so summer figures are the least exact.
The years cannot be compared: counted strokes run from 29,192 in 2011 to
243,847 in 2023 as the network grew and changed, with a step up in 2014, so
ratios within the same years are used throughout and no year-on-year claim
is made. Across the borders, Italy to the south-east is lit from this same
world grid in the companion package (its high ground quiet at 0.76, its
Western Alps 0.42, its coast 1.29 and its pooled lakes 0.98), Switzerland to
the east likewise (high ground 0.96 and level, its Alps pooled quiet at
0.69, its Jura 0.88, its big lakes pooled 0.86), Germany to the north-east
is lit from the DWD grid (high ground by itself shows nothing there, mast
cells 1.05-1.06 times their neighbours), and Spain to the south-west is lit
from FLASHMAP with a WGLC check (its Pyrenees peak, Aneto, 1.66 in FLASHMAP
and 1.58 in WGLC, its six peaks pooled 1.31 and 1.26, Mallorca 0.98) — so
France's busy Pyrenees continue Spain's, its busy Jura and lakes do not
continue Switzerland's quiet ones, and its busy French Alps against Italy's
and Switzerland's quiet Alps say as much about the low-land denominator,
France's vast quiet north-west, and where each network under-hears, as about
the mountains themselves. Power framing, recomputed from the counted strokes:
the high ground holds 321,464 counted strokes; at parity with the lower land
it would hold 138,274, at Italy's 0.76 it would hold 105,088, at
Switzerland's 0.96 it would hold 132,743 and at Spain's six-peaks 1.26 it
would hold 174,225, so a level or quiet high ground is ruled out many times
over in this network and the lead is larger than any neighbour's. Corsica
holds 134,356; at parity with the mainland 30,915, at Sicily's 1.58 it would
hold 48,846 and at Sardinia's 0.61 it would hold 18,858. The pooled lakes
hold 21,373; at parity 15,051, at Switzerland's 0.86 they would hold 12,944
and at Italy's 0.98 they would hold 14,750, inside what the fake-lake
control allows, which is why that figure is leaning. The coast holds
105,888; at parity with the inland 86,488 and at Italy's 1.29 it would hold
111,570. The pooled plains hold 252,839; at parity with the other low land
328,701 and at the Po plain's 0.68 they would hold 223,516.

Elevation: Copernicus DEM GLO-90, European Space Agency, free to use with attribution,
https://spacedata.copernicus.eu/collections/copernicus-digital-elevation-model .
`elevation.csv` holds, for every grid cell, the share of sampled points above sea
level and the mean, 90th percentile and highest elevation of those points from the DEM;
the lake surfaces count as land, so land share says nothing about the lakes' water.
Licence: WGLC CC BY-SA 4.0 followed (the Zenodo record's licence field says CC BY
4.0, its text and README say CC BY-SA 4.0; the stricter one is followed, as in
countries/VE, CY, ME, GR, AM, GE, AZ, LB, IL, AL, BA, HR, RS, MK, BG, RO, HU, CH,
CZ, SK and SI). FLASHMAP CC BY 4.0 in its record and file, CC BY-SA in its README.
DWD CC BY 4.0. Borders: Natural Earth, public domain.
