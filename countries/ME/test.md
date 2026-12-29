# Montenegro: what does lightning prefer?
Montenegro rises from the Adriatic to 2,534 m in about 50 km, and it is one of Europe's stormiest coasts. The data is a number per month and 9 km cell, 2010-2025, so masts cannot be tested here. Mountains and coast can: do the high cells get more lightning than the low land, do coastal cells get more than inland, and does the answer change with the season? Summer storms build over the mountains; autumn and winter storms come off the sea. The seasons are tested separately as well as together.

**Method:** the 151 cells of the grid are grouped by their mean land elevation (`elevation.csv`, from the Copernicus DEM; see below), and coastal cells (part sea, land share under 99 %) are compared with inland cells. Strokes per km² in each band are compared with the lowest band, and each band is shown separately so a pooled "mountains" figure cannot hide where an effect lives. No two bands overlap, so no stroke is counted twice. The ranges (95 %) come from resampling whole years, and separately whole months, 2,000 times. Strokes arrive in storms, so single strokes are not independent; with monthly data the year and the month are the clusters that can be resampled. That is the monthly-data adaptation of resampling whole storm days, and both ranges are shown. `test.py` does all of it. The numbers per km² are about two times too low (quality.md); the ratios do not depend on that.

| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |
|---|---|---|---|---|---|---|---|
| At least 1500 m | 16 | 1.81 | 11 | 2.47 | 0.73 | 0.59-0.89 | 0.57-0.92 |
| 1000 to 1500 m | 73 | 1.81 | 11 | 2.47 | 0.73 | 0.60-0.90 | 0.59-0.91 |
| 500 to 1000 m | 41 | 2.78 | 11 | 2.47 | 1.12 | 1.03-1.23 | 1.01-1.26 |
| 200 to 500 m | 10 | 3.64 | 11 | 2.47 | 1.47 | 1.36-1.58 | 1.35-1.62 |
| **At least 1000 m, pooled, against under 1000 m** | 89 | 1.81 | 62 | 2.87 | 0.63 | 0.53-0.75 | 0.52-0.74 |
| At least 1000 m, June to August | 89 | 1.20 | 62 | 1.08 | 1.11 | 0.92-1.37 | 0.95-1.33 |
| At least 1000 m, September to November | 89 | 0.23 | 62 | 0.95 | 0.25 | 0.20-0.30 | 0.19-0.33 |
| At least 1000 m, December to February | 89 | 0.14 | 62 | 0.44 | 0.33 | 0.19-0.49 | 0.19-0.50 |
| At least 1000 m, March to May | 89 | 0.23 | 62 | 0.39 | 0.59 | 0.42-0.73 | 0.41-0.73 |
| Coastal cells (part sea) against inland cells | 10 | 4.22 | 141 | 2.10 | 2.00 | 1.74-2.30 | 1.67-2.40 |
| Coastal against inland, June to August | 10 | 1.17 | 141 | 1.15 | 1.01 | 0.73-1.32 | 0.75-1.30 |
| Coastal against inland, September to November | 10 | 1.80 | 141 | 0.44 | 4.11 | 3.59-4.56 | 3.41-4.80 |
| Coastal against inland, December to February | 10 | 0.77 | 141 | 0.23 | 3.30 | 2.53-4.64 | 2.52-4.71 |

**Reading:** over the whole year the high mountains get *less* lightning than the low land, not more: cells of at least 1000 m mean elevation get 0.63 times the cells under 1000 m, and the busiest band is the low hills, 200 to 500 m, at 1.47 times the lowest land. That is not a lack of data. The 89 high cells hold 47 % of the grid's strokes on 59 % of its area, about 233,000 counted strokes; if they matched the low land's rate they would hold about 370,000. The ranges rule out a year-round mountain lead.

The seasons explain it. From June to August the high cells get 1.11 times the low land, range including 1.00: summer mountain storms roughly hold their own, no clear lead in this data, which under-weights summer (quality.md). From September to November the high cells get only 0.25 times, and in winter 0.33 times, while coastal cells get 4.11 times inland in autumn and 3.30 times in winter, and exactly inland's rate in summer (1.01). Autumn and winter storms come off the Adriatic and strike the coast and low hills first; the high interior is quiet then. Cyprus showed the same reversal in milder form (coast 1.38 in winter, mountains 1.60 in summer); Montenegro's coast effect is far stronger.

