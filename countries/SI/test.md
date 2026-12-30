# Slovenia: does lightning prefer the Julian Alps, Karawanks and Kamnik-Savinja Alps, the Adriatic coast, or lakes Bled, Bohinj and Cerknica?

**Answer:** the west and the coast, in autumn above all; the north-east plain is
the quietest ground in the country, and the high ground's lead is not settled.
The west of 14.8 E gets 1.52 times the east pooled (range 1.32-1.78), 1.78 as a
mean of yearly ratios, ahead in 15 of 16 years, in both period halves (1.60 and
1.48), and FLASHMAP repeats it settled on coarser cells (1.36, range 1.09-1.68,
on 17 quarter-degree cells against WGLC 1.53 on the same cells and years) — and
that west lead is a low-land and autumn figure above all (1.90 within the low
land, 1.21 within the high land; 2.93 in September to November, 1.41 in summer,
1.32 in spring). The 4 Adriatic coast cells get 1.68 times the inland pooled
(1.41-1.96), ahead in 16 of 16 years, and FLASHMAP repeats that settled on its
single quarter-degree coast cell (1.73, range 1.27-2.16, against WGLC 1.91) —
but the lead is seasonal, 4.14 in autumn and 2.43 in winter against 1.43 in
summer and 1.20 in spring, and against the southern inland alone it is 1.44,
which is the geography qualifier the headline needs; in 3 paired land-sea cells
the land gets 1.01 times the sea beside it, inside the label-swap chance range,
so the storms live over sea and coast alike and fade inland, as in Croatia. The
Pannonian plain in the north-east gets 0.57 against the other low land
(0.45-0.69), ahead in only 2 of 16 years, and FLASHMAP repeats the quietness
settled (0.58, range 0.48-0.76, on 2 cells against WGLC 0.51). The pooled high
ground (mean elevation at least 900 m, 34 cells) gets only 1.10 against the
lower land (0.99-1.22 spanning 1), ahead in 9 of 16 years, and at coarser cells
neither network shows a lead (FLASHMAP 0.87, range 0.74-1.04, on 4 cells against
WGLC 0.95; the DWD grid in the north-west finds the high cells quiet there,
0.73), so a high-ground lead is not settled — the elevation bands all sit about
1.22-1.27 against the under-400 m land because that low land holds the quiet
north-east plain, while within the west the high cells get 0.90 against the
west's lower land and within the east 1.16 on only 5 cells. The named ranges
pooled get 1.06 against the rest (0.95-1.18 spanning 1) and no lead at coarser
cells in either network (FLASHMAP 0.93, range 0.76-1.13, on 3 cells against
WGLC 1.00; DWD 0.83 in the north-west), so that too is not settled, and
elevation-matched fake ranges do a little better (middle 1.10): the Julian Alps
get 1.31 against the low land and only lean the same way in FLASHMAP (1.17,
range 0.90-1.52 spanning 1, on 2 cells), the Karawanks 1.07 and the
Kamnik-Savinja Alps 1.14, neither of which the coarser cells can repeat
(Karawanks no quarter-degree cells at all, Kamnik-Savinja one cell at 0.88).
The three big lakes pooled get 0.98 against the rest (0.88-1.08), level, and
the one lake the coarser cells can see, Bled, is quiet settled in both networks
(FLASHMAP 0.74, range 0.63-0.82, on 1 cell against WGLC 0.81; DWD 0.58) while
Bohinj (0.97) and Cerknica (1.13) have no quarter-degree cells, so no lake lead
is settled and Bled's quietness is a place figure before it is a lake figure.

