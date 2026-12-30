# Czechia: does lightning prefer the border ranges, the reservoirs, or the lowlands?

**Answer:** the east, and inside it the Beskydy; the high ground only modestly, and
not in the west's highest range. The pooled high ground (mean elevation at least
750 m, 56 cells) gets 1.16 times the lower land pooled (range 1.05-1.28), 1.19 as a
mean of yearly ratios, ahead in 13 of 16 years, stronger east of 15.8 E (1.42) than
west of it (1.09) and south of 49.8 N (1.25) than north (1.04) — but at coarser
cells neither network finds a high-ground lead (FLASHMAP 0.95, range 0.84-1.07
spanning 1, on 6 quarter-degree cells against WGLC 1.06 on the same cells and
years; a lead neither network finds at that size is not a lead repeated), so the
high-ground figure rests mainly on this finer grid, with a third network in the
west agreeing (DWD 1.36, range 1.12-1.64, on 4 cells west of 15 E). The bands do
not rise with height: 750-1,000 m cells get 1.13 times the under-400 m land,
550-750 m 0.97, 400-550 m 0.92 and the 4 cells at least 1,000 m 0.93. The five
named border ranges pooled get 1.29 times the rest (1.16-1.42), ahead in 14 of 16
years, east 1.56 and west 1.19, and FLASHMAP only leans the same way (1.14, range
1.00-1.37 touching 1, on 11 quarter-degree cells against 75 here and WGLC 1.32 on
the same cells and years) — because the ranges are not one effect: the Beskydy get
2.59 times the low land and FLASHMAP repeats that settled (1.90, range 1.42-2.38,
on 2 cells against WGLC 2.12), the Krušné hory 1.19 with a range spanning 1 and
no lead in either other network, the Jeseníky 1.07 and the Šumava 0.99, both
level, and the Krkonoše, the highest range, quiet at 0.72 (0.64-0.84) with no
quarter-degree cell at all, so that quietness rests on this network alone. The big
reservoirs pooled get 0.92 times the rest (0.82-1.05 spanning 1), west 1.07 and
east 0.61, and FLASHMAP leans quieter (0.78, range 0.62-1.00 touching 1, on 5
cells against WGLC 0.81) while the DWD grid in the west reverses them (1.38, range
1.10-1.70, on 4 cells against WGLC 1.00), so no reservoir lead or quietness is
settled across networks; separately Nechranice is busy on this grid (1.38) and
quiet at coarser cells in both networks, Orlík (0.71) and Nové Mlýny (0.70) are
quiet here and lean quiet there, Lipno is level (0.98) and Švihov 0.87 with no
quarter-degree cell. The pooled lowlands get 0.95 against the other low land
(0.85-1.06), no lead in either network at coarser cells (FLASHMAP 0.90, range
0.77-1.10, on 19 cells against WGLC 0.98), flipping by geography and period
below. The west as a whole gets 0.79 times the east pooled (0.63-0.97), 0.89 mean
of yearly, and FLASHMAP repeats the east's lead settled (west 0.61, range
0.50-0.83, against WGLC 0.67 on the same cells and years) — but that east lead is
a second-half figure (west against east 1.00 in 2010-2017 and 0.68 in 2018-2025)
and a high-ground figure (0.62 within the high land, 0.94 within the low land),
which is the geography and period qualifier the headline needs.

