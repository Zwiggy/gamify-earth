# Libya: does lightning prefer the Mediterranean coast, the Sahara interior, or the high ground?

**Answer:** the Mediterranean coast and the two northern ranges get far more than the Sahara, and the sea gets more than the coast. The far south is not settled.

| | FLASHMAP, 2019-2025 | Range | WGLC, same cells and years | Range |
|---|---|---|---|---|
| Coast against the Sahara interior | 8.63 | 4.62-25.64 | 28.35 | 18.54-52.75 |
| Coast land against the sea beside it | 0.56 | 0.50-0.61 | 0.56 | 0.53-0.60 |
| Jebel Akhdar against the interior | 6.65 | 3.74-19.46 | 19.57 | 11.19-41.54 |
| Jabal Nafusa against the interior | 6.48 | 4.40-14.30 | 20.52 | 12.42-34.94 |
| Tibesti against the interior | 1.82 | 0.57-2.74 | 0.77 | 0.14-1.47 |
| Ground of 600 m or more against lower | 1.85 | 1.24-2.25 | 1.05 | 0.74-1.36 |

- **The coast and the northern ranges** lead clearly in both networks. How much is uncertain: WGLC hardly hears the interior, so
  its ratios are too large.
- **The Tibesti mountains are not settled.** The two networks point in opposite directions and both ranges include 1.
- **High ground is not settled.** FLASHMAP finds more lightning there, WGLC finds none.

The table is from `second.py`. The map is drawn from FLASHMAP. Everything below is the pull request's fuller test on WGLC's finer
grid (`test.py`, 2010-2025); "this grid" there means WGLC.

**Method:** three questions, all picked before any Libya figures were looked
at. (1) The Mediterranean coast against the Sahara interior. A coast cell is a
Libya land cell with a sea cell among its four neighbours (sea is outside
every border outline that reaches this box: Libya, Tunisia, Algeria, Niger,
Chad, Sudan and Egypt). Sahara interior cells are inland land cells south of
29 N of mean elevation under 600 m (7,817 cells). The coast is also compared
with all the rest of the country, so the interior definition cannot hide
anything. (2) The coast against the sea beside it, a paired land-sea swap:
each coast cell is paired with its first sea neighbour to the north, east,
south or west. (3) The high ground by elevation band (`elevation.csv`, from
the Copernicus DEM; see below), each band shown separately so a pooled
"mountains" figure cannot hide where an effect lives, and the three named
ranges in boxes fixed in advance: Jebel Akhdar (centres 32.0-32.95 N,
20.5-23.0 E, mean elevation at least 300 m), Jabal Nafusa (31.4-32.3 N,
11.0-13.5 E, at least 300 m) and the Libyan Tibesti (19.5-22.8 N,
16.0-19.8 E, at least 600 m), each against the interior and pooled. The
coast, range and high groups overlap each other (8 cells are both coast and
range, none coast and high, 272 range and high; no interior cell is a range
cell); no two elevation bands overlap, so no stroke is counted twice there.
Each comparison is pooled and as a mean of yearly ratios, because grouping
can flip a result, with the years above 1 counted. The ranges (95 %) come
from resampling whole years, and separately whole months, 2,000 times.
Strokes arrive in storms, so single strokes are not independent; with monthly
data the year and the month are the clusters that can be resampled. That is
the monthly-data adaptation of resampling whole storm days, and both ranges
are shown. Seasonal, period-half and north/south splits are shown for the
main comparisons. The data is a count per month and cell of about 9 km, so
masts cannot be tested; the minimum feature these cells can show is a coast,
a mountain range or a desert region tens of kilometres wide. `test.py` does
all of it. The numbers per km² are about two and a half times too low, and
far lower in the south in late summer (quality.md); the ratios do not depend
on the overall scale, but the southern ones rest on a network that hears the
south badly, which is why the second network matters here.

