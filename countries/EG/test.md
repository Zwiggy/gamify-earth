# Egypt: does lightning prefer the Nile, the coasts, or the high ground?

**Answer:** the coasts and the sea beside them are the busy ground; the Delta shares in that, and the Nile valley does not stand out.

| | FLASHMAP, 2019-2025 | Range | WGLC, same cells and years | Range |
|---|---|---|---|---|
| Coast land against the sea beside it | 0.62 | 0.56-0.68 | 0.58 | 0.49-0.66 |
| Mediterranean coast against its sea | 0.51 | 0.46-0.56 | 0.50 | 0.46-0.55 |
| Red Sea coast against its sea | 0.75 | 0.59-1.00 | 0.71 | 0.49-1.00 |
| Nile Delta against the desert | 2.02 | 1.50-2.52 | 3.34 | 2.86-4.06 |
| Nile valley against the desert | 0.56 | 0.34-0.80 | 0.69 | 0.35-1.08 |
| Ground of 600 m or more against lower | 1.51 | 1.00-2.04 | 1.31 | 0.76-2.00 |

- **The sea gets more than the shore,** in both networks.
- **The Delta** gets two to three times the desert, but no more than other land at its latitude: that is the Mediterranean, not the river.
- **The Nile valley** gets less than the desert as a whole, but strips of the same shape elsewhere are often as quiet (329 of 857).
- **High ground is not settled.** Both ranges reach 1. Ground of 1,000 m or more, mostly in Sinai, gets 2.75 times the lower land
  in WGLC's finer cells (1.75-4.00); FLASHMAP's cells are too coarse to repeat that.

The table is from `second.py`. The map is drawn from FLASHMAP. Everything below is the pull request's fuller test on WGLC's finer
grid (`test.py`, 2010-2025); "this grid" there means WGLC.

**Method:** three questions, all picked before any Egypt figures were looked at.
(1) The Nile Delta and valley against the Sahara desert. Delta cells are the land
cells with centres 30.05-31.65 N and 29.85-32.35 E. Valley cells are land cells
south of the Delta whose centre is within 0.25 degrees of longitude of the Nile
centre line through Abu Simbel, Aswan, Kom Ombo, Luxor, Qena, Sohag, Asyut, Minya,
Beni Suef and Cairo, straight lines between them; the strip is about 50 km wide,
far wider than the flooded valley, because a cell is about 10 km. Sahara desert
cells are the other inland land cells of mean elevation under 1000 m: not Nile,
not coast, not high ground (8,032 cells). The Nile is also compared with all the
rest of the country, so the desert definition cannot hide anything. (2) The
Mediterranean and Red Sea coasts against the sea beside them, a paired land-sea
swap: a coast cell is an Egypt land cell with a sea cell among its four neighbours
(sea is outside every border outline that reaches this box), Mediterranean at
centre latitude at least 30.8 N, Red Sea and its gulfs below that; each coast cell
is paired with its first sea neighbour to the north, east, south or west. (3) The
high ground by elevation band (`elevation.csv`, from the Copernicus DEM; see
below), each band shown separately so a pooled "mountains" figure cannot hide
where an effect lives. The Nile, coast and high groups overlap each other (29
cells are both Nile and coast; none is both Nile and high, or coast and high); no
two elevation bands overlap, so no stroke is counted twice there. Each comparison
is pooled and as a mean of yearly ratios, because grouping can flip a result, with
the years above 1 counted. The ranges (95 %) come from resampling whole years, and
separately whole months, 2,000 times. Strokes arrive in storms, so single strokes
are not independent; with monthly data the year and the month are the clusters
that can be resampled. That is the monthly-data adaptation of resampling whole
storm days, and both ranges are shown. Seasonal, period-half and north/south
splits are shown for the main comparisons. The data is a count per month and cell
of about 9 km, so masts cannot be tested; the minimum feature these cells can show
is a delta, a coast, a mountain range or a valley strip tens of kilometres wide.
`test.py` does all of it. The numbers per km² are about twofold too low, and far
lower in the south in late summer (quality.md); the ratios do not depend on the
overall scale, but the southern ones rest on a network that hears the south badly,
which is why the second network matters here.