**Method:** the 985 cells of the grid are grouped by their mean elevation
(`elevation.csv`, from the Copernicus DEM; see below), each band shown separately
so a pooled "mountains" figure cannot hide where an effect lives. Czechia is a
moderate-height country — Sněžka is 1,603 m and only 4 cells average at least
1,000 m — so the bands are Czechia's own: at least 1,000 m, 750-1,000, 550-750 and
400-550 m against the under-400 m land, pooled at least 750 m against under
750 m. Five named border ranges at least 600 m — the Krkonoše (cells centred
50.55-50.95 N, 15.35-16.05 E, 7 cells), the Jeseníky (49.95-50.25 N, 17.0-17.45 E,
12), the Šumava (48.75-49.25 N, 13.45-14.35 E, 28), the Krušné hory (50.25-50.75 N,
12.35-13.85 E, 19) and the Beskydy (49.35-49.65 N, 18.15-18.75 E, 9) — are tested
separately and pooled. The big reservoirs are tested by rectangles fixed in
advance following each reservoir, shore and water cells together, as the big
lakes are tested in North Macedonia, Albania, Armenia and Tanzania: Lipno
(48.55-48.85 N, 13.95-14.45 E, 17 cells), Orlík (49.35-49.65 N, 14.05-14.35 E,
16), Nechranice (50.25-50.45 N, 13.25-13.55 E, 12), Nové Mlýny (48.85-49.0 N,
16.45-16.75 E, 8) and Švihov (49.65-49.85 N, 15.05-15.35 E, 12), separately and
pooled. Two lowlands under 300 m — the Polabí (50.0-50.55 N, 14.3-15.9 E, 68
cells) and the south Moravian lowland (48.65-49.15 N, 16.3-17.5 E, 45) — are
tested separately and pooled against the other under-400 m land, and the west
(centres west of 15.8 E, 604 cells, roughly Bohemia) against the east (roughly
Moravia and Silesia), all heights and within the high and low land separately.
All boxes, the 600 m and 750 m thresholds and the 15.8 E split were fixed in
advance from the map of the ranges, reservoirs and lowlands, before any figures
were looked at; the five range boxes do not overlap and the five reservoir
rectangles do not overlap, and the Nechranice rectangle overlaps the Krušné hory
box on the map but its cells are low where the range cells are at least 600 m, so
no cell is in both. Czechia is landlocked, so there is no coast or land-sea test
here. Each comparison is pooled and as a mean of yearly ratios, because grouping
can flip a result. No two elevation bands overlap, so no stroke is counted twice
within any grouping. The ranges (95 %) come from resampling whole years, and
separately whole months, 2,000 times. Strokes arrive in storms, so single strokes
are not independent; with monthly data the year and the month are the clusters
that can be resampled. That is the monthly-data adaptation of resampling whole
storm days, and both ranges are shown. The data is a count per month and cell of
about 9 km, so masts cannot be tested; the minimum feature these cells can show
is a mountain range, a large reservoir or a plain. `test.py` does all of it. The
numbers per km² are about three times too low (quality.md); the ratios do not
depend on that, though the under-hearing is a little worse in the middle of the
country, which quality.md and the second network below are the controls for.

| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |
|---|---|---|---|---|---|---|---|
| At least 1,000 m | 4 | 0.28 | 378 | 0.30 | 0.93 | 0.76-1.15 | 0.75-1.15 |
| 750 to 1,000 m | 52 | 0.34 | 378 | 0.30 | 1.13 | 1.01-1.28 | 0.99-1.27 |
| 550 to 750 m | 191 | 0.29 | 378 | 0.30 | 0.97 | 0.92-1.04 | 0.89-1.05 |
| 400 to 550 m | 360 | 0.28 | 378 | 0.30 | 0.92 | 0.85-1.01 | 0.85-0.99 |
| **At least 750 m, pooled, against under 750 m** | 56 | 0.34 | 929 | 0.29 | 1.16 | 1.05-1.28 | 1.04-1.30 |
| At least 750 m, June to August | 56 | 0.26 | 929 | 0.22 | 1.21 | 1.07-1.37 | 1.06-1.36 |
| At least 750 m, September to November | 56 | 0.01 | 929 | 0.01 | 1.30 | 0.71-1.77 | 0.68-1.81 |
| At least 750 m, December to February | 56 | 0.00 | 929 | 0.00 | 1.73 | 1.06-3.91 | 1.01-3.55 |
| At least 750 m, March to May | 56 | 0.06 | 929 | 0.06 | 0.96 | 0.75-1.22 | 0.77-1.18 |
| Krkonoše (at least 600 m in its box) against the under-400 m land | 7 | 0.22 | 378 | 0.30 | 0.72 | 0.64-0.84 | 0.60-0.87 |
| Jeseníky (at least 600 m in its box) against the under-400 m land | 12 | 0.32 | 378 | 0.30 | 1.07 | 0.87-1.26 | 0.85-1.30 |
| Šumava (at least 600 m in its box) against the under-400 m land | 28 | 0.30 | 378 | 0.30 | 0.99 | 0.77-1.24 | 0.77-1.21 |
| Krušné hory (at least 600 m in its box) against the under-400 m land | 19 | 0.36 | 378 | 0.30 | 1.19 | 0.93-1.50 | 0.94-1.50 |
| Beskydy (at least 600 m in its box) against the under-400 m land | 9 | 0.78 | 378 | 0.30 | 2.59 | 1.87-3.26 | 1.98-3.32 |
| **Named ranges pooled, against under 750 m** | 75 | 0.37 | 929 | 0.29 | 1.27 | 1.15-1.40 | 1.13-1.42 |
| Named ranges pooled, against the rest of the country | 75 | 0.37 | 910 | 0.29 | 1.29 | 1.16-1.42 | 1.14-1.45 |
| Named ranges pooled, June to August | 75 | 0.28 | 910 | 0.22 | 1.31 | 1.14-1.51 | 1.13-1.52 |
| Named ranges pooled, September to November | 75 | 0.02 | 910 | 0.01 | 1.76 | 1.14-2.32 | 1.08-2.30 |
| Named ranges pooled, December to February | 75 | 0.00 | 910 | 0.00 | 2.58 | 2.06-4.64 | 1.76-4.18 |
| Named ranges pooled, March to May | 75 | 0.07 | 910 | 0.06 | 1.12 | 0.96-1.34 | 0.94-1.33 |
| Named ranges pooled against the pooled lowlands | 75 | 0.37 | 113 | 0.29 | 1.26 | 1.09-1.48 | 1.08-1.49 |
| Lipno reservoir cells against the rest of the country | 17 | 0.29 | 968 | 0.29 | 0.98 | 0.67-1.32 | 0.69-1.30 |
| Orlík reservoir cells against the rest of the country | 16 | 0.21 | 969 | 0.29 | 0.71 | 0.56-0.87 | 0.55-0.85 |
| Nechranice reservoir cells against the rest of the country | 12 | 0.40 | 973 | 0.29 | 1.38 | 0.98-1.88 | 1.01-1.79 |
| Nové Mlýny reservoir cells against the rest of the country | 8 | 0.20 | 977 | 0.29 | 0.70 | 0.53-0.89 | 0.50-0.92 |
| Švihov reservoir cells against the rest of the country | 12 | 0.25 | 973 | 0.29 | 0.87 | 0.67-1.10 | 0.65-1.12 |
| **Pooled big reservoirs against the rest of the country** | 65 | 0.27 | 920 | 0.29 | 0.92 | 0.82-1.05 | 0.81-1.05 |
| Pooled big reservoirs against the rest, June to August | 65 | 0.21 | 920 | 0.22 | 0.93 | 0.79-1.08 | 0.80-1.07 |
| Pooled big reservoirs against the rest, September to November | 65 | 0.01 | 920 | 0.01 | 1.17 | 0.76-1.64 | 0.77-1.58 |
| Pooled big reservoirs against the rest, December to February | 65 | 0.00 | 920 | 0.00 | 0.64 | 0.18-1.23 | 0.26-1.24 |
| Pooled big reservoirs against the rest, March to May | 65 | 0.05 | 920 | 0.06 | 0.88 | 0.66-1.20 | 0.65-1.22 |
| Polabí against the other under-400 m land | 68 | 0.31 | 310 | 0.30 | 1.03 | 0.83-1.26 | 0.88-1.21 |
| South Moravian lowland against the other under-400 m land | 45 | 0.26 | 333 | 0.31 | 0.86 | 0.64-1.12 | 0.69-1.05 |
| **Pooled lowlands against the other under-400 m land** | 113 | 0.29 | 265 | 0.31 | 0.95 | 0.85-1.06 | 0.87-1.05 |
| Pooled lowlands against the rest of the country | 113 | 0.29 | 872 | 0.29 | 1.00 | 0.89-1.10 | 0.90-1.10 |
| Pooled lowlands against the other low land, June to August | 113 | 0.23 | 265 | 0.23 | 1.01 | 0.89-1.13 | 0.90-1.14 |
| Pooled lowlands against the other low land, September to November | 113 | 0.01 | 265 | 0.01 | 0.72 | 0.52-0.98 | 0.50-1.00 |
| Pooled lowlands against the other low land, December to February | 113 | 0.00 | 265 | 0.00 | 1.28 | 0.00-2.48 | 0.30-2.40 |
| Pooled lowlands against the other low land, March to May | 113 | 0.05 | 265 | 0.07 | 0.80 | 0.68-0.92 | 0.68-0.92 |
| **West of 15.8 E against the east** | 604 | 0.27 | 381 | 0.33 | 0.79 | 0.63-0.97 | 0.68-0.94 |
| West against east, high land only (at least 750 m) | 41 | 0.29 | 15 | 0.47 | 0.62 | 0.49-0.81 | 0.48-0.80 |
| West against east, low land only (under 400 m) | 193 | 0.29 | 185 | 0.31 | 0.94 | 0.71-1.23 | 0.77-1.14 |
| West against east, June to August | 604 | 0.20 | 381 | 0.26 | 0.77 | 0.61-0.98 | 0.63-0.94 |
| West against east, September to November | 604 | 0.01 | 381 | 0.01 | 0.90 | 0.43-1.79 | 0.43-1.79 |
| West against east, December to February | 604 | 0.00 | 381 | 0.00 | 1.56 | 0.90-2.08 | 0.83-2.64 |
| West against east, March to May | 604 | 0.06 | 381 | 0.07 | 0.87 | 0.71-1.06 | 0.71-1.10 |

