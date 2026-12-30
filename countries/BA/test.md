# Bosnia and Herzegovina: does lightning prefer the Dinaric high ground, or the short Adriatic coast at Neum?

**Answer:** the coast, in autumn and winter; the high ground, only a little, and only
against the low north. The 4 coast cells at Neum, the country's only sea coast, get
1.73 times the inland pooled (range 1.37-2.26), 2.44 as a mean of yearly ratios, ahead
in 14 of 16 years — but the lead is seasonal: 5.88 in autumn and 7.97 in winter, and
0.86, level, in summer. In 4 paired land-sea cells the land gets 1.04 times the sea
beside it, inside the label-swap chance range, so the storms live over sea and coast
alike and fade inland, as in Albania and Montenegro. The Dinaric high ground leads
band by band against the low land (at least 1500 m cells 1.46 times the under-200 m
land, stepping down 1.41, 1.45, 1.28), yet pooled at least 1000 m against everything
lower is only 1.07 (range 0.98-1.15), ahead in 11 of 16 years: the mid-height south
is as busy as the high ground, and the quiet land is the low north-west. A second
network repeats the coast result. At its coarser cells the high ground shows no lead in
either network (0.97 and 1.05, both ranges spanning 1).

**Method:** the 582 cells of the grid are grouped by their mean elevation
(`elevation.csv`, from the Copernicus DEM; see below), each band shown separately so a
pooled "mountains" figure cannot hide where an effect lives. Coast cells (4, land
cells with a sea cell among their four neighbours, sea being cells inside no country
outline in the repo border file, fixed in `test.py` in advance) are compared with the
inland cells, pooled and as a mean of yearly ratios, because grouping can flip a
result. Land against sea is paired, each coast cell with the sea cell two cells
south-west where that cell is sea and no sea cell used twice, and chance is swapping
the land and sea labels inside the pairs. No two bands overlap, so no stroke is
counted twice. The ranges (95 %) come from resampling whole years, and separately
whole months, 2,000 times. Strokes arrive in storms, so single strokes are not
independent; with monthly data the year and the month are the clusters that can be
resampled. That is the monthly-data adaptation of resampling whole storm days, and
both ranges are shown. Two questions, both picked before any figures were looked at:
the Dinaric high ground against the low land, and the Neum coast against the inland
and the sea beside it. The data is a count per month and cell of about 9 km, so masts
cannot be tested; the minimum feature these cells can show is a mountain range or a
coastline. `test.py` does all of it. The numbers per km² are about two times too low
(quality.md); the ratios do not depend on that.

| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |
|---|---|---|---|---|---|---|---|
| At least 1500 m | 2 | 1.95 | 73 | 1.34 | 1.46 | 1.24-1.71 | 1.15-1.78 |
| 1000 to 1500 m | 147 | 1.88 | 73 | 1.34 | 1.41 | 1.22-1.60 | 1.20-1.67 |
| 500 to 1000 m | 215 | 1.94 | 73 | 1.34 | 1.45 | 1.31-1.59 | 1.28-1.67 |
| 200 to 500 m | 145 | 1.71 | 73 | 1.34 | 1.28 | 1.17-1.39 | 1.17-1.40 |
| **At least 1000 m, pooled, against under 1000 m** | 149 | 1.88 | 433 | 1.76 | 1.07 | 0.98-1.15 | 0.97-1.17 |
| At least 1000 m, June to August | 149 | 1.23 | 433 | 1.13 | 1.09 | 1.00-1.18 | 0.97-1.22 |
| At least 1000 m, September to November | 149 | 0.25 | 433 | 0.21 | 1.16 | 0.86-1.46 | 0.85-1.46 |
| At least 1000 m, December to February | 149 | 0.06 | 433 | 0.05 | 1.26 | 0.75-1.52 | 0.80-1.52 |
| At least 1000 m, March to May | 149 | 0.34 | 433 | 0.36 | 0.93 | 0.73-1.10 | 0.72-1.09 |
| Adriatic Sea coast cells at Neum against the inland | 4 | 3.09 | 578 | 1.78 | 1.73 | 1.37-2.26 | 1.35-2.22 |
| Coast against the inland, June to August | 4 | 1.00 | 578 | 1.16 | 0.86 | 0.61-1.21 | 0.59-1.22 |
| Coast against the inland, September to November | 4 | 1.27 | 578 | 0.22 | 5.88 | 4.75-7.48 | 4.29-8.23 |
| Coast against the inland, December to February | 4 | 0.41 | 578 | 0.05 | 7.97 | 5.50-14.57 | 5.32-14.38 |
| Coast against the inland, March to May | 4 | 0.41 | 578 | 0.36 | 1.14 | 0.76-1.83 | 0.74-2.03 |