| Cells | Cells | Strokes per km2 a year | Other cells | Strokes per km2 a year | Times the other cells | Range, years resampled | Range, months resampled |
|---|---|---|---|---|---|---|---|
| **Nile Delta and valley pooled, against Sahara desert** | 749 | 0.031 | 8032 | 0.017 | 1.75 | 1.43-2.16 | 1.28-2.47 |
| Nile Delta, against Sahara desert | 351 | 0.055 | 8032 | 0.017 | 3.16 | 2.50-4.11 | 2.17-4.70 |
| Nile valley strip, against Sahara desert | 398 | 0.010 | 8032 | 0.017 | 0.57 | 0.32-0.80 | 0.38-0.78 |
| Nile Delta and valley pooled, against all the rest | 749 | 0.031 | 8311 | 0.020 | 1.51 | 1.21-1.83 | 1.11-2.08 |
| Nile pooled against desert, December to February | 749 | 0.009 | 8032 | 0.003 | 2.95 | 1.78-4.78 | 1.74-4.65 |
| Nile pooled against desert, March to May | 749 | 0.005 | 8032 | 0.002 | 2.19 | 1.56-3.46 | 1.42-3.41 |
| Nile pooled against desert, June to August | 749 | 0.000 | 8032 | 0.000 | 0.36 | 0.18-0.63 | 0.17-0.64 |
| Nile pooled against desert, September to November | 749 | 0.016 | 8032 | 0.012 | 1.42 | 0.90-2.07 | 0.84-2.32 |
| **Coast land cells, against the adjacent sea** | 222 | 0.124 | 223 | 0.164 | 0.76 | 0.71-0.80 | 0.71-0.79 |
| Mediterranean coast, against its adjacent sea | 94 | 0.167 | 97 | 0.235 | 0.71 | 0.67-0.75 | 0.67-0.75 |
| Red Sea coast, against its adjacent sea | 128 | 0.093 | 126 | 0.112 | 0.83 | 0.76-0.91 | 0.76-0.91 |
| Mediterranean coast against its sea, December to February | 94 | 0.061 | 97 | 0.091 | 0.67 | 0.62-0.72 | 0.61-0.74 |
| Red Sea coast against its sea, December to February | 128 | 0.024 | 126 | 0.031 | 0.77 | 0.67-0.86 | 0.69-0.87 |
| Mediterranean coast against its sea, March to May | 94 | 0.012 | 97 | 0.015 | 0.80 | 0.61-0.93 | 0.66-0.93 |
| Red Sea coast against its sea, March to May | 128 | 0.006 | 126 | 0.005 | 1.22 | 1.01-1.58 | 1.00-1.56 |
| Mediterranean coast against its sea, June to August | 94 | 0.000 | 97 | 0.000 | 1.24 | 0.00-7.47 | 0.00-7.47 |
| Red Sea coast against its sea, June to August | 128 | 0.000 | 126 | 0.000 | 1.11 | 0.00-2.03 | 0.27-2.03 |
| Mediterranean coast against its sea, September to November | 94 | 0.094 | 97 | 0.129 | 0.73 | 0.67-0.77 | 0.66-0.78 |
| Red Sea coast against its sea, September to November | 128 | 0.064 | 126 | 0.076 | 0.83 | 0.74-0.93 | 0.73-0.94 |
| At least 1000 m, against under 100 m | 86 | 0.057 | 1281 | 0.047 | 1.21 | 0.77-1.90 | 0.68-1.89 |
| 600 to 1000 m, against under 100 m | 793 | 0.023 | 1281 | 0.047 | 0.50 | 0.37-0.68 | 0.33-0.71 |
| 300 to 600 m, against under 100 m | 2848 | 0.017 | 1281 | 0.047 | 0.36 | 0.27-0.48 | 0.24-0.51 |
| 100 to 300 m, against under 100 m | 4052 | 0.015 | 1281 | 0.047 | 0.31 | 0.23-0.40 | 0.24-0.41 |
| **At least 1000 m, pooled, against under 1000 m** | 86 | 0.057 | 8974 | 0.021 | 2.75 | 1.75-4.00 | 1.69-4.06 |
| At least 600 m, pooled, against under 600 m | 879 | 0.026 | 8181 | 0.020 | 1.30 | 0.95-1.71 | 0.90-1.77 |
| At least 1000 m against lower, December to February | 86 | 0.014 | 8974 | 0.004 | 3.32 | 1.54-5.29 | 1.47-5.46 |
| At least 1000 m against lower, March to May | 86 | 0.010 | 8974 | 0.003 | 3.60 | 1.23-8.05 | 1.34-7.07 |
| At least 1000 m against lower, June to August | 86 | 0.002 | 8974 | 0.000 | 5.32 | 1.45-15.21 | 1.14-16.13 |
| At least 1000 m against lower, September to November | 86 | 0.031 | 8974 | 0.013 | 2.32 | 0.98-3.91 | 0.89-4.02 |