The high ground leads modestly, and height alone does not explain it. Pooled at
least 750 m is 1.16, 1.19 as a mean of yearly ratios, ahead in 13 of 16 years, in
both period halves (1.19 in 2010-2017, 1.14 in 2018-2025), holding 24,096 counted
strokes on 5.7 % of the area; within the west of 15.8 E it is 1.09 and within the
east 1.42, each against that half's lower land, and south of 49.8 N 1.25 against
1.04 north, so the pooled lead is carried by the southern and eastern high ground,
the Beskydy above all. Season by season the pooled high ground leads in summer
(1.21), when almost all of Czechia's lightning falls, and in autumn and winter on
very few strokes (1.30 and 1.73, wide ranges), and is level in spring (0.96).
That is close to Hungary's high ground at 1.25 across the south-eastern border
and below Austria's 1.42 in hours with lightning (1.58 in summer, 0.80 in
April-May, countries/AT), and unlike Switzerland's level high ground (0.96). At
parity with the lower land the high cells would hold about 20,794 counted
strokes, at Hungary's high-ground ratio of 1.25 times the lower land about 25,992,
at Austria's 1.42 about 29,527 and at Switzerland's 0.96 about 19,962, against the
24,096 counted, so a Hungarian-sized lead is what this network sees and an
Austrian-sized one is larger than it sees; the second network's level figure with
a range spanning 1 (0.95, 0.84-1.07) does not by itself settle a lead either way,
and the third network in the west puts the western high ground busier still
(below). The map shows the same thing: the brightest ground is the Beskydy in the
east and a patch of the Krušné hory in the north-west, the busiest single cell is
at 49.5 N, 18.6 E (1.09 strokes per km² a year, mean elevation 762 m, in the
Beskydy), and the darkest ground is western Bohemia, the quietest cell at 49.5 N,
13.6 E (0.13 per km² a year, mean elevation 543 m).

The named ranges are not one effect either. The Beskydy get 2.59 pooled, 2.90 mean
of yearly, ahead in 12 of 16 years, both halves 2.98 and 2.34 — by far the
busiest ground in the country. The Krušné hory get 1.19 pooled, 1.14 mean of
yearly, ahead in only 6 of 16 years, and falling between halves (1.60 then 0.92),
so their lead is the least settled of the busy ranges. The Jeseníky get 1.07
pooled, 0.96 mean of yearly, ahead in 8 of 16 years, halves 0.94 and 1.16; the
Šumava 0.99 pooled, 1.01 mean of yearly, ahead in 7 of 16 years, halves 0.92 and
1.03 — both level. The Krkonoše get 0.72 pooled, 0.82 mean of yearly, ahead in 2
of 16 years, both halves 0.77 and 0.69 — quiet, though they hold Sněžka, the
country's highest ground. Pooled, the named ranges are 1.29 against the rest,
1.28 mean of yearly, ahead in 14 of 16 years, both halves 1.39 and 1.22, busy in
every season (summer 1.31, autumn 1.76, spring 1.12, winter 2.58 on very few
strokes), and 1.26 against the pooled lowlands. So the order in this network is
Beskydy far ahead, Krušné hory leaning busy, Jeseníky and Šumava level, Krkonoše
quiet — an east-to-west and range-by-range pattern, not a height pattern, and the
elevation-matched fake ranges below are the control.