|---|---|---|---|---|---|---|---|
| **Mediterranean coast, against Sahara interior** | 156 | 0.209 | 7817 | 0.006 | 33.92 | 24.96-48.19 | 22.58-51.47 |
| Mediterranean coast, against all the rest | 156 | 0.209 | 14656 | 0.019 | 10.91 | 9.16-13.22 | 8.73-13.65 |
| Coast against interior, December to February | 156 | 0.067 | 7817 | 0.001 | 112.79 | 58.66-394.67 | 58.14-361.90 |
| Coast against interior, March to May | 156 | 0.019 | 7817 | 0.002 | 7.64 | 5.07-12.19 | 4.13-15.00 |
| Coast against interior, June to August | 156 | 0.007 | 7817 | 0.001 | 6.03 | 2.27-10.65 | 2.15-11.91 |
| Coast against interior, September to November | 156 | 0.116 | 7817 | 0.002 | 59.59 | 32.58-129.58 | 32.41-123.01 |
| **Coast land cells, against the adjacent sea** | 156 | 0.209 | 157 | 0.260 | 0.80 | 0.76-0.83 | 0.76-0.84 |
| Coast against its sea, December to February | 156 | 0.067 | 157 | 0.085 | 0.78 | 0.73-0.83 | 0.73-0.84 |
| Coast against its sea, March to May | 156 | 0.019 | 157 | 0.019 | 0.99 | 0.92-1.09 | 0.91-1.09 |
| Coast against its sea, June to August | 156 | 0.007 | 157 | 0.009 | 0.83 | 0.64-1.06 | 0.66-1.10 |
| Coast against its sea, September to November | 156 | 0.116 | 157 | 0.148 | 0.79 | 0.72-0.83 | 0.72-0.85 |
| Jebel Akhdar, against Sahara interior | 117 | 0.132 | 7817 | 0.006 | 21.49 | 14.15-32.26 | 13.89-34.01 |
| Jabal Nafusa, against Sahara interior | 171 | 0.114 | 7817 | 0.006 | 18.57 | 13.50-24.12 | 12.41-28.52 |
| Libyan Tibesti, against Sahara interior | 155 | 0.003 | 7817 | 0.006 | 0.45 | 0.12-0.89 | 0.13-0.89 |
| **Named ranges pooled, against Sahara interior** | 443 | 0.078 | 7817 | 0.006 | 12.61 | 9.59-16.76 | 8.64-19.23 |
| Named ranges pooled, against all the rest | 443 | 0.078 | 14369 | 0.019 | 4.02 | 3.45-4.67 | 3.31-4.76 |
| At least 1000 m, against under 100 m | 83 | 0.009 | 1416 | 0.050 | 0.17 | 0.09-0.31 | 0.10-0.31 |
| 600 to 1000 m, against under 100 m | 2943 | 0.020 | 1416 | 0.050 | 0.41 | 0.31-0.56 | 0.29-0.59 |
| 300 to 600 m, against under 100 m | 6763 | 0.015 | 1416 | 0.050 | 0.29 | 0.23-0.39 | 0.22-0.39 |
| 100 to 300 m, against under 100 m | 3607 | 0.023 | 1416 | 0.050 | 0.47 | 0.43-0.53 | 0.42-0.54 |
| **At least 600 m, pooled, against under 600 m** | 3026 | 0.020 | 11786 | 0.021 | 0.93 | 0.76-1.15 | 0.72-1.19 |
| At least 1000 m, pooled, against under 1000 m | 83 | 0.009 | 14729 | 0.021 | 0.41 | 0.22-0.64 | 0.25-0.62 |
| At least 600 m against lower, December to February | 3026 | 0.001 | 11786 | 0.003 | 0.28 | 0.16-0.47 | 0.15-0.49 |
| At least 600 m against lower, March to May | 3026 | 0.006 | 11786 | 0.005 | 1.20 | 0.84-1.68 | 0.84-1.63 |
| At least 600 m against lower, June to August | 3026 | 0.005 | 11786 | 0.002 | 2.38 | 1.45-4.18 | 1.43-3.96 |

The coast is not a little busier than the interior, it is a different
country. The coast holds 54,649 counted strokes on 1.0 % of the land area; at
the interior's density it would hold about 1,611. It is 33.92 pooled and
59.65 as a mean of yearly ratios, ahead in all 16 years, and near level
across the period halves (35.10 in 2010-2017, 33.22 in 2018-2025). Against
the northern part of the interior alone (26.5-29 N) it is still 21.06. Season
by season the lead is an autumn and winter lead (59.59 and 112.79, the winter
range wide because the interior then has almost nothing) that shrinks in
spring and summer (7.64 and 6.03) when the southern storms come and the coast
is quiet. The interior it is compared with is most of the country — 53 % of
the land area holding 85,541 counted strokes, a median cell of 6 strokes in
16 years — so this is the Mediterranean against the Sahara, not a chosen
quiet corner; against all the rest of the land the coast is still 10.91.