The Delta is busy and the valley is quiet, and neither is a lack of data. The
Delta holds 32,841 counted strokes on 3.7 % of the land area; at the desert's
density it would hold about 10,400. The valley strip holds 6,966 on 4.4 % of the
area; at the desert's density it would hold about 12,300, so its quiet is
measured, not missing. Pooled, the Nile is 1.75 pooled and 2.14 as a mean of
yearly ratios, ahead in 15 of 16 years, and near level across the period halves
(1.89 in 2010-2017, 1.70 in 2018-2025) — but the north/south split shows what the
pooling hides: 1.51 north of 28 N, where the Delta is, against 0.49 south of it,
where the strip is valley and Lake Nasser. Season by season the pooled lead is a
winter and spring lead (2.95 and 2.19) that fades in the autumn storms (1.42) and
reverses in summer (0.36), when the south-eastern desert storms come and the Nile
has almost none. The desert it is compared with is not uniform either: it holds
the busy south-eastern Red Sea hills' low cells as well as the empty south-west,
which is why the valley, running through the quiet middle of the country, trails
it. Nothing here says the flooded fields themselves repel storms; a 50 km strip
of mostly desert cliff and plateau is what was tested, and the map shows no bright
line along the river.

The sea beside Egypt is busier than the coast land, in both seas and in every
season that has strokes. Pooled coast against adjacent sea is 0.76, 0.75 as a
mean of yearly ratios, ahead in 0 of 16 years, and 0.73 and 0.77 in the two period
halves. Paired cell by cell, the sea neighbour is busier in 168 of 222 pairs
(Mediterranean 86 of 94, Red Sea 82 of 128), the mean paired ratio is 0.79, and
no random land-sea swap of the pairs comes near the observed difference. At the
adjacent sea's density the coast cells would hold about 63,000 counted strokes
against the 47,579 counted. This is the opposite of Australia in countries/AU,
where the land gets about twice the lightning of the sea beside it, and it fits
the autumn storms coming off the Mediterranean and the Red Sea and fading inland,
as on the coasts of Lebanon, Israel and Cyprus. The one reversal is the Red Sea
coast in spring (1.22), and the summer coast figures rest on almost no strokes,
with ranges to match. Coast land is still the busiest land in the country: against
the rest of the land it gets 6.69 times as much, which the chance controls below
take up.

The high ground is a Sinai result, not a height ladder. The 86 cells of mean
elevation at least 1000 m hold 8,589 counted strokes on 0.9 % of the area; at the
lower land's density they would hold about 3,120, and even at a Serbia-sized 1.30
lead about 4,060, so the lead is measured. It is 2.75 pooled, 3.57 as a mean of
yearly ratios, ahead in 14 of 16 years, and ahead in both period halves (3.59 and
2.42). But band by band against the under-100 m land, which holds the Delta and
the coasts, only the top band stands above it (1.21), the 600-1000 m band gets
0.50 and the middle bands 0.31-0.36, and pooled at least 600 m is 1.30 with a
range that includes level. Geographically the lead is northern: 2.02 north of
28 N (61 high cells, Sinai) against 0.99 south of it (25 high cells, the Red Sea
hills), a plain null in the south. Height and place are tangled here, as they are
in Albania and North Macedonia, and the honest reading is that high Sinai, between
two seas, is busy, while height alone across Egypt is not a ladder.

