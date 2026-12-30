# Slovakia: does lightning prefer the High and Low Tatras, the big reservoirs, or the Danube and East Slovak plains?

**Answer:** the high ground and the east; the Danube plain is the quietest ground
in the country, and the reservoirs as a group show no lead. The pooled high
ground (mean elevation at least 900 m, 40 cells) gets 1.38 times the lower land
pooled (range 1.26-1.53), 1.49 as a mean of yearly ratios, ahead in 15 of 16
years, stronger west of 19.7 E (1.59) than east of it (1.14), and FLASHMAP
repeats it settled on coarser cells (1.31, range 1.09-1.54, on 5 quarter-degree
cells against WGLC 1.31 on the same cells and years). The bands rise then ease:
900-1,200 m cells get 1.76 times the under-400 m land, 650-900 m 1.59, the 11
cells at least 1,200 m 1.57 and 400-650 m 1.42. The Tatras pooled get 1.32 times
the rest (1.17-1.49), ahead in 15 of 16 years, and FLASHMAP repeats that settled
too (1.31, range 1.09-1.54, on 5 cells against 25 here and WGLC 1.31) — but
elevation-matched fake Tatras do a little better (middle 1.37), so the Tatras
are busy for their height, not busier than other Slovak land of the same
height: the Low Tatras get 1.78 times the low land and FLASHMAP repeats that
settled (1.62, range 1.29-1.94, on 3 cells against WGLC 1.63), while the higher
High Tatras get 1.48 here and only lean the same way there (1.28, range
0.97-1.65 spanning 1, on 2 cells against WGLC 1.30). The big reservoirs pooled
get 0.90 times the rest (0.82-1.00 touching 1), west 0.96 and east 0.85, and
FLASHMAP shows no lead in either network at coarser cells (0.96, range
0.88-1.05 spanning 1, on 8 cells against WGLC 0.94), so no reservoir lead is
settled and a small quietness is only leaning; separately Gabčíkovo is quiet
(0.55, and FLASHMAP repeats that settled at 0.64, range 0.50-0.82, on 1 cell),
Liptovská Mara 0.90 here and quiet settled at coarser cells in both networks
(FLASHMAP 0.84, range 0.75-0.96, on 2 cells against WGLC 0.74), Oravská
priehrada 1.18 and Domaša 1.14 leaning busy with ranges spanning 1, and
Zemplínska šírava level at 0.97. The pooled plains get 0.74 against the other
low land (0.66-0.81) and FLASHMAP repeats the quietness settled (0.83, range
0.70-0.95, on 17 cells against WGLC 0.72) — but that is the Danube plain
carrying the East Slovak plain, which is the geography qualifier the headline
needs: the Danube plain gets 0.68 (FLASHMAP 0.78, range 0.63-0.92, settled) and
the East Slovak plain 1.00, level here and leaning busy there (1.06, range
0.99-1.13). The west as a whole gets 0.71 times the east pooled (0.63-0.82),
0.81 mean of yearly, and FLASHMAP repeats the east's lead settled (west 0.73,
range 0.65-0.80, against WGLC 0.65 on the same cells and years) — and that east
lead is a low-land figure, not a high-ground one (0.98 within the high land,
0.61 within the low land), holding in both period halves (0.77 and 0.66).

