# Croatia: does lightning prefer the Dinaric high ground, the Adriatic coast, or the islands?

**Answer:** the coast and the islands, in autumn and winter; the high ground, a
little, and mostly in the north. The 86 coast cells get 1.68 times the inland pooled
(range 1.46-1.97), 1.90 as a mean of yearly ratios, ahead in 16 of 16 years — but the
lead is seasonal: 3.78 in autumn and 5.30 in winter, and 1.15, near level, in summer.
The 24 island cells get 1.19 times the mainland coast cells pooled (1.11-1.29), 1.20
as a mean of yearly ratios, ahead in 12 of 16 years, most in winter (1.56). In 77
paired land-sea cells the land gets 1.03 times the sea beside it, inside the
label-swap chance range, so the storms live over sea, islands and coast alike and
fade inland, as in Bosnia and Herzegovina, Albania and Montenegro. The Dinaric high
ground leads band by band against the low land (at least 1000 m cells 1.62 times the
under-200 m land, stepping down 1.38, 1.44, 1.33), and pooled at least 700 m against
everything lower is 1.22 (range 1.18-1.28), ahead in 16 of 16 years; it holds north of
44.5 N (1.33) and not south of it (0.92). A second network repeats the coast result. At
its coarser cells the high ground shows no lead over the year in either network (1.02 in
both), so the high-ground result rests on one network.

**Method:** the 633 cells of the grid are grouped by their mean elevation
(`elevation.csv`, from the Copernicus DEM; see below), each band shown separately so a
pooled "mountains" figure cannot hide where an effect lives. Only 10 cells average at
least 1000 m and none 1500 m, so the top band is at least 1000 m and the pooled high
ground is at least 700 m. Coast cells (86, land cells with a sea cell among their four
neighbours, sea being cells inside no country outline in the repo border file, fixed
in `test.py` in advance) are compared with the inland cells; island cells (24, land
cells outside the largest connected land component) with the 62 mainland coast cells.
Each comparison is pooled and as a mean of yearly ratios, because grouping can flip a
result. Land against sea is paired, each coast cell with the sea cell two cells
south-west where that cell is sea and no sea cell used twice, and chance is swapping
the land and sea labels inside the pairs. No two bands overlap, so no stroke is
counted twice. The ranges (95 %) come from resampling whole years, and separately
whole months, 2,000 times. Strokes arrive in storms, so single strokes are not
independent; with monthly data the year and the month are the clusters that can be
resampled. That is the monthly-data adaptation of resampling whole storm days, and
both ranges are shown. Three questions, all picked before any figures were looked at:
the Dinaric high ground against the low land, the Adriatic coast against the inland
and the sea beside it, and the islands against the mainland coast. The data is a count
per month and cell of about 9 km, so masts cannot be tested; the minimum feature these
cells can show is a mountain range, a coastline or a large island. `test.py` does all
of it. The numbers per km² are about two times too low (quality.md); the ratios do not
depend on that.

| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |
|---|---|---|---|---|---|---|---|
| At least 1000 m | 10 | 1.69 | 313 | 1.04 | 1.62 | 1.46-1.79 | 1.38-1.90 |
| 700 to 1000 m | 67 | 1.44 | 313 | 1.04 | 1.38 | 1.30-1.48 | 1.19-1.62 |
| 500 to 700 m | 59 | 1.50 | 313 | 1.04 | 1.44 | 1.33-1.57 | 1.27-1.63 |
| 200 to 500 m | 184 | 1.39 | 313 | 1.04 | 1.33 | 1.23-1.43 | 1.22-1.46 |
| **At least 700 m, pooled, against under 700 m** | 77 | 1.47 | 556 | 1.21 | 1.22 | 1.18-1.28 | 1.08-1.36 |
| At least 700 m, June to August | 77 | 0.75 | 556 | 0.71 | 1.06 | 0.95-1.18 | 0.91-1.20 |
| At least 700 m, September to November | 77 | 0.39 | 556 | 0.24 | 1.61 | 1.37-1.80 | 1.35-1.86 |
| At least 700 m, December to February | 77 | 0.09 | 556 | 0.05 | 1.73 | 1.50-2.04 | 1.47-2.03 |
| At least 700 m, March to May | 77 | 0.24 | 556 | 0.20 | 1.20 | 0.86-1.53 | 0.83-1.56 |
| Adriatic Sea coast cells against the inland | 86 | 1.91 | 547 | 1.13 | 1.68 | 1.46-1.97 | 1.42-2.00 |
| Coast against the inland, June to August | 86 | 0.80 | 547 | 0.70 | 1.15 | 0.90-1.45 | 0.91-1.41 |
| Coast against the inland, September to November | 86 | 0.72 | 547 | 0.19 | 3.78 | 3.30-4.31 | 3.21-4.47 |
| Coast against the inland, December to February | 86 | 0.19 | 547 | 0.04 | 5.30 | 4.49-6.69 | 4.31-6.52 |
| Coast against the inland, March to May | 86 | 0.19 | 547 | 0.21 | 0.92 | 0.73-1.25 | 0.74-1.30 |
| Island cells against mainland coast cells | 24 | 2.15 | 62 | 1.81 | 1.19 | 1.11-1.29 | 1.08-1.30 |
| Islands against mainland coast, June to August | 24 | 0.84 | 62 | 0.79 | 1.07 | 0.93-1.20 | 0.90-1.23 |
| Islands against mainland coast, September to November | 24 | 0.87 | 62 | 0.66 | 1.32 | 1.17-1.51 | 1.15-1.53 |
| Islands against mainland coast, December to February | 24 | 0.26 | 62 | 0.17 | 1.56 | 1.31-1.95 | 1.26-1.88 |
| Islands against mainland coast, March to May | 24 | 0.18 | 62 | 0.20 | 0.93 | 0.69-1.28 | 0.68-1.32 |

The coast is the large effect. The 86 coast cells hold 232,881 counted strokes on
13.8 % of the area, mean elevation 268 m against an inland mean of 319 m. Pooled 1.68
and mean-of-yearly 1.90 differ because the early years, when the network heard little
inland, had the largest ratios; both are shown. The lead holds in both period halves
(1.83 in 2010-2017, 1.59 in 2018-2025) and is a northern and central story: 1.82
north of 44.5 N against 1.05 in the south, where the inland is the busy Dinaric
hinterland behind Dubrovnik. But in the 77 land-sea pairs the land gets 1.03 times
the sea beside it (mean pair ratio 1.04, land ahead in 40 of 77 pairs), inside the
swapped-label chance range (middle 1.00, 95 % range 0.95 to 1.05, maximum 1.07; 177
of 2,000 swaps are as high). An Australia-sized land lead (about 2.1 times the sea)
would have given a summed land density of about 298 strokes per km2 a year over the
pairs, against 146.71 counted, so the level land-sea result is measured, not missing.
The pattern is a fade from sea to inland in autumn and winter, not a coast effect
alone — the same reading as Bosnia and Herzegovina (land/sea 1.04), Albania (0.88)
and Montenegro.

The islands sit on that fade, a step further out. Their 1.19 pooled lead over the
mainland coast holds in both period halves (1.16 and 1.21) and is southern: 1.30
south of 44.5 N against 0.94 in the north, where the Kvarner islands face a busy
mainland coast. Island cells average 214 m against 289 m for the mainland coast, so
height does not explain the lead. Greece's islands showed the same winter-led shape
(2.77 times the mainland in winter there, 1.56 here).