The reservoirs split, and the pooled figure should not be read without that split.
Nechranice's 12 cells get 1.38 pooled, 1.34 mean of yearly, ahead in 8 of 16
years, but falling between halves (1.92 then 1.01) and sitting under the Krušné
hory, so that lead is a place lead before it is a reservoir lead. Lipno's 17 cells
get 0.98 pooled, 0.94 mean of yearly, ahead in 6 of 16 years, halves 1.08 and
0.91 — level. Švihov gets 0.87 pooled, 1.00 mean of yearly, ahead in 5 of 16
years. Orlík gets 0.71 pooled, 0.68 mean of yearly, ahead in 3 of 16 years, and
Nové Mlýny 0.70 pooled and mean of yearly, ahead in 4 of 16 years, both quieter
in the first half than the second. Pooled, the five reservoirs get 0.92, 0.93
mean of yearly, ahead in 7 of 16 years, halves 1.01 and 0.87, holding 22,692
counted strokes on 6.6 % of the area; west of 15.8 E the pooled reservoirs get
1.07 against that half's rest and east of it 0.61 on only 8 cells (Nové Mlýny), so
the pooled quietness is an eastern-reservoir figure, not a countrywide one. Season
by season the pooled reservoirs are level to quiet in summer (0.93) and spring
(0.88), busy in autumn on few strokes (1.17) and quiet in winter on almost none
(0.64). At parity with the rest the pooled reservoir cells would hold about
24,542 counted strokes, at North Macedonia's pooled-lakes ratio of 0.59 times the
rest about 14,480 and at Hungary's Lake Balaton ratio of 0.93 about 22,824,
against the 22,692 counted, so a Macedonian-style quiet lake is ruled out for the
pooled Czech reservoirs in this network and a Balaton-style level one is what it
sees. A reservoir that drew storms the way the busy African lakes of countries/TZ
do would not look like this either. The third network disagrees about the pooled
reservoirs in the west (below), so this is a claim to hold loosely.

The lowlands are level, and flip. The Polabí's 68 cells get 1.03 against the other
under-400 m land pooled, 1.02 mean of yearly, ahead in 8 of 16 years, halves 1.17
and 0.95. The south Moravian lowland's 45 cells get 0.86 pooled, 0.84 mean of
yearly, ahead in 3 of 16 years, but flipping between halves (0.56 then 1.08), so
its quietness is a first-half figure. Pooled, the lowlands get 0.95 against the
other low land, 0.92 mean of yearly, ahead in 6 of 16 years, halves 0.88 and
1.00, holding 42,066 counted strokes on 11.5 % of the area, and 1.00 against the
rest of the country; at parity with the other low land they would hold about
44,090 counted strokes. Split by geography the pooled lowland figure flips: west
of 15.8 E the lowlands get 1.09 against that half's other low land and east of it
0.82. Season by season they are level in summer (1.01), quiet in spring (0.80) and
autumn (0.72) and busy in winter on almost no strokes (1.28). The west as a whole
gets 0.79 against the east pooled, 0.89 mean of yearly, ahead in 6 of 16 years,
halves 1.00 and 0.68; split by height it is two figures, the western high ground
0.62 against the eastern high ground and the western low land 0.94 against the
eastern low land. So the busy east is its high ground, the Beskydy above all, in
the second half of the record; the moved outlines and fake controls below, and the
other networks, are the controls for that.