**Method:** the 581 cells of the grid are grouped by their mean elevation
(`elevation.csv`, from the Copernicus DEM; see below), each band shown separately
so a pooled "mountains" figure cannot hide where an effect lives. Slovakia is a
high country — Gerlachovský štít is 2,655 m and 11 cells average at least
1,200 m — so the bands are Slovakia's own: at least 1,200 m, 900-1,200, 650-900
and 400-650 m against the under-400 m land, pooled at least 900 m against under
900 m. The High Tatras (Vysoké Tatry, cells centred 49.05-49.35 N, 19.75-20.45 E,
mean elevation at least 900 m, 10 cells) and the Low Tatras (Nízke Tatry,
48.85-49.0 N, 19.25-20.35 E, at least 900 m, 15 cells) are tested separately and
pooled. The big reservoirs are tested by rectangles fixed in advance following
each reservoir, shore and water cells together, as the big lakes are tested in
North Macedonia, Albania, Armenia and Tanzania: Oravská priehrada (49.35-49.55 N,
19.35-19.75 E, 9 cells), Liptovská Mara (49.0-49.2 N, 19.3-19.7 E, 8 cells),
Gabčíkovo (47.85-48.05 N, 17.25-17.8 E, 12 cells), Zemplínska šírava
(48.75-48.95 N, 21.8-22.15 E, 12 cells) and Domaša (49.0-49.2 N, 21.6-21.85 E,
6 cells), separately and pooled. The Danube plain (Podunajská nížina, mean
elevation under 250 m, centres 47.7-48.4 N, 16.9-18.4 E, 71 cells) and the East
Slovak plain (Východoslovenská nížina, under 250 m, 48.3-48.8 N, 21.5-22.65 E,
24 cells) are tested separately, pooled, against each other and against the
other under-400 m land. The west of the country (centres west of 19.7 E, 343
cells) is tested against the east, all heights together and within the high and
low land separately. All boxes, the 900 m and 250 m thresholds and the 19.7 E
split were fixed in advance from the map of the ranges, reservoirs and plains,
before any figures were looked at; the two Tatra boxes do not overlap, the five
reservoir rectangles do not overlap and the two plains do not overlap. The
Liptovská Mara rectangle touches the Low Tatras box on the map, but the
reservoir cells are low and the range cells at least 900 m, so no cell is in
both groups; the Gabčíkovo cells sit inside the Danube plain box, which is a
different grouping. Slovakia is landlocked, so there is no coast or land-sea
test here. Each comparison is pooled and as a mean of yearly ratios, because
grouping can flip a result. No two elevation bands overlap, so no stroke is
counted twice within any grouping. The ranges (95 %) come from resampling whole
years, and separately whole months, 2,000 times. Strokes arrive in storms, so
single strokes are not independent; with monthly data the year and the month are
the clusters that can be resampled. That is the monthly-data adaptation of
resampling whole storm days, and both ranges are shown. The data is a count per
month and cell of about 9 km, so masts cannot be tested; the minimum feature
these cells can show is a mountain range, a large reservoir or a plain.
`test.py` does all of it. The numbers per km² are about three times too low
(quality.md); the ratios do not depend on that.

| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |
|---|---|---|---|---|---|---|---|
| At least 1,200 m | 11 | 0.75 | 281 | 0.48 | 1.57 | 1.29-1.93 | 1.33-1.84 |
| 900 to 1,200 m | 29 | 0.84 | 281 | 0.48 | 1.76 | 1.53-2.10 | 1.55-2.02 |
| 650 to 900 m | 122 | 0.76 | 281 | 0.48 | 1.59 | 1.37-1.89 | 1.40-1.81 |
| 400 to 650 m | 138 | 0.68 | 281 | 0.48 | 1.42 | 1.30-1.58 | 1.30-1.56 |
| **At least 900 m, pooled, against under 900 m** | 40 | 0.81 | 541 | 0.59 | 1.38 | 1.26-1.53 | 1.26-1.50 |
| At least 900 m, June to August | 40 | 0.65 | 541 | 0.46 | 1.40 | 1.27-1.57 | 1.28-1.54 |
| At least 900 m, September to November | 40 | 0.04 | 541 | 0.03 | 1.29 | 0.85-1.84 | 0.84-1.77 |
| At least 900 m, December to February | 40 | 0.00 | 541 | 0.00 | 10.87 | 2.03-21.45 | 1.85-20.76 |
| At least 900 m, March to May | 40 | 0.12 | 541 | 0.10 | 1.29 | 1.01-1.58 | 1.02-1.53 |
| High Tatras (at least 900 m in its box) against the under-400 m land | 10 | 0.70 | 281 | 0.48 | 1.48 | 1.21-1.83 | 1.22-1.77 |
| Low Tatras (at least 900 m in its box) against the under-400 m land | 15 | 0.84 | 281 | 0.48 | 1.78 | 1.50-2.16 | 1.54-2.07 |
| **Tatras pooled, against under 900 m** | 25 | 0.79 | 541 | 0.59 | 1.34 | 1.19-1.51 | 1.20-1.48 |
| Tatras pooled, against the rest of the country | 25 | 0.79 | 556 | 0.60 | 1.32 | 1.17-1.49 | 1.19-1.46 |
| Tatras pooled, June to August | 25 | 0.63 | 556 | 0.47 | 1.34 | 1.18-1.51 | 1.18-1.50 |
| Tatras pooled, September to November | 25 | 0.04 | 556 | 0.03 | 1.39 | 0.81-2.01 | 0.84-1.97 |
| Tatras pooled, December to February | 25 | 0.00 | 556 | 0.00 | 3.97 | 0.00-7.16 | 0.00-6.19 |
| Tatras pooled, March to May | 25 | 0.12 | 556 | 0.10 | 1.21 | 0.86-1.55 | 0.87-1.53 |
| Tatras pooled against the pooled plains | 25 | 0.79 | 95 | 0.38 | 2.05 | 1.66-2.62 | 1.66-2.53 |
| Oravska priehrada reservoir cells against the rest of the country | 9 | 0.71 | 572 | 0.60 | 1.18 | 0.93-1.44 | 0.96-1.43 |
| Liptovska Mara reservoir cells against the rest of the country | 8 | 0.54 | 573 | 0.61 | 0.90 | 0.73-1.11 | 0.75-1.07 |
| Gabcikovo reservoir cells against the rest of the country | 12 | 0.34 | 569 | 0.61 | 0.55 | 0.41-0.69 | 0.41-0.71 |
| Zemplinska sirava reservoir cells against the rest of the country | 12 | 0.59 | 569 | 0.60 | 0.97 | 0.76-1.19 | 0.77-1.19 |
| Domasa reservoir cells against the rest of the country | 6 | 0.69 | 575 | 0.60 | 1.14 | 0.90-1.39 | 0.87-1.47 |
| **Pooled big reservoirs against the rest of the country** | 47 | 0.55 | 534 | 0.61 | 0.90 | 0.82-1.00 | 0.81-1.00 |
| Pooled big reservoirs against the rest, June to August | 47 | 0.43 | 534 | 0.48 | 0.89 | 0.78-0.99 | 0.78-1.01 |
| Pooled big reservoirs against the rest, September to November | 47 | 0.03 | 534 | 0.03 | 1.00 | 0.71-1.30 | 0.65-1.43 |
| Pooled big reservoirs against the rest, December to February | 47 | 0.00 | 534 | 0.00 | 0.69 | 0.00-2.09 | 0.08-3.19 |
| Pooled big reservoirs against the rest, March to May | 47 | 0.09 | 534 | 0.10 | 0.93 | 0.69-1.21 | 0.70-1.21 |
| Danube plain against the other under-400 m land | 71 | 0.35 | 210 | 0.52 | 0.68 | 0.55-0.83 | 0.55-0.83 |
| East Slovak plain against the other under-400 m land | 24 | 0.48 | 257 | 0.48 | 1.00 | 0.76-1.30 | 0.79-1.24 |
| **Pooled plains against the other under-400 m land** | 95 | 0.38 | 186 | 0.52 | 0.74 | 0.66-0.81 | 0.64-0.83 |
| Pooled plains against the rest of the country | 95 | 0.38 | 486 | 0.65 | 0.59 | 0.51-0.68 | 0.50-0.68 |
| Danube plain against the East Slovak plain | 71 | 0.35 | 24 | 0.48 | 0.74 | 0.50-1.11 | 0.53-1.02 |
| Pooled plains against the other low land, June to August | 95 | 0.29 | 186 | 0.41 | 0.71 | 0.63-0.79 | 0.60-0.82 |
| Pooled plains against the other low land, September to November | 95 | 0.03 | 186 | 0.03 | 0.87 | 0.51-1.39 | 0.55-1.42 |
| Pooled plains against the other low land, December to February | 95 | 0.00 | 186 | 0.00 | 3.56 | 0.90-16.54 | 0.79-16.24 |
| Pooled plains against the other low land, March to May | 95 | 0.07 | 186 | 0.08 | 0.80 | 0.59-1.07 | 0.58-1.05 |
| **West of 19.7 E against the east** | 343 | 0.52 | 238 | 0.73 | 0.71 | 0.63-0.82 | 0.61-0.84 |
| West against east, high land only (at least 900 m) | 16 | 0.80 | 24 | 0.82 | 0.98 | 0.84-1.13 | 0.83-1.16 |
| West against east, low land only (under 400 m) | 181 | 0.39 | 100 | 0.64 | 0.61 | 0.48-0.76 | 0.49-0.76 |
| West against east, June to August | 343 | 0.40 | 238 | 0.58 | 0.69 | 0.59-0.83 | 0.57-0.83 |
| West against east, September to November | 343 | 0.02 | 238 | 0.05 | 0.49 | 0.28-0.88 | 0.26-1.04 |
| West against east, December to February | 343 | 0.00 | 238 | 0.00 | 3.62 | 2.21-22.61 | 2.33-28.12 |
| West against east, March to May | 343 | 0.10 | 238 | 0.10 | 0.96 | 0.70-1.32 | 0.70-1.35 |