**Compared with chance.** The Delta outline fits in 4,909 other places inside the
country outline; those get a middle figure of 0.18 against the rest, a 95 % range
of 0.03 to 1.41 and a maximum of 3.06, and only 7 of the 4,909 are as high as the
real Delta's 2.79 against the rest: it sits near the top of everywhere its own
outline lands. The valley outline fits in 857 other places (middle 0.40, 95 %
range 0.13 to 0.87, maximum 0.99), and 329 of them are as high as the real
valley's 0.46: an ordinary quiet strip, not a special one. The pooled Nile
outline fits nowhere else inside Egypt, so it has no moved-outline control; its
two parts above are the control. Same-size random sets drawn from the non-Nile
land, matched band by band on elevation, get a middle figure of 1.59 against the
rest (95 % range 1.42 to 1.77, maximum 1.95), and matched on 2-degree latitude
band a middle of 1.75 (1.59 to 1.91, maximum 2.00), against the real Nile's 1.51:
land of the Nile's height, and land at the Nile's latitudes, is as busy as the
Nile itself, because the north coast and the south-east are busy for their own
reasons. For the Delta alone, elevation-matched fake Deltas get a middle of 1.92
(1.63 to 2.22, maximum 2.52) and none of 2,000 is as high as the real 2.79, while
latitude-matched fake Deltas get a middle of 2.90 (2.65 to 3.17, maximum 3.34):
the Delta is busier than low land elsewhere, but no busier than other land at its
latitude, which is the Mediterranean coast talking. Fake coast sets drawn from the
inland land, matched on elevation or on latitude, get middles of 1.39 and 1.45
against the rest (maxima 1.83 and 1.87), and none of either 2,000 is as high as
the real coast's 6.69 against the rest of the land. Same-size random sets of cells
under 1000 m drawn as fake high grounds get a middle of 0.96 (0.65 to 1.42,
maximum 1.89), and none is as high as the real high ground's 2.75. Same-size
patches drawn from the desert itself, as fake Deltas, get a middle of 0.82 (0.66
to 1.00, maximum 1.19), and none is as high as the real Delta. Range and maximum
are reported separately throughout.

**Second network.** FLASHMAP ground strokes on quarter-degree cells, 2019-2025,
lat/lon read as south-west cell corners, repeat the test on the same cells and
years (`second.py`), with the same Delta, valley, desert, coast and sea definitions
at the coarser centres. The Nile pooled gets 1.22 in FLASHMAP against WGLC 1.88 on
the same cells and years; the Delta 2.02 against 3.34 and the valley 0.56 against
0.69, so the split is in both networks, smaller in the one that hears the south
better. The coast gets 0.62 against its sea in FLASHMAP and 0.58 in WGLC
(Mediterranean 0.51 against 0.50, Red Sea 0.75 against 0.71), with the same
seasonal shape, including the Red Sea coast ahead in spring (1.32 against 1.52).
Mean height at least 600 m, the coarsest band the quarter-degree cells support
well, gets 1.51 against 1.31. The two networks rank the 1,447 quarter-degree cells
alike (rank correlation 0.84) and both put the busiest cell in the south-east.
Where they disagree is the scale, above all the southern August storms that
FLASHMAP sees and WGLC mostly misses (quality.md).

**What could mislead.**

- **The valley strip is mostly not valley.** It is about 50 km wide and the flooded
  valley is a few kilometres wide, so most of each strip cell is desert cliff,
  plateau or, in the south, Lake Nasser. A bright or quiet flooded strip narrower
  than a cell cannot be seen here either way.
- **The Delta rectangle is not the Delta alone.** It holds coast cells, desert
  fringe east and west, and the cities, and 29 of its cells are also coast cells.
  The latitude-matched fakes show how much of its lead is simply being on the
  Mediterranean.
- **Coast and sea cells are part land, part sea.** A coast cell holds some sea and
  an adjacent sea cell holds some shore, which pulls the land-sea ratio towards
  level; the true step at the shoreline is likely sharper than 0.76, in the same
  direction.
- **The desert comparison includes busy desert.** The south-eastern low cells by
  the Red Sea are among the busiest in the country, and they are in the desert
  group, which is part of why the valley trails it. The Nile against all the rest
  (1.51) and the fake controls are the checks that do not depend on that choice.
- **Summer is almost empty in this grid, and the south is under-heard.** June to
  August holds about 2 % of the grid's strokes, and WGLC hears the far south at
  0.25 times FLASHMAP's ground strokes. Summer and southern ratios are shown, not
  leaned on; the second network is the check.
- **Elevation is a cell mean, from a surface model.** A cell of mean 1000 m contains
  valleys and ridges; the highest sampled point is 2,463 m and Mount Catherine, at
  2,629 m, falls between samples. Nothing here can see a single peak, mast or
  slope.

Elevation: Copernicus DEM GLO-90, European Space Agency, free to use with attribution,
https://spacedata.copernicus.eu/collections/copernicus-digital-elevation-model .
`elevation.csv` gives, for each of the 9,060 centre-inside cells, the share of
sampled points that are above sea level and the mean, 90th percentile and highest
elevation of those points from the DEM, 144 sampled points to a cell. The Qattara
Depression and other land below sea level counts as not above sea level in that
share: 121 cells, mostly in the Qattara, have no sampled point above sea level and
are recorded with mean elevation 0, although the ground there is below the sea.
FLASHMAP: https://zenodo.org/records/18925362 .