The high ground's lead is real but modest. Every band from 200 m up beats the 313
under-200 m cells, and pooled at least 700 m is 1.22, 1.30 as a mean of yearly
ratios, ahead in 16 of 16 years and in both period halves (1.24 and 1.21), holding
159,467 counted strokes on 12.2 % of the area. An Azerbaijan-sized high-ground lead
(2.87 times the lower land) would have put about 373,000 counted strokes on the high
cells, against the 159,467 counted, so a large mountain effect is ruled out and a
small one is measured. Season by season the pooled lead is near level in summer
(1.06) and largest in autumn (1.61) and winter (1.73) — the opposite of the summer
mountain peak in Armenia and Azerbaijan, and the same seasonal turn as Montenegro,
Albania and Greece in the same Dinaric and Hellenic ranges. Geographically it is
northern: 1.33 north of 44.5 N, 0.92 in the south, where the high cells stand behind
the busy coast.

**Compared with chance.** The coast cells' outline and the island cells' outline are
scattered along the whole Adriatic frontage and fit nowhere else inside the country
outline, so the moved-outline control cannot be run here; that is stated rather than
forced. The fake controls carry the chance test instead. Same-size random sets of
inland cells under 500 m, the coast cells' own low band, drawn as fake coasts get a
middle figure of 1.00, a 95 % range of 0.95 to 1.04 and a maximum of 1.07, and none
of the 2,000 fake coasts is as high as the real coast's 1.68. Same-size random sets
of mainland coast cells under 500 m drawn as fake islands get a middle figure of
1.00, a 95 % range of 0.95 to 1.04 and a maximum of 1.07, and none of the 2,000 fake
islands is as high as the real islands' 1.19. Range and maximum are reported
separately throughout. The high cells' outline is not moved; the band-by-band
gradient, the seasons, the years-above-1 count, the sensitivity splits and the second
network are the test there.

**Second network.** FLASHMAP ground strokes on quarter-degree cells, 2019-2025,
lat/lon read as south-west cell corners, repeat the test on the same cells and years
(`second.py`). Quarter-degree cells merge small islands with the mainland coast, so
the second network can repeat the coast, not the islands separately:
coast and island cells (land share under 0.85, 7 cells) 1.40 against WGLC 1.48 all
year, 2.91 against 3.17 in autumn, 3.88 against 3.81 in winter, level in summer in
both (1.00 against 1.05); high cells 1.02 against WGLC 1.02 all year, so no lead
at this cell size in either (10 cells, against 77 on the finer grid), with the same
seasonal shape (autumn 1.48 against 1.42, spring below 1 in both). The two networks
rank the 105 quarter-degree cells alike (rank correlation 0.98).

**What could mislead.**

- **The islands are 24 cells.** Small islands narrower than a cell are missed or
  merged into sea cells (quality.md), so the island figure is about the large
  islands the grid can see — Krk, Cres, Pag, Brač, Hvar, Korčula and their neighbours
  at cell scale — not every islet. The lead is modest and its ranges are shown.
- **Coast, islands and height are tangled.** Coast cells are lower than the inland
  and island cells lower than the mainland coast, and the south is busier than the
  north in autumn and winter; the fake coasts and fake islands matched on elevation,
  the land-sea pairs and the north/south splits are the controls for that.
- **Elevation is a cell mean.** A cell of mean 700 m contains valleys and ridges; the
  busiest cell (42.6 N, 18.1 E, in the south near Dubrovnik) has mean elevation
  282 m. Only 10 cells average at least 1000 m, so that band is shown but rests on
  little. Nothing here can see a single peak, mast or slope.

Elevation: Copernicus DEM GLO-90, European Space Agency, free to use with attribution,
https://spacedata.copernicus.eu/collections/copernicus-digital-elevation-model .
`elevation.csv` gives, for each grid cell, the share of sampled points that are land
and the mean, 90th percentile and highest elevation of those points from the DEM;
sampled points above sea level count as land and the sea surface is out. The highest
sampled point is 1,801 m; Dinara, at 1,831 m, falls between samples. FLASHMAP:
https://zenodo.org/records/18925362 .