**Method:** the 233 cells of the grid are grouped by their mean elevation
(`elevation.csv`, from the Copernicus DEM; see below), each band shown separately
so a pooled "mountains" figure cannot hide where an effect lives. Slovenia is a
high country — Triglav is 2,864 m and 14 cells average at least 1,200 m — so the
bands are Slovenia's own: at least 1,200 m, 900-1,200, 650-900 and 400-650 m
against the under-400 m land, pooled at least 900 m against under 900 m. The
Julian Alps (Julijske Alpe, cells centred 46.1-46.45 N, 13.4-14.0 E, mean
elevation at least 900 m, 13 cells), the Karawanks (Karavanke, 46.4-46.6 N,
14.0-15.1 E, at least 900 m, 6 cells) and the Kamnik-Savinja Alps
(Kamniško-Savinjske Alpe, 46.15-46.4 N, 14.4-15.1 E, at least 900 m, 4 cells)
are tested separately and pooled. Coast cells (4) are land cells with a sea cell
among their four neighbours, sea being cells inside no country outline in the
repo border file and connected to the edge of the box, so a sliver between
simplified border rings inland does not make a coast; they are compared with the
inland, and land against sea is paired, each coast cell with the sea cell two
cells south-west where that cell is sea and no sea cell used twice, chance being
swapping the land and sea labels inside the pairs, as in Croatia. The three big
lakes are tested by rectangles fixed in advance following each lake, shore and
water cells together, as the big lakes are tested in North Macedonia, Albania,
Armenia and Tanzania: Lake Bled (Blejsko jezero, 46.3-46.45 N, 14.0-14.2 E,
4 cells), Lake Bohinj (Bohinjsko jezero, 46.25-46.35 N, 13.8-14.0 E, 4 cells)
and Lake Cerknica (Cerkniško jezero, 45.7-45.85 N, 14.3-14.5 E, 4 cells),
separately and pooled. The Pannonian plain (Pomurje and Prekmurje, mean
elevation under 250 m, centres 46.5-46.9 N, 15.9-16.65 E, 10 cells) is tested
against the other under-400 m land and against the rest of the country. The west
of the country (centres west of 14.8 E, 115 cells) is tested against the east,
all heights together and within the high and low land separately. All boxes, the
900 m and 250 m thresholds and the 14.8 E split were fixed in advance from the
map of the ranges, coast, lakes and plain, before any figures were looked at;
the three range boxes do not overlap and the three lake rectangles do not
overlap. The Bled and Bohinj rectangles touch the range boxes on the map, but
the lake cells are low and the range cells at least 900 m, so no cell is in both
groups. Each comparison is pooled and as a mean of yearly ratios, because
grouping can flip a result. No two elevation bands overlap, so no stroke is
counted twice within any grouping. The ranges (95 %) come from resampling whole
years, and separately whole months, 2,000 times. Strokes arrive in storms, so
single strokes are not independent; with monthly data the year and the month are
the clusters that can be resampled. That is the monthly-data adaptation of
resampling whole storm days, and both ranges are shown. The data is a count per
month and cell of about 9 km, so masts cannot be tested; the minimum feature
these cells can show is a mountain range, a coastline, a large lake or a plain.
`test.py` does all of it. The numbers per km² are about two fold too low
(quality.md); the ratios do not depend on that.

| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |
|---|---|---|---|---|---|---|---|
| At least 1,200 m | 14 | 1.29 | 86 | 1.02 | 1.27 | 1.09-1.45 | 1.11-1.46 |
| 900 to 1,200 m | 20 | 1.26 | 86 | 1.02 | 1.24 | 1.10-1.39 | 1.10-1.38 |
| 650 to 900 m | 41 | 1.29 | 86 | 1.02 | 1.27 | 1.16-1.39 | 1.17-1.38 |
| 400 to 650 m | 72 | 1.24 | 86 | 1.02 | 1.22 | 1.17-1.29 | 1.16-1.29 |
| **At least 900 m, pooled, against under 900 m** | 34 | 1.27 | 199 | 1.16 | 1.10 | 0.99-1.22 | 1.00-1.21 |
| At least 900 m, June to August | 34 | 0.90 | 199 | 0.84 | 1.07 | 0.92-1.20 | 0.94-1.20 |
| At least 900 m, September to November | 34 | 0.14 | 199 | 0.12 | 1.24 | 1.02-1.48 | 1.02-1.48 |
| At least 900 m, December to February | 34 | 0.04 | 199 | 0.01 | 3.08 | 1.54-5.60 | 1.68-5.27 |
| At least 900 m, March to May | 34 | 0.19 | 199 | 0.18 | 1.03 | 0.83-1.18 | 0.79-1.26 |
| Julian Alps (at least 900 m in its box) against the under-400 m land | 13 | 1.33 | 86 | 1.02 | 1.31 | 1.07-1.54 | 1.10-1.54 |
| Karawanks (at least 900 m in its box) against the under-400 m land | 6 | 1.09 | 86 | 1.02 | 1.07 | 0.96-1.17 | 0.87-1.27 |
| Kamnik-Savinja Alps (at least 900 m in its box) against the under-400 m land | 4 | 1.16 | 86 | 1.02 | 1.14 | 1.01-1.28 | 0.93-1.37 |
| **Named ranges pooled, against under 900 m** | 23 | 1.24 | 199 | 1.16 | 1.07 | 0.95-1.19 | 0.94-1.20 |
| Named ranges pooled, against the rest of the country | 23 | 1.24 | 210 | 1.17 | 1.06 | 0.95-1.18 | 0.94-1.19 |
| Named ranges pooled, June to August | 23 | 0.89 | 210 | 0.85 | 1.05 | 0.87-1.22 | 0.90-1.21 |
| Named ranges pooled, September to November | 23 | 0.13 | 210 | 0.12 | 1.06 | 0.76-1.39 | 0.78-1.33 |
| Named ranges pooled, December to February | 23 | 0.04 | 210 | 0.02 | 2.57 | 1.47-3.74 | 1.14-5.23 |
| Named ranges pooled, March to May | 23 | 0.18 | 210 | 0.18 | 1.00 | 0.75-1.17 | 0.70-1.33 |
| Named ranges pooled against the Pannonian plain | 23 | 1.24 | 10 | 0.61 | 2.04 | 1.64-2.55 | 1.61-2.61 |
| **Adriatic coast cells against the inland** | 4 | 1.94 | 229 | 1.16 | 1.68 | 1.41-1.96 | 1.34-2.11 |
| Coast against the inland, June to August | 4 | 1.21 | 229 | 0.84 | 1.43 | 1.04-1.80 | 1.06-1.93 |
| Coast against the inland, September to November | 4 | 0.47 | 229 | 0.11 | 4.14 | 2.84-5.53 | 3.02-5.64 |
| Coast against the inland, December to February | 4 | 0.04 | 229 | 0.02 | 2.43 | 1.30-4.36 | 1.13-4.41 |
| Coast against the inland, March to May | 4 | 0.22 | 229 | 0.18 | 1.20 | 0.93-1.58 | 0.91-1.55 |
| Lake Bled cells against the rest of the country | 4 | 0.99 | 229 | 1.18 | 0.84 | 0.70-0.97 | 0.66-1.04 |
| Lake Bohinj cells against the rest of the country | 4 | 1.14 | 229 | 1.17 | 0.97 | 0.78-1.16 | 0.82-1.12 |
| Lake Cerknica cells against the rest of the country | 4 | 1.32 | 229 | 1.17 | 1.13 | 0.98-1.29 | 0.96-1.28 |
| **Pooled big lakes against the rest of the country** | 12 | 1.15 | 221 | 1.17 | 0.98 | 0.88-1.08 | 0.88-1.07 |
| Pooled big lakes against the rest, June to August | 12 | 0.87 | 221 | 0.85 | 1.02 | 0.88-1.15 | 0.89-1.14 |
| Pooled big lakes against the rest, September to November | 12 | 0.09 | 221 | 0.12 | 0.75 | 0.57-0.94 | 0.61-0.91 |
| Pooled big lakes against the rest, December to February | 12 | 0.02 | 221 | 0.02 | 1.09 | 0.67-1.46 | 0.70-1.44 |
| Pooled big lakes against the rest, March to May | 12 | 0.17 | 221 | 0.18 | 0.93 | 0.70-1.08 | 0.67-1.13 |
| **Pannonian plain against the other under-400 m land** | 10 | 0.61 | 76 | 1.07 | 0.57 | 0.45-0.69 | 0.45-0.70 |
| Pannonian plain against the rest of the country | 10 | 0.61 | 223 | 1.20 | 0.51 | 0.40-0.62 | 0.40-0.63 |
| Pannonian plain against the other low land, June to August | 10 | 0.45 | 76 | 0.77 | 0.58 | 0.44-0.74 | 0.44-0.73 |
| Pannonian plain against the other low land, September to November | 10 | 0.03 | 76 | 0.11 | 0.30 | 0.14-0.53 | 0.13-0.50 |
| Pannonian plain against the other low land, December to February | 10 | 0.00 | 76 | 0.01 | 0.00 | 0.00-0.00 | 0.00-0.00 |
| Pannonian plain against the other low land, March to May | 10 | 0.13 | 76 | 0.17 | 0.72 | 0.41-1.16 | 0.38-1.12 |
| **West of 14.8 E against the east** | 115 | 1.42 | 118 | 0.93 | 1.52 | 1.32-1.78 | 1.33-1.75 |
| West against east, high land only (at least 900 m) | 29 | 1.31 | 5 | 1.08 | 1.21 | 1.06-1.43 | 1.05-1.44 |
| West against east, low land only (under 400 m) | 20 | 1.59 | 66 | 0.84 | 1.90 | 1.53-2.41 | 1.57-2.36 |
| West against east, June to August | 115 | 1.00 | 118 | 0.71 | 1.41 | 1.16-1.69 | 1.20-1.66 |
| West against east, September to November | 115 | 0.18 | 118 | 0.06 | 2.93 | 1.98-4.47 | 1.93-4.42 |
| West against east, December to February | 115 | 0.03 | 118 | 0.01 | 6.07 | 2.87-17.44 | 3.10-15.61 |
| West against east, March to May | 115 | 0.21 | 118 | 0.16 | 1.32 | 0.99-1.65 | 0.98-1.71 |