The high ground leads, in summer above all, and the highest cells are not the
busiest. Pooled at least 900 m is 1.38, 1.49 as a mean of yearly ratios, ahead
in 15 of 16 years, in both period halves (1.50 in 2010-2017, 1.29 in
2018-2025), holding 42,254 counted strokes on 6.8 % of the area; within the
west of 19.7 E it is 1.59 and within the east 1.14, each against that half's
lower land, and north of 48.7 N 1.18 on 38 cells against 2.18 south of it on
only 2 cells, so the southern figure rests on almost no ground. Season by
season the pooled high ground leads in summer (1.40), when almost all of
Slovakia's lightning falls, and in spring (1.29) and autumn (1.29, range
spanning 1), and its winter figure (10.87) rests on almost no strokes. That is
above Hungary's high ground at 1.25 across the southern border and Czechia's
1.16 across the western border, and close to Austria's 1.42 in hours with
lightning (1.58 in summer, 0.80 in April-May, countries/AT); Poland across the
northern border is lit from a world grid and Finland's strokes, tested for
masts rather than height, so there is no Polish height figure to set beside
this. At parity with the lower land the high cells would hold about 30,597
counted strokes, at Hungary's high-ground ratio of 1.25 times the lower land
about 38,246, at Austria's 1.42 about 43,447 and at Czechia's 1.16 about
35,492, against the 42,254 counted, so an Austrian-sized lead is what this
network sees and a Czech-sized one is smaller than it sees; the second network
repeats the lead settled at coarser cells (below). The map shows the same
thing: the brightest ground is the centre and east, the busiest single cell is
at 48.6 N, 19.4 E (1.17 strokes per km² a year, mean elevation 1,016 m, in the
central ranges south of the Low Tatras), and the darkest ground is the Danube
plain in the south-west, the quietest cell at 47.9 N, 17.4 E (0.25 per km² a
year, mean elevation 121 m, by Gabčíkovo).

The two Tatras are not one effect either, and the lower range is the busier.
The Low Tatras get 1.78 pooled, 2.31 mean of yearly, ahead in 15 of 16 years,
both halves 2.14 and 1.54. The High Tatras get 1.48 pooled, 1.80 mean of
yearly, ahead in 12 of 16 years, halves 1.65 and 1.36 — busy, though they hold
the country's highest ground, and less busy than the Low Tatras in both halves.
Pooled, the Tatras are 1.32 against the rest, 1.42 mean of yearly, ahead in 15
of 16 years, both halves 1.38 and 1.27, busy in summer (1.34) and autumn (1.39,
range spanning 1), level to busy in spring (1.21, range spanning 1) and busy
in winter on very few strokes (3.97, wide range), and 2.05 against the pooled
plains. West of 19.7 E the pooled Tatras get 1.60 against that half's rest on
6 cells and east of it 1.07 on 19 cells, so the pooled figure is the western,
Low Tatra end carrying the eastern, High Tatra end — the same west-east split
as the high ground as a whole. SHMÚ's own LINET analysis found the highest
stroke counts in the mountainous centre and east and the lowest in the Danube
lowland in the west, which is the shape both networks here draw; whether the
Low Tatras really outdraw the High Tatras in single strokes, these grids
cannot say at this cell size.