The high ground's lead is against the low land only. Every band from 200 m up beats
the 73 under-200 m cells, which are mostly the quiet north-west (the map's dark
corner), but the bands are level with each other: 500 to 1000 m cells are as busy as
1000 to 1500 m cells. So pooled high against pooled lower is 1.07, 1.04 as a mean of
yearly ratios, ahead in 11 of 16 years, holding 400,573 counted strokes on 25.8 % of
the area. That null is measured, not missing: an Azerbaijan-sized high-ground lead
(2.87 times the lower land) would have put about 1,076,000 counted strokes on the
high cells, against the 400,573 counted. Season by season the pooled lead is small
in summer (1.09), a little larger in autumn (1.16) and winter (1.26), and absent in
spring (0.93) — the opposite of Albania, where the high ground trails all year except
summer, and weaker than Montenegro's and Greece's seasonal turn in the same Dinaric
and Hellenic ranges.

The coast is the opposite shape: a small place with a large seasonal lead. The 4 Neum
cells hold 17,936 counted strokes on 0.7 % of the area, mean elevation 372 m against
an inland mean of 683 m. Pooled 1.73 and mean-of-yearly 2.44 differ because the early
years, when the network heard little inland, had the largest ratios; both are shown.
But in the 4 land-sea pairs the land gets 1.04 times the sea beside it (mean pair
ratio 1.04, land ahead in 2 of 4 pairs), inside the swapped-label chance range
(middle 1.01, 95 % range 0.95 to 1.06, maximum 1.06; 524 of 2,000 swaps are as high).
An Australia-sized land lead (about 2.1 times the sea) would have given a summed land
density of about 25.1 strokes per km2 a year over the pairs, against 12.36 counted,
so the level land-sea result is measured on these few cells, not missing. The pattern
is a fade from sea to inland in autumn and winter, not a coast effect alone — the
same reading as Albania (land/sea 0.88) and Montenegro.

**Compared with chance.** The outline of the 4 coast cells fits in 417 other places
inside the country outline; those get a middle figure of 1.01, a 95 % range of 0.49
to 1.51 and a maximum of 1.81, and only 2 of the 417 are as high as the real coast's
1.73. Same-size random sets of inland cells under 500 m, the coast cells' own low
band, drawn as fake coasts get a middle figure of 0.85, a 95 % range of 0.53 to 1.25
and a maximum of 1.63, and none of the 2,000 fake coasts is as high as the real
coast. The high cells' outline is not moved; the band-by-band gradient, the seasons,
the years-above-1 count and the second network are the test there.

**Second network.** FLASHMAP ground strokes on quarter-degree cells, 2019-2025,
lat/lon read as south-west cell corners, repeat the test on the same cells and years
(`second.py`): coast 1.71 against WGLC 1.72 all year, 5.05 against 4.79 in autumn,
6.89 against 6.91 in winter, level in summer in both (1.09 against 1.02); high cells
0.97 against WGLC 1.05 all year, with the same seasonal shape. The two networks rank
the 92 quarter-degree cells alike (rank correlation 0.98).

**What could mislead.**

- **The coast is 4 cells.** Neum's 20 km of coast is the whole sea frontage, so every
  coast figure rests on few cells and wide ranges; the seasonal lead is large enough
  to survive that, the land-sea level result is power-framed above, and the second
  network agrees. Nothing finer about the coast can be claimed from these cells.
- **The coast cells are low and the inland is higher.** 372 m against 683 m mean
  elevation, so coast against inland mixes the coast with height and with the
  south-east's generally busier storms; the fake coasts matched on elevation and the
  land-sea pairs are the controls for that.
- **Elevation is a cell mean.** A cell of mean 1000 m contains valleys and ridges; the
  busiest cell (42.7 N, 18.1 E, in the south near the coast) has mean elevation 351 m.
  Only 2 cells average at least 1500 m, so that band is shown but rests on little.
  Nothing here can see a single peak, mast or slope.

Elevation: Copernicus DEM GLO-90, European Space Agency, free to use with attribution,
https://spacedata.copernicus.eu/collections/copernicus-digital-elevation-model .
`elevation.csv` gives, for each grid cell, the share of sampled points that are land
and the mean, 90th percentile and highest elevation of those points from the DEM;
sampled points above sea level count as land and the sea surface is out. The highest
sampled point is 2,230 m; Maglić, at 2,386 m, falls between samples. FLASHMAP:
https://zenodo.org/records/18925362 .