The west leads, and autumn is when. West of 14.8 E is 1.52 pooled, 1.78 mean of
yearly, ahead in 15 of 16 years, both halves 1.60 and 1.48, holding 223,896
counted strokes (59.8 % of the grid's) on 49.4 % of the area; split by height
it is two figures, the western low land at 1.90 against the eastern low land and
the western high land at 1.21 against the eastern high land, and split by season
it is an autumn and winter figure (2.93 and 6.07, the winter one on few strokes)
that is still there in summer (1.41) and spring (1.32, range spanning 1). The
map shows the same thing: the brightest ground is the coast and the south-west,
the busiest single cell is at 45.4 N, 13.8 E (2.46 strokes per km² a year, mean
elevation 355 m, on the coast by Koper), and the darkest ground is the
north-east plain, the quietest cell at 46.5 N, 16.2 E (0.52 per km² a year,
mean elevation 180 m, in Prekmurje). That is the shape Slovenia's own SCALAR
network draws too: its operators put the highest stroke density in the west,
from the Julian Alps towards Primorska and the Gulf of Trieste, and Prekmurje
among the quietest ground, with Ljubljana near the national average. Across the
borders, Croatia to the south is lit from this same world grid and its coast
gets 1.68 times its inland, the same figure as Slovenia's coast here, with the
same autumn peak; Hungary to the east is lit from the same grid, its high
ground 1.25 and Lake Balaton level at 0.93, and its quiet west continues into
Slovenia's quiet north-east; Austria to the north is lit from hours with
lightning, its high ground 1.42; Italy to the west is still dark, so whether
the busy coast and Julian Alps continue into Friuli is untested from this side.

The high ground does not lead the way the bands first suggest, and height and
place are tangled. Every band from 400 m up sits at 1.22-1.27 against the
under-400 m land, with no step up at the top — the 14 cells at least 1,200 m
(1.27) are no busier than the 400-650 m cells (1.22) — because the low land
they are measured against holds the quiet Pannonian plain in the east and the
busy coast in the west at once. Pooled at least 900 m against everything lower
is 1.10, 1.10 mean of yearly, ahead in 9 of 16 years, halves 1.19 and 1.05,
holding 59,149 counted strokes on 14.6 % of the area; within the west it is
0.90 against that half's lower land on 29 cells and within the east 1.16 on
only 5 cells, while north of 46.1 N it is 1.27 and south of it 1.22 on 6 cells,
so the pooled figure is the west's busy low ground carrying the comparison, not
the peaks. Season by season the pooled high ground is level in summer (1.07)
and spring (1.03), busy in autumn (1.24) and winter (3.08, on few strokes).
That is below Croatia's high ground at 1.22 across the southern border,
Hungary's 1.25 across the eastern border and Austria's 1.42 in hours with
lightning across the northern border. At parity with the lower land the high
cells would hold about 53,726 counted strokes, at Croatia's high-ground ratio
of 1.22 times the lower land about 65,545, at Hungary's 1.25 about 67,157 and
at Austria's 1.42 about 76,290, against the 59,149 counted, so a Croatian- or
Hungarian-sized lead is larger than this network sees here and an Austrian-sized
one is ruled out on this grid; the second and third networks find no high-ground
lead at coarser cells at all (below), so the lead is not settled. The three
ranges split the same way. The Julian Alps, in the busy west, get 1.31 pooled
against the low land, 1.34 mean of yearly, ahead in 12 of 16 years, halves 1.52
and 1.19. The Karawanks get 1.07 pooled, 1.02 mean of yearly, ahead in 8 of 16
years, halves 1.09 and 1.07 — level. The Kamnik-Savinja Alps get 1.14 pooled,
1.13 mean of yearly, ahead in 11 of 16 years, halves 1.34 and 1.02. Pooled, the
ranges are 1.06 against the rest, 1.04 mean of yearly, ahead in 9 of 16 years,
halves 1.16 and 1.00, level in summer (1.05), autumn (1.06) and spring (1.00)
and busy in winter on few strokes (2.57), and 2.04 against the Pannonian plain,
which is the west-against-east figure wearing a range's clothes: west of 14.8 E
the pooled ranges get 0.85 against that half's rest on 21 cells and east of it
1.37 on only 2 cells. Whether the Julian Alps really outdraw the Karawanks in
single strokes, these grids cannot say at this cell size; SCALAR's could, if
they are ever published openly.

The coast is busy, the sea beside it is just as busy, and autumn carries both.
The 4 coast cells get 1.68 pooled and 1.69 mean of yearly against the inland,
ahead in 16 of 16 years, halves 1.55 and 1.75, holding 10,726 counted strokes
on 1.7 % of the area, at a mean elevation of 208 m against the inland's higher
ground, so this is not a height figure. Against the southern inland alone
(south of 46.1 N) the coast gets 1.44, so part of the 1.68 is the quiet
north-east being in the comparison. Season by season it is 4.14 in September to
November, 2.43 in December to February, 1.43 in June to August and 1.20 in
March to May (range spanning 1) — the Adriatic autumn pattern Croatia,
Bosnia and Herzegovina, Albania and Montenegro show across the southern border.
In the 3 paired land-sea cells the land gets 1.01 times the sea two cells
south-west, mean pair ratio 1.01, land ahead in 2 of 3 pairs, inside the
label-swap chance range (middle 1.01, 95 % range 0.92 to 1.09), and by season
the sea is ahead in autumn (land/sea 0.73) while the land is ahead in summer
(1.14), winter (1.14) and spring (1.26): the storms live over sea and coast
alike and fade inland, exactly as in Croatia's 77 pairs (1.03). At parity with
the inland the coast cells would hold about 6,403 counted strokes and at
Croatia's coast ratio of 1.68 times the inland about 10,757, against the
10,726 counted, so a Croatian-sized coast lead is what this network sees.

The lakes split, and the pooled figure should not be read without that split.
Lake Bled's 4 cells get 0.84 pooled, 0.78 mean of yearly, ahead in only 4 of 16
years, halves 0.87 and 0.83 — quiet, sitting in a hollow among the ranges, so
that quietness is a place figure before it is a lake figure. Lake Bohinj's
4 cells get 0.97 pooled, 0.98 mean of yearly, ahead in 9 of 16 years, flipping
between halves (1.15 then 0.86) — level. Lake Cerknica's 4 cells get 1.13
pooled, 1.18 mean of yearly, ahead in 10 of 16 years, halves 1.27 and 1.04 —
leaning busy, in the busy south-west, and an intermittent karst lake that is
dry for part of the year. Pooled, the three lakes get 0.98, 0.98 mean of
yearly, ahead in 8 of 16 years, halves 1.10 and 0.91, holding 18,899 counted
strokes on 5.1 % of the area; season by season they are level in summer (1.02),
quiet in autumn (0.75) and spring (0.93) and level in winter on few strokes
(1.09). At parity with the rest the pooled lake cells would hold about 19,291
counted strokes, at North Macedonia's pooled-lakes ratio of 0.59 times the rest
about 11,382 and at Hungary's Lake Balaton ratio of 0.93 about 17,941, against
the 18,899 counted, so a Macedonian-style quiet lake is ruled out for the pooled
Slovenian lakes in this network and a Balaton-style near-level one is what it
sees. A lake that drew storms the way the busy African lakes of countries/TZ do
would not look like this either.

The plain is quiet in every cut. The Pannonian plain's 10 cells get 0.57
against the other under-400 m land pooled and mean of yearly, ahead in 2 of 16
years, halves 0.62 and 0.54, holding 8,252 counted strokes on 4.3 % of the
area, and 0.51 against the rest of the country; at parity with the other low
land they would hold about 14,530 counted strokes. Season by season it is
quiet in summer (0.58), autumn (0.30) and spring (0.72, range spanning 1) and
empty in winter (0.00). It is the eastern end of the west-against-east figure:
the other low land it is measured against holds the busy coast and the
Ljubljana basin, and Hungary's quiet west across the border is the same plain
continuing. The moved outlines and fake controls below, and the second network,
are the controls for all of this.

**Compared with chance.** The pooled-range outline fits in 45 other places
inside the country outline; those get a middle figure of 0.98 against the rest
of the country, a 95 % range of 0.73 to 1.29 and a maximum of 1.31, and 16 are
as high as the real ranges' 1.06 — range and maximum reported separately, so
same-shaped patches elsewhere can reach the ranges' figure, because Slovenia's
busy ground is broad and in the west. The pooled-lake outline fits in 29 other
places (middle 0.97, 95 % range 0.88 to 1.43, maximum 1.50) and 14 are as high
as the real 0.98, as a level group should. The plain outline fits in 129 other
places (middle 0.97, 95 % range 0.55 to 1.56, maximum 1.69) and all 129 are as
high as the real plain's 0.51 against the rest of the country, so no
same-shaped patch is anywhere near as quiet. The coast outline fits in 131
other places (middle 0.98, 95 % range 0.58 to 1.70, maximum 1.78) and only 5
are as high as the real coast's 1.68. Same-size random sets of cells under
900 m drawn as fake high grounds get a middle figure of 0.98 against the rest, a
95 % range of 0.86 to 1.11 and a maximum of 1.21, and 61 of the 2,000 are as
high as the real high ground's 1.10: same-size sets of lower land can reach it,
which is why the high-ground lead is not settled. Same-size sets matched band
by band on the pooled ranges' elevation bands, drawn as fake pooled ranges from
all the land (the pooled cells hold most of Slovenia's highest cells, so a
matched set cannot be drawn from outside them alone), get a middle figure of
1.10, a range of 1.01 to 1.18 and a maximum of 1.21, and 1,584 of the 2,000 are
as high as the real 1.06: land of the ranges' height elsewhere in Slovenia is
as busy or busier, so what lead the ranges have is a place lead, not a height
lead. Same-size elevation-matched sets from the non-lake land drawn as fake
pooled lakes get a middle figure of 1.11, a range of 0.95 to 1.31 and a maximum
of 1.51, and 1,884 of the 2,000 are as high as the real pooled lakes' 0.98.
Same-size sets drawn from the under-400 m land outside the plain as fake plains
get a middle figure of 1.05 against the remaining low land, a range of 0.82 to
1.38 and a maximum of 1.65, and all 2,000 are as high as the real plain's 0.57:
no same-size set of other low land is anywhere near as quiet. Same-size sets
drawn from inland cells under 500 m as fake coasts get a middle figure of 0.85,
a range of 0.61 to 1.25 and a maximum of 1.54, and none of the 2,000 is as high
as the real coast's 1.68.

**Second network.** FLASHMAP ground strokes on quarter-degree cells, 2019-2025,
lat/lon read as south-west cell corners, repeat the test on the same cells and
years (`second.py`); the country is 39 quarter-degree cells there, 36 with
height known, against 233 cells of 0.1 degree here, so every group is far
coarser — 4 high cells, 3 pooled-range cells, 1 coast cell, 1 pooled-lake cell
(Bled alone; Bohinj and Cerknica have no quarter-degree cells), 2 plain cells —
and ranges are given wherever a claim is settled or only leaning. The DWD
monthly grid (LINET) is a third network in the north-west only: it covers
5-15 E, 46-56 N, so 12 of the 36 quarter-degree cells (west of 15 E and north
of 46 N, holding 33.4 % of the grid's counted strokes on 73 of the 233 finer
cells) are inside it and the coast, the plain and the whole south and east are
outside it. High cells (mean height at least 900 m) get 0.87 in FLASHMAP
(range 0.74-1.04) against WGLC 0.95 (0.81-1.12) all year and 0.85 against 0.94
in summer, level in spring and autumn in both, busy only in winter on few
strokes (1.93 against 1.48): no high-ground lead in either network at that
size, and the DWD grid finds the north-west's high cells quiet settled (0.73,
range 0.66-0.84, against WGLC 0.82 on the same cells), so the finer grid's
small lead is not settled and rests on one network's finer cells. The Julian
Alps get 1.17 (0.90-1.52) against WGLC 1.31 on 2 cells, leaning the same way
with the range spanning 1, and 0.66 in the DWD grid against its single
under-400 m comparison cell, so the Julian lead is not settled either; the
Karawanks have no quarter-degree cells and cannot be repeated at that size, and
the Kamnik-Savinja Alps' single cell gets 0.88 (0.71-1.08) against WGLC 1.08,
no lead in either; pooled the ranges get 0.93 (0.76-1.13) against 1.00 all
year and 0.83 in the DWD grid, no lead at coarser cells in any network. The
coast's single quarter-degree cell gets 1.73 (1.27-2.16) against WGLC 1.91 all
year, 4.37 against 4.19 in autumn and 1.39 against 1.60 in summer: the coast
lead and its autumn peak repeat settled. Lake Bled's single cell gets 0.74
(0.63-0.82) against WGLC 0.81 and 0.58 in the DWD grid, quiet settled in all
three networks; Bohinj and Cerknica have no quarter-degree cells, so their
level and leaning-busy figures cannot be repeated at that size and are not
settled. The plain's 2 cells get 0.58 (0.48-0.76) against WGLC 0.51: the
quietness repeats settled. The west gets 1.36 (1.09-1.68) in FLASHMAP against
WGLC 1.53 (1.24-1.84) on the same cells and years, so the west's lead repeats
settled, in autumn above all (3.17 against 3.09) and level to busy in summer
(1.20 against 1.40, range spanning 1); the DWD grid cannot repeat the
west-against-east figure, because inside its north-western corner only 2 of the
12 cells are east of 14.8 E. The two networks rank the 39 quarter-degree cells
alike (rank correlation 0.96) and put their busiest cell in the same place
(centre 46.125 N, 13.625 E, in the Julian Alps foothills); the west is busier
than the east in both (FLASHMAP 3.51 against 2.50 strokes per km² a year west
and east of 14.8 E; WGLC 1.73 against 1.10). The DWD grid ranks its 12
north-western cells less alike (rank correlation 0.68) and counts far more
strokes there than either (748,921 counted in 2019-2025 against FLASHMAP's
139,449 ground strokes and WGLC's 68,252), because LINET hears cloud strokes
the other two miss or scale away. So the west's lead, the coast's lead and its
autumn peak, the plain's quietness and Lake Bled's quietness are the settled
results; the high ground's and the named ranges' small leads, the Julian Alps'
lead, and Lake Cerknica's busy lean are not settled — the second network does
not back them at coarser cells — and the Karawanks, Lake Bohinj and Lake
Cerknica cannot be repeated at quarter-degree size at all. Whether the ranges
draw storms at their ridges, or the lakes at their shores, these grids cannot
say; EIMV's SCALAR strokes could, if they are ever published openly.

**What could mislead.**

- **Height and place are tangled.** The busy ground is the west and the coast
  and the quiet ground the north-east plain, and the high cells sit mostly in
  the busy west while the low comparison land holds the quiet east. The
  elevation-matched fake ranges, the fake high grounds, the moved outlines and
  the east/west and north/south splits are the controls for that, and they say
  the bands' lead over the low land is a geography figure: within the west the
  high cells are quieter than the west's lower land, and no network finds a
  high-ground lead at coarser cells.
- **The coast is 4 cells.** Slovenia's coastline is short, so the coast group is
  small and its quarter-degree repeat is a single cell; the paired land-sea
  swap, the fake coasts and the moved outline are the controls, and the autumn
  peak repeats in both networks, but a finer grid could split Koper, Izola,
  Piran and Portorož apart and this one cannot. One cell inside no border
  outline inland (46.6 N, 15.5 E, a sliver between the simplified Slovenian,
  Austrian and Hungarian rings) would have made two inland cells "coast" if sea
  were not required to connect to the edge of the box; it is excluded, and
  quality.md says so.
- **The lake rectangles are shore and water together.** A cell is about 8 by
  11 km, so every lake cell holds shore hills or farmland as well as water, and
  Cerknica is dry for part of the year; the elevation-matched fake lakes and the
  moved outline are the controls. A pure-water test would need finer data than
  any of these grids has.
- **Winter is almost empty.** November to March holds about 3.0 % of the grid's
  strokes, so the winter ratios rest on very few counted strokes and their
  ranges are wide; they are shown, not leaned on. The autumn figures rest on
  more, and the second network repeats them.
- **The network changed under the map.** Counted strokes run from 4,816 in 2010
  to 47,392 in 2023 (quality.md), so pooled figures are carried by the busy
  years; the mean of yearly ratios, the years-above-1 counts and the period
  halves are shown beside every pooled figure for that reason, and where they
  disagree — the west against east pooled 1.52 against mean-of-yearly 1.78,
  Lake Bohinj's halves 1.15 and 0.86, the pooled ranges' halves 1.16 and 1.00 —
  the disagreement is part of the result.
- **Elevation is a cell mean, and the range boxes are boxes.** A cell of mean
  900 m contains valleys and ridges, and a box edge cuts a range where the map
  does; nothing here can see a single peak, mast or slope. The pooled ranges
  group deliberately excludes high ground outside the three boxes, which is why
  the fake-ranges control matters.

Elevation: Copernicus DEM GLO-90, European Space Agency, free to use with attribution,
https://spacedata.copernicus.eu/collections/copernicus-digital-elevation-model .
`elevation.csv` gives, for each grid cell, the share of sampled points that are land
and the mean, 90th percentile and highest elevation of those points from the DEM;
sampled points above sea level count as land, so the lake surfaces count too and the
sea surface is out. The highest sampled point is 2,526 m; Triglav, at 2,864 m, falls
between samples.
FLASHMAP: https://zenodo.org/records/18925362 .
DWD: https://opendata.dwd.de/climate_environment/CDC/grids_europe/monthly/lightning/ .