The reservoirs split, and the pooled figure should not be read without that
split. Gabčíkovo's 12 cells get 0.55 pooled and mean of yearly, ahead in only
2 of 16 years, quieter in the first half than the second (0.44 then 0.64), and
sitting in the quiet Danube plain, so that quietness is a place figure before
it is a reservoir figure. Liptovská Mara's 8 cells get 0.90 pooled, 0.94 mean
of yearly, ahead in 5 of 16 years, flipping between halves (1.13 then 0.71),
so its quietness is a second-half figure on this grid, though both networks
find it quiet at coarser cells in 2019-2025. Zemplínska šírava gets 0.97
pooled, 0.91 mean of yearly, ahead in 8 of 16 years — level. Oravská priehrada
gets 1.18 pooled, 1.15 mean of yearly, ahead in 8 of 16 years, halves 1.16 and
1.19, and Domaša 1.14 pooled, 1.18 mean of yearly, ahead in 9 of 16 years,
halves 1.10 and 1.17 — both leaning busy, neither settled. Pooled, the five
reservoirs get 0.90, 0.89 mean of yearly, ahead in 4 of 16 years, halves 0.89
and 0.91, holding 33,749 counted strokes on 8.1 % of the area; west of 19.7 E
the pooled reservoirs get 0.96 against that half's rest and east of it 0.85, so
the pooled quietness is a little stronger in the east, where Zemplínska šírava
and Domaša sit, than in the west. Season by season the pooled reservoirs are
quiet in summer (0.89), level in autumn (1.00) and spring (0.93) and quiet in
winter on almost no strokes (0.69). At parity with the rest the pooled
reservoir cells would hold about 37,302 counted strokes, at North Macedonia's
pooled-lakes ratio of 0.59 times the rest about 22,008 and at Hungary's Lake
Balaton ratio of 0.93 about 34,691, against the 33,749 counted, so a
Macedonian-style quiet lake is ruled out for the pooled Slovak reservoirs in
this network and a Balaton-style near-level one is what it sees. A reservoir
that drew storms the way the busy African lakes of countries/TZ do would not
look like this either.

The plains split by geography, and the pooled figure is the Danube plain's.
The Danube plain's 71 cells get 0.68 against the other under-400 m land pooled,
0.65 mean of yearly, ahead in 2 of 16 years, halves 0.68 and 0.69 — quiet in
every cut, and the quietest large ground in the country. The East Slovak
plain's 24 cells get 1.00 pooled, 1.03 mean of yearly, ahead in 8 of 16 years,
halves 0.99 and 1.01 — level. Against each other the Danube plain gets 0.74
(range 0.50-1.11 spanning 1 on this grid; FLASHMAP repeats the split settled
at coarser cells, below). Pooled, the plains get 0.74 against the other low
land, 0.71 mean of yearly, ahead in 2 of 16 years, halves 0.73 and 0.74,
holding 48,111 counted strokes on 16.5 % of the area, and 0.59 against the rest
of the country; at parity with the other low land they would hold about 65,380
counted strokes. Split by geography the pooled figure is two figures: west of
19.7 E the plains (the Danube plain) get 0.87 against that half's other low
land and east of it the East Slovak plain gets 0.69 against the east's other
low land, which is busier low land to begin with. Season by season the pooled
plains are quiet in summer (0.71), spring (0.80, range spanning 1) and autumn
(0.87, range spanning 1) and busy in winter on almost no strokes (3.56). The
west as a whole gets 0.71 against the east pooled, 0.81 mean of yearly, ahead
in 2 of 16 years, halves 0.77 and 0.66; split by height it is two figures, the
western high ground level with the eastern high ground (0.98) and the western
low land quiet against the eastern low land (0.61), and split by season it is
a summer and autumn figure (0.69 and 0.49) that is level in spring (0.96). So
the busy east is its low and middle ground, not its peaks, and the quiet west
is the Danube plain above all; the moved outlines and fake controls below, and
the second network, are the controls for that.