The sea beside Libya is busier than the coast land. Pooled coast against
adjacent sea is 0.80, 0.80 as a mean of yearly ratios, ahead in 1 of 16
years, and 0.79 and 0.81 in the two period halves. Paired cell by cell, the
sea neighbour is busier in 128 of 156 pairs, the mean paired ratio is 0.84,
and no random land-sea swap of the pairs comes near the observed difference.
At the adjacent sea's density the coast cells would hold about 68,199
counted strokes against the 54,649 counted. This is the opposite of
Australia in countries/AU, where the land gets about twice the lightning of
the sea beside it, and it matches Egypt (0.76), Lebanon, Israel and Cyprus:
autumn and winter storms coming off the Mediterranean and fading inland.
Spring is level (0.99) and summer rests on few strokes, with ranges to
match. Coast land is still by far the busiest land in the country, which the
chance controls below take up.

The named ranges split north from south. Akhdar holds 25,814 counted strokes
and Nafusa 32,860; at the interior's density they would hold about 1,201 and
1,769. Both are ahead in all 16 years, and both hold across the period
halves in the pooled ranges figure (12.54 and 12.66). The Tibesti holds 790
counted strokes on 1.1 % of the area; at the interior's density it would
hold about 1,744, and at Akhdar's density about 37,479, so in this grid it
is measured quiet, not merely sparse — but the second network below shows
this grid hears the far south at a tenth of FLASHMAP's ground strokes, so
the honest reading is that WGLC cannot judge the Tibesti, and FLASHMAP puts
it ahead of the interior. Against the southern interior alone the Tibesti
is 0.83, and the pooled ranges south of 26.5 N are 0.83 against 12.26 in the
north: the pooled 12.61 is the two Mediterranean ranges talking. Height
alone is not a ladder either: band by band against the under-100 m land,
which holds the coast, every higher band trails (0.17 to 0.47), pooled at
least 600 m is 0.93 with a range that includes level (0.76-1.15), ahead in 5
of 16 years, and at least 1000 m, mostly Tibesti, is 0.41. The high cells
hold 107,314 counted strokes; at the lower land's density they would hold
about 115,274, and even at a 1.30 lead about 149,856, so this grid rules out
a strong pooled height lead — while FLASHMAP, hearing the southern high
ground, finds 1.85. Seasonally the high ground leads in summer (2.38),
when the southern storms are over the Tibesti and the Ahaggar fringe, and
trails in winter (0.28), when the storms are on the low coast. North of
26.5 N the high ground is 1.26 and south of it 3.19 in this grid, against
their own lower land; place and season, not height alone.

**Compared with chance.** The coast outline fits in 967 other places inside
the country outline; those get a middle figure of 0.38 against the rest, a
95 % range of 0.23 to 1.39 and a maximum of 1.70, and none is as high as the
real coast's 10.91. The Akhdar outline fits in 10,610 other places (middle
0.38, 95 % range 0.04 to 3.95, maximum 9.13) and 66 of them are as high as
the real 6.55, so a busy outline this size exists elsewhere in the north;
latitude-matched fake Akhdars, below, do not reach it.
The Nafusa outline is the same story (10,050 places, middle 0.35, range 0.04
to 3.19, maximum 8.39, 66 as high as the real 5.72). The Tibesti outline
fits in 10,717 places (middle 0.32, range 0.04 to 3.12, maximum 9.35) and
8,512 of them are as high as the real 0.13: an ordinary quiet outline in
this grid, in the part of the country this network hears worst. The pooled
ranges outline fits in only 14 other places (middle 1.39, range 1.12 to
3.50, maximum 3.54), none as high as the real 4.02. Same-size random sets
drawn from the inland land, matched band by band on elevation, get a middle figure of 1.59 against the rest (95 %
range 1.27 to 1.94, maximum 2.29), and matched on 2-degree latitude band a
middle of 3.59 (3.16 to 4.00, maximum 4.34), against the real coast's 10.91:
land of the coast's height, and land at the coast's latitudes, is busier
than average but nowhere near the coast. Fake range sets get middles of 0.71
elevation-matched (bands above 600 m merged, because the non-range land has
too few cells above 1000 m to draw from) (0.64 to 0.78, maximum 0.84) and 2.91 latitude-matched
(2.64 to 3.19, maximum 3.46) against the real 4.02, and latitude-matched
fake Akhdars a middle of 4.52 (3.89 to 5.22, maximum 5.74) against the real
6.55; none of any 2,000 reaches the real figure. Same-size random sets of
cells under 600 m drawn as fake high grounds get a middle of 1.02 (0.94 to
1.09, maximum 1.15), and 1,981 of 2,000 are as high as the real high
ground's 0.93: the pooled height null is exactly what chance sets do.
Same-size patches drawn from the interior itself, as fake coasts, get a
middle of 0.29 (0.24 to 0.34, maximum 0.39), and none is as high as the real
coast. Range and maximum are reported separately throughout.