**Compared with chance.** The outline of the 10 coastal cells was moved to every other place it fits inside the country outline, and each place was compared with the rest of the country in the same way. It fits in 21 other places; those get 0.66 to 1.98 times the rest, middle 0.75. The real coast, at 2.00, is higher than all of them. The 200 to 500 m outline fits in 31 other places, middle 0.88, highest 1.75, with one place as high as the real 1.70. The high cells are most of Montenegro, so their outline fits nowhere else and cannot be moved; the seasonal split is the test there, the same cells in different months.

**The same with a second network.** Added in review (`second.py`). FLASHMAP counts ground strokes with another network (Vaisala GLD360) on cells of a quarter degree, about 28 km. Three source cells of this data fit exactly in one of them, so both were put on the same cells and the same years, 2019-2025.

| Cells | Season | Cells | Other cells | FLASHMAP | Range | WGLC, same cells and years | Range |
|---|---|---|---|---|---|---|---|
| Mean height at least 1000 m, against lower | All year | 15 | 7 | 0.66 | 0.57-0.78 | 0.65 | 0.58-0.72 |
| Mean height at least 1000 m, against lower | June to August | 15 | 7 | 0.97 | 0.74-1.38 | 1.08 | 0.89-1.32 |
| Mean height at least 1000 m, against lower | September to November | 15 | 7 | 0.29 | 0.25-0.35 | 0.30 | 0.25-0.35 |
| Mean height at least 1000 m, against lower | December to February | 15 | 7 | 0.39 | 0.22-0.53 | 0.41 | 0.24-0.56 |
| Mean height at least 1000 m, against lower | March to May | 15 | 7 | 0.51 | 0.34-0.82 | 0.56 | 0.38-0.86 |
| Coastal (part sea), against inland | All year | 2 | 20 | 1.81 | 1.62-2.09 | 2.02 | 1.87-2.22 |
| Coastal (part sea), against inland | June to August | 2 | 20 | 1.12 | 0.85-1.37 | 1.04 | 0.87-1.20 |
| Coastal (part sea), against inland | September to November | 2 | 20 | 3.94 | 3.43-4.43 | 4.29 | 3.60-4.88 |
| Coastal (part sea), against inland | December to February | 2 | 20 | 3.14 | 2.23-6.06 | 3.18 | 2.15-6.36 |
| Coastal (part sea), against inland | March to May | 2 | 20 | 1.94 | 1.23-2.95 | 1.96 | 1.14-2.98 |

The two networks agree closely, season by season. The coast gets about four times the inland rate in autumn and three times in winter, and no more than inland in summer; the high mountains get about a third of the lower land's rate in autumn and hold their own in summer. The two rank the 23 cells almost alike (rank correlation 0.96). Only two of these cells are coastal, so the ranges, which cover the difference between years, do not cover the luck of the place.

**What could mislead:**
- **This network under-weights summer** (quality.md). The summer mountain figure of 1.11 is measured with the data at its weakest; the second network gives 0.97 (0.74-1.38), so there is no summer lead to speak of. The autumn coastal lead is measured where the data is strongest.
- **Elevation is a cell mean.** A cell of mean 1000 m contains valleys and ridges; the busiest cell (42.3 N, 18.8 E, above the Bay of Kotor) has mean elevation 986 m and contains ground up to about 1,800 m. Nothing here can see a single peak, mast or slope.
- **Coastal cells are part sea.** Their strokes are divided by the whole cell area, sea included, so the coastal lead is, if anything, understated per km² of land. Radio waves also travel better over water, so a network may hear coastal strokes more easily; that could add to the autumn and winter coastal lead, but it cannot explain why the lead vanishes in summer.
- **Edge cells hold neighbours' strokes** (quality.md), and the outline is simplified. The coast test cells are on the Adriatic edge, so some of their strokes fell over the sea or in Croatia; the seasonal reversal is not explained by that.
- Cloud and ground strokes are not separated. Nothing was tested about masts, towers or the ground itself; the cells are far too coarse.

Elevation: Copernicus DEM GLO-30, European Space Agency, free to use with attribution, https://spacedata.copernicus.eu/collections/copernicus-digital-elevation-model . `elevation.csv` gives, for each grid cell, the share of land and the mean, 90th percentile and highest land elevation from the DEM, sampled every 300 m. The highest sampled point is 2,461 m; Montenegro's highest peak, Zla Kolata, is 2,534 m and falls between samples. FLASHMAP: https://zenodo.org/records/18925362 .