**Compared with chance.** The pooled-Tatras outline fits in 237 other places
inside the country outline; those get a middle figure of 1.12 against the rest
of the country, a 95 % range of 0.61 to 1.47 and a maximum of 1.53, and 56 are
as high as the real Tatras' 1.32 — range and maximum reported separately, so
same-shaped patches elsewhere can reach the Tatras' figure, because Slovakia's
busy ground is broad. The Liptovská Mara outline fits in 452 other places
(middle 1.04, 95 % range 0.54 to 1.60, maximum 1.71) and 289 are as high as the
real 0.90, as a near-level reservoir should. The pooled-reservoir outline fits
nowhere else inside Slovakia, so it has no moved-outline control; its control
is the elevation-matched fakes below. The pooled-plain outline fits in only 5
other places (middle 0.67, range 0.63 to 0.72, maximum 0.72) and all 5 are as
high as the real plains' 0.59 against the rest of the country, so no
same-shaped patch is as quiet. Same-size random sets of cells under 900 m drawn
as fake high grounds get a middle figure of 0.97 against the rest, a 95 % range
of 0.87 to 1.08 and a maximum of 1.20, and none of the 2,000 is as high as the
real high ground's 1.38: same-size sets of lower land do not reach it.
Same-size sets matched band by band on the pooled Tatras' elevation bands,
drawn as fake pooled Tatras from all the land (the pooled cells hold most of
Slovakia's highest cells, so a matched set cannot be drawn from outside them
alone), get a middle figure of 1.37, a range of 1.30 to 1.43 and a maximum of
1.47, and 1,829 of the 2,000 are as high as the real 1.32: land of the Tatras'
height elsewhere in Slovakia is as busy or busier, so the Tatras' lead is a
height lead, not a Tatras lead. Same-size elevation-matched sets from the
non-reservoir land drawn as fake pooled reservoirs get a middle figure of 0.98,
a range of 0.91 to 1.06 and a maximum of 1.10, and 1,973 of the 2,000 are as
high as the real pooled reservoirs' 0.90. Same-size sets drawn from the
under-400 m land outside the pooled plains as fake plains get a middle figure
of 1.16 against the remaining low land, a range of 1.08 to 1.24 and a maximum
of 1.29, and all 2,000 are as high as the real pooled plains' 0.74: no
same-size set of other low land is anywhere near as quiet.

**Second network.** FLASHMAP ground strokes on quarter-degree cells, 2019-2025,
lat/lon read as south-west cell corners, repeat the test on the same cells and
years (`second.py`); the country is 97 quarter-degree cells there, 95 with
height known, against 581 cells of 0.1 degree here, so every group is far
coarser — 5 high cells, 5 pooled-Tatra cells, 8 pooled-reservoir cells, 17
pooled-plain cells — and ranges are given wherever a claim is settled or only
leaning. There is no third network here: the DWD monthly lightning grid used as
a third network in Czechia covers 5-15 E, and Slovakia at about 16.8-22.6 E
lies wholly east of its edge, with no Slovak cells in it at all. High cells
(mean height at least 900 m) get 1.31 in FLASHMAP (range 1.09-1.54) against
WGLC 1.31 (1.09-1.54) all year and 1.36 against 1.37 in summer, level in spring
in both (0.96 against 0.91) and autumn (0.93 against 1.12, ranges spanning 1):
the high-ground lead repeats settled at coarser cells. The Low Tatras get 1.62
(1.29-1.94) against WGLC 1.63 on 3 cells, busy settled in both, and the High
Tatras 1.28 (0.97-1.65) against 1.30 on 2 cells, leaning the same way with the
range spanning 1; pooled the Tatras get 1.31 (1.09-1.54) against 1.31 all year
and 1.36 against 1.37 in summer, settled. Gabčíkovo's single quarter-degree
cell gets 0.64 (0.50-0.82) against WGLC 0.56, quiet settled in both, and
Liptovská Mara's 2 cells 0.84 (0.75-0.96) against 0.74, quiet settled in both;
Oravská priehrada's 2 cells get 1.11 (0.74-1.57) against 1.14 and Domaša's
single cell 1.05 (0.67-1.40) against 1.07, leaning busy in both, and
Zemplínska šírava's 2 cells 1.04 (0.91-1.14) against 1.08, level in both.
Pooled, the reservoirs get 0.96 (0.88-1.05) against WGLC 0.94 all year and 0.98
against 0.96 in summer — no lead in either network at that size, and the finer
grid's small quietness only leaning. The Danube plain gets 0.78 (0.63-0.92)
against WGLC 0.67 and the East Slovak plain 1.06 (0.99-1.13) against 1.02,
pooled plains 0.83 (0.70-0.95) against 0.72: the pooled quietness repeats
settled, and so does the split, the Danube plain against the East Slovak plain
0.78 (0.65-0.89) against WGLC 0.72 at coarser cells, where the finer grid's
range spans 1. The west gets 0.73 (0.65-0.80) in FLASHMAP against WGLC 0.65
(0.59-0.73) on the same cells and years, so the east's lead repeats settled, in
summer too (0.71 against 0.63) and level in spring in both (0.98 against 1.09).
The two networks rank the 97 quarter-degree cells alike (rank correlation 0.95)
and put their busiest cells next to each other in the east (FLASHMAP centre
48.875 N, 21.125 E; WGLC 48.875 N, 20.875 E); the east is busier than the west
in both (FLASHMAP 2.42 against 1.76 strokes per km² a year east and west of
19.7 E; WGLC 0.85 against 0.56). So the high-ground, Low Tatra, pooled-Tatra,
Danube-plain, pooled-plain and east leads, and Gabčíkovo's and Liptovská
Mara's quietness, are the settled results; the High Tatras' lead, Oravská
priehrada's and Domaša's busy lean and the pooled reservoirs' small quietness
are only leaning, and the East Slovak plain is level to leaning busy in both
networks. Whether the Low Tatras really outdraw the High Tatras, or the
reservoirs draw or repel storms at their shores, these grids cannot say;
SHMÚ's own LINET or CELDN strokes could, if they are ever published openly.