**Second network.** FLASHMAP ground strokes on quarter-degree cells,
2019-2025, lat/lon read as south-west cell corners, repeat the test on the
same cells and years (`second.py`), with the same coast, interior, range and
sea definitions at the coarser centres. The coast gets 8.63 times the
interior in FLASHMAP against WGLC 28.35 on the same cells and years: the
direction is the same and the size is not, because FLASHMAP hears the
southern interior's late-summer storms that WGLC mostly misses. The coast
against its sea is 0.56 in both networks, with the same seasonal shape
(spring near level, autumn the sea's). Akhdar gets 6.65 against WGLC 19.57
and Nafusa 6.48 against 20.52, the same shrinkage; the Tibesti gets 1.82
against WGLC 0.77, ahead of the interior in the network that hears it, with
its lead in summer (2.23) and nothing in winter. The pooled ranges get 4.96
against 13.59. Mean height at least 600 m, the coarsest band the
quarter-degree cells support well, gets 1.85 against 1.05, leading in summer
(3.15) and trailing in winter (0.24) in both. The two networks rank the
2,367 quarter-degree cells alike (rank correlation 0.77), both put the
busiest cell on the north-eastern coast (FLASHMAP centre 32.625 N, 22.875 E;
WGLC 32.375 N, 15.125 E), and both put the north ahead of the south, while
disagreeing on how far ahead (quality.md). Where they disagree is the scale
in the south, and every southern ratio in this file should be read with that
disagreement attached.

**What could mislead.**

- **The interior is defined by latitude and height, not by sand.** It is
  inland cells south of 29 N under 600 m, which includes the Fezzan oases,
  the Hamada and the south-western plateau fringe, and excludes the northern
  desert south of the coast. The coast against all the rest (10.91) and the
  fake controls are the checks that do not depend on that choice.
- **The range boxes are not the ranges alone.** The Akhdar box holds coast
  cells and the Benghazi plain's edge; the Nafusa box holds the Jefara
  fringe; the Tibesti box is only the Libyan part of a massif centred in
  Chad, cut by the border. The elevation floor in each box is what keeps
  them ranges rather than rectangles.
- **Coast and sea cells are part land, part sea.** A coast cell holds some
  sea and an adjacent sea cell holds some shore, which pulls the land-sea
  ratio towards level; the true step at the shoreline is likely sharper than
  0.80, in the same direction. On quarter-degree cells both networks give
  0.56, where the mixing is worse, not better, so the step is real.
- **The south is under-heard, and summer with it.** WGLC has 0.10 times
  FLASHMAP's ground strokes at 19-24 N and 0.11-0.24 of them from July to
  September (quality.md). The Tibesti, high-ground and summer figures are
  shown, not leaned on; the second network is the check, and it reverses the
  Tibesti and the pooled height figure.
- **Elevation is a cell mean, from a surface model.** A cell of mean 600 m
  contains valleys and ridges; the highest sampled point is 2,204 m. Nothing
  here can see a single peak, mast or slope.

Elevation: Copernicus DEM GLO-90, European Space Agency, free to use with
attribution,
https://spacedata.copernicus.eu/collections/copernicus-digital-elevation-model .
`elevation.csv` gives, for each of the 14,812 centre-inside cells, the share
of sampled points that are above sea level and the mean, 90th percentile and
highest elevation of those points from the DEM, 144 sampled points to a
cell. 296 cells have a share under 0.99, mostly on the coast, and 14 coastal
cells have no sampled point above sea level and are recorded with mean
elevation 0. FLASHMAP: https://zenodo.org/records/18925362 .