**Compared with chance.** The pooled-ranges outline fits nowhere else inside
Czechia, so it has no moved-outline control; its control is the
elevation-matched fakes below. The Lipno outline fits in 714 other places inside
the country outline; those get a middle figure of 0.94 against the rest of the
country, a 95 % range of 0.66 to 1.50 and a maximum of 2.18, and 271 are as high
as the real Lipno's 0.98 — range and maximum reported separately, and Lipno sits
in the middle of what same-shaped patches do, as a level reservoir should. The
pooled-reservoir outline fits in only 10 other places (middle 0.99, 95 % range
0.92 to 1.03, maximum 1.03) and 9 are as high as the real 0.92. The pooled-lowland
outline fits in 16 other places (middle 0.96, range 0.94 to 0.99, maximum 1.00)
and none is as high as the real lowlands' 1.00 against the rest of the country,
though against the other low land they are 0.95, so that control says the
lowland cells are ordinary country, not busy low land. Same-size random sets of
cells under 750 m drawn as fake high grounds get a middle figure of 0.99 against
the rest, a 95 % range of 0.91 to 1.08 and a maximum of 1.16, and none of the
2,000 is as high as the real high ground's 1.16: same-size sets of lower land do
not reach it. Same-size sets matched band by band on the pooled ranges' elevation
bands, drawn as fake pooled ranges from all the land (the pooled cells hold most
of Czechia's highest cells, so a matched set cannot be drawn from outside them
alone), get a middle figure of 1.09, a range of 1.02 to 1.16 and a maximum of
1.23, and none of the 2,000 is as high as the real 1.29: land of the named
ranges' height elsewhere is only a little busy, and these ranges themselves,
the Beskydy above all, are busier. Same-size elevation-matched sets from the
non-reservoir land drawn as fake pooled reservoirs get a middle figure of 1.01, a
range of 0.93 to 1.11 and a maximum of 1.20, and 1,963 of the 2,000 are as high
as the real pooled reservoirs' 0.92. Same-size sets drawn from the under-400 m
land outside the pooled lowlands as fake lowlands get a middle figure of 1.02
against the remaining low land, a range of 0.96 to 1.08 and a maximum of 1.12,
and 1,976 of the 2,000 are as high as the real pooled lowlands' 0.95.

**Second network.** FLASHMAP ground strokes on quarter-degree cells, 2019-2025,
lat/lon read as south-west cell corners, repeat the test on the same cells and
years (`second.py`); the country is 156 quarter-degree cells there, 153 with
height known, against 985 cells of 0.1 degree here, so every group is far coarser
— 6 high cells, 11 pooled-range cells, 5 pooled-reservoir cells, 19 pooled-lowland
cells, and no Krkonoše or Švihov cell at all — and ranges are given wherever a
claim is settled or only leaning. High cells (mean height at least 750 m) get 0.95
in FLASHMAP (range 0.84-1.07) against WGLC 1.06 (0.95-1.19) all year and 0.96
against 1.07 in summer, quiet in spring in FLASHMAP (0.81) and level in WGLC
(1.02): no high-ground lead in either network at coarser cells, which is
agreement on a null at that size, not the finer grid's lead repeated. The
Jeseníky get 0.99 (0.66-1.25) against WGLC 1.02 on 2 cells and the Šumava 0.80
(0.61-1.04) against 1.00 on 4 cells, level to quiet in both; the Krušné hory get
0.80 (0.55-1.12) against 1.00 on 3 cells, no lead in either; the Beskydy get 1.90
(1.42-2.38) against 2.12 on 2 cells, busy settled in both; and pooled the named
ranges get 1.14 (1.00-1.37) against 1.32 all year and 1.13 against 1.30 in
summer — leaning the same way, with the FLASHMAP range touching 1. Lipno's single
quarter-degree cell gets 0.77 (0.50-1.17) against WGLC 0.85, Orlík's 2 cells 0.80
(0.54-1.12) against 0.75, Nechranice's single cell 0.82 (0.68-1.02) against 0.96
— quieter at coarser cells in both networks, unlike its finer-grid lead — and
Nové Mlýny's single cell 0.74 (0.59-0.91) against 0.78, quiet settled in
FLASHMAP; Švihov has no quarter-degree cell, so its 0.87 rests on this network
alone. Pooled, the reservoirs get 0.78 (0.62-1.00) against WGLC 0.81 all year and
0.77 against 0.80 in summer — leaning quiet, with the FLASHMAP range touching 1.
The Polabí gets 0.91 (0.67-1.26) against WGLC 0.91 and the south Moravian lowland
0.93 (0.74-1.16) against 1.09, pooled lowlands 0.90 (0.77-1.10) against 0.98: no
lowland lead in either network. The west gets 0.61 (0.50-0.83) in FLASHMAP against
WGLC 0.67 (0.52-0.93) on the same cells and years, so the east's lead repeats
settled, in summer too (0.61 against 0.66). The two networks rank the 156
quarter-degree cells alike (rank correlation 0.88) and put the busiest cell in the
same place, in the Beskydy (centre 49.625 N, 18.625 E); the east is busier than
the west in both (FLASHMAP 1.58 against 0.97 strokes per km² a year east and west
of 15.8 E; WGLC 0.45 against 0.30).