**What could mislead.**

- **Height and place are tangled.** The busy ground is the centre and east and
  the quiet ground the Danube plain, and the pooled Tatras and high ground are
  carried by their western, Low Tatra end. The elevation-matched fake Tatras,
  the fake high grounds, the moved outlines and the east/west and north/south
  splits are the controls for that, and they say the high ground is busy for
  its height in both networks while the Tatras themselves are no busier than
  other Slovak land of the same height.
- **The reservoir rectangles are shore and water together.** A cell is about 7 by
  11 km, so every reservoir cell holds shore hills or farmland as well as water,
  Gabčíkovo's Danube-plain cells most plainly, and its strokes are divided by
  the whole cell area. The elevation-matched fake reservoirs and the moved
  Liptovská Mara outline are the controls; a pure-water test would need finer
  data than any of these grids has.
- **Winter is almost empty.** November to March holds about 0.4 % of the grid's
  strokes, so the winter ratios rest on very few counted strokes and their ranges
  are wide; they are shown, not leaned on. The spring and autumn figures rest on
  more, and the second network repeats their direction where it can.
- **The network changed under the map.** Counted strokes run from 6,544 in 2011
  to 44,609 in 2014 (quality.md), so pooled figures are carried by the busy years;
  the mean of yearly ratios, the years-above-1 counts and the period halves are
  shown beside every pooled figure for that reason, and where they disagree — the
  west against east pooled 0.71 against mean-of-yearly 0.81, Liptovská Mara's
  halves 1.13 and 0.71 — the disagreement is part of the result.
- **Elevation is a cell mean, and the range boxes are boxes.** A cell of mean
  900 m contains valleys and ridges, and a box edge cuts a range where the map
  does; nothing here can see a single peak, mast or slope. The pooled Tatras
  group deliberately excludes high ground outside the two boxes, which is why
  the fake-Tatras control matters.

Elevation: Copernicus DEM GLO-90, European Space Agency, free to use with attribution,
https://spacedata.copernicus.eu/collections/copernicus-digital-elevation-model .
`elevation.csv` gives, for each grid cell, the share of sampled points that are land
and the mean, 90th percentile and highest elevation of those points from the DEM;
sampled points above sea level count as land, so the reservoir surfaces count too.
The highest sampled point is 2,498 m; Gerlachovský štít, at 2,655 m, falls between samples.
FLASHMAP: https://zenodo.org/records/18925362 .