**Third network, west only.** The DWD monthly grid (LINET, 0.05 degrees, CC BY 4.0,
the GAPS clue's source) covers 5-15 E, 46-56 N, so for Czechia it holds only the
west — 70 of the 153 quarter-degree cells with height known have their centre west
of 15 E, and the 533 grid cells east of 15 E, holding 58.3 % of the counted
strokes, are outside it, the busy Beskydy among them — and its years cannot be
compared with each other (countries/DE/quality.md). On the same western cells and
years, 2019-2025, it counts 3,376,584 strokes there against WGLC's 73,273 and
FLASHMAP's 224,604 ground strokes, cloud strokes probably included, and it ranks
the western cells less alike (rank correlation 0.61 against WGLC). It agrees on
the western high ground and disagrees on the reservoirs: high cells west of 15 E
get 1.36 (range 1.12-1.64) against WGLC 1.28 on 4 cells, the Šumava 1.43
(1.03-1.99) against 1.20, busier in DWD than in either other network, the Krušné
hory 0.92 (0.64-1.39) against 1.21, no lead in DWD, and the pooled named ranges
in the west 1.15 (0.92-1.44) against 1.33, leaning the same way; but the pooled
reservoirs in the west get 1.38 (1.10-1.70) against WGLC 1.00, reversing their
quietness, and the Polabí in the west 1.13 (0.89-1.40) against 1.11. So the
western high ground's lead and the Beskydy and east leads are the settled
results; the pooled reservoirs' quietness is not settled across networks and
rests on WGLC leaning FLASHMAP, against DWD, and the Šumava is level in WGLC,
leaning quiet in FLASHMAP and busy in DWD. Whether that is LINET hearing cloud
strokes over the western reservoirs and Šumava that WWLLN misses, or WWLLN
under-hearing the west, these grids cannot say; CHMI's own CELDN strokes could.

**What could mislead.**

- **Height and place are tangled.** The busy ground is the Beskydy and the east,
  the quiet ground western Bohemia and the Krkonoše, and the pooled ranges and
  high ground are carried by the east. The elevation-matched fake ranges, the fake
  high grounds, the moved outlines and the east/west and north/south splits are
  the controls for that, and they say the named ranges are busy for their height
  in this network while the highest range is quiet.
- **The reservoir rectangles are shore and water together.** A cell is about 7 by
  11 km, so every reservoir cell holds shore hills or farmland as well as water,
  Nechranice's Krušné hory foothills most of all, and its strokes are divided by
  the whole cell area. The elevation-matched fake reservoirs and the moved Lipno
  outline are the controls; a pure-water test would need finer data than any of
  these grids has.
- **Winter is almost empty.** November to March holds about 0.6 % of the grid's
  strokes, so the winter ratios rest on very few counted strokes and their ranges
  are wide; they are shown, not leaned on. The spring and autumn figures rest on
  more, and the second network repeats their direction where it can.
- **The network changed under the map.** Counted strokes run from 953 in 2011 to
  47,223 in 2014 (quality.md), so pooled figures are carried by the busy years;
  the mean of yearly ratios, the years-above-1 counts and the period halves are
  shown beside every pooled figure for that reason, and where they disagree — the
  west against east pooled 0.79 against mean-of-yearly 0.89 and halves 1.00 and
  0.68, the south Moravian lowland halves 0.56 and 1.08 — the disagreement is
  part of the result.
- **Elevation is a cell mean, and the range boxes are boxes.** A cell of mean
  750 m contains valleys and ridges, and a box edge cuts a range where the map
  does; nothing here can see a single peak, mast or slope. The pooled ranges group
  deliberately excludes high ground outside the five boxes, which is why the
  fake-ranges control matters.

Elevation: Copernicus DEM GLO-90, European Space Agency, free to use with attribution,
https://spacedata.copernicus.eu/collections/copernicus-digital-elevation-model .
`elevation.csv` gives, for each grid cell, the share of sampled points that are land
and the mean, 90th percentile and highest elevation of those points from the DEM;
sampled points above sea level count as land, so the reservoir surfaces count too.
The highest sampled point is 1,472 m; Sněžka, at 1,603 m, falls between samples.
FLASHMAP: https://zenodo.org/records/18925362 . DWD:
https://opendata.dwd.de/climate_environment/CDC/grids_europe/monthly/lightning/ .
