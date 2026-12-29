# Cyprus: what does lightning prefer?
The Troodos mountains rise to 1,952 m in the middle of the island. The data is a number per month and 9 km cell, 2010-2025, so masts cannot be tested here. Mountains can: do the high cells get more lightning than the low land, and does the answer change with the season? Cyprus lightning is mostly winter storms off the sea, with summer storms over the mountains, so the seasons are tested separately as well as together.

**Method:** the 53 cells of the grid are grouped by their mean land elevation (`elevation.csv`, from the Copernicus DEM; see below). Strokes per km² in each band are compared with the lowest band, and each band is shown separately so a pooled "mountains" figure cannot hide where an effect lives. No two bands overlap, so no stroke is counted twice. The ranges (95 %) come from resampling whole years, and separately whole months, 2,000 times. Strokes arrive in storms, so single strokes are not independent; with monthly data the year and the month are the clusters that can be resampled. That is the monthly-data adaptation of resampling whole storm days, and both ranges are shown. `test.py` does all of it. The numbers per km² are about two times too low (quality.md); the ratios do not depend on that.

| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |
|---|---|---|---|---|---|---|---|
| At least 1000 m | 2 | 0.74 | 13 | 0.68 | 1.09 | 0.73-1.61 | 0.80-1.48 |
| 500 to 1000 m | 14 | 0.69 | 13 | 0.68 | 1.01 | 0.81-1.27 | 0.84-1.20 |
| 200 to 500 m | 24 | 0.72 | 13 | 0.68 | 1.05 | 0.94-1.17 | 0.96-1.15 |
| **At least 500 m (the Troodos cells), pooled** | 16 | 0.70 | 37 | 0.70 | 0.99 | 0.82-1.19 | 0.85-1.16 |
| At least 500 m, November to February | 16 | 0.32 | 37 | 0.44 | 0.73 | 0.64-0.82 | 0.65-0.82 |
| At least 500 m, March to June | 16 | 0.19 | 37 | 0.15 | 1.26 | 0.93-1.78 | 0.94-1.71 |
| At least 500 m, July to October | 16 | 0.19 | 37 | 0.12 | 1.60 | 1.27-2.04 | 1.27-2.12 |
| Coastal cells (part sea) against inland cells | 13 | 0.77 | 40 | 0.68 | 1.13 | 1.00-1.26 | 1.00-1.26 |
| Coastal against inland, November to February | 13 | 0.51 | 40 | 0.37 | 1.38 | 1.25-1.53 | 1.24-1.53 |
| Coastal against inland, July to October | 13 | 0.12 | 40 | 0.15 | 0.80 | 0.61-1.02 | 0.63-0.98 |

**Reading:** over the whole year the mountains get no more lightning than the low land: 0.99 times, and no elevation band stands out. That null result is not a lack of data. The 16 high cells hold 30 % of the grid's strokes on 30 % of its area, about 18,000 counted strokes; an effect of 1.5 times, far smaller than Lake Maracaibo's 3.87 in Venezuela, would have put about 27,000 there. The ranges rule out a year-round mountain effect much above 1.2 times.

The seasons cancel each other out. From November to February, when most Cyprus lightning falls, the high cells get only 0.73 times the low land, and coastal cells get 1.38 times inland cells: winter storms come off the sea and strike the coast first. From July to October the pattern turns around: the high cells get 1.60 times the low land. That is the summer mountain storms. Both seasonal ranges stay clear of 1.00 under year and month resampling. March to June, 1.26, is in between and its range includes 1.00.

**Compared with chance.** The outline of the 16 high cells was moved to every other place it fits inside the country outline, and each place was compared with the rest of the country in the same way. Cyprus is small and the Troodos outline is large, so it fits in only 5 other places. Those get 0.99 to 1.38 times the rest, middle 1.10; the Troodos itself, at 0.99, is the lowest of the six. So there is no year-round mountain effect to explain, and the chance test is weak here simply because the island is small. The seasonal split is the result, and it does not rest on the outline: it is the same cells in different months.

**The same with a second network.** Added in review (`second.py`). FLASHMAP counts ground strokes with another network (Vaisala GLD360) on cells of a quarter degree, about 28 km. Three source cells of this data fit exactly in one of them, so both were put on the same cells and the same years, 2019-2025.

| Cells | Season | Cells | Other cells | FLASHMAP | Range | WGLC, same cells and years | Range |
|---|---|---|---|---|---|---|---|
| Mean height at least 500 m, against lower | All year | 2 | 6 | 1.08 | 0.78-1.33 | 0.86 | 0.65-1.08 |
| Mean height at least 500 m, against lower | November to February | 2 | 6 | 0.76 | 0.58-0.97 | 0.74 | 0.54-0.99 |
| Mean height at least 500 m, against lower | March to June | 2 | 6 | 1.16 | 0.70-1.77 | 0.72 | 0.42-1.33 |
| Mean height at least 500 m, against lower | July to October | 2 | 6 | 1.71 | 1.43-2.05 | 1.68 | 1.21-2.08 |
| Coastal (part sea), against inland | All year | 5 | 3 | 0.99 | 0.88-1.18 | 1.13 | 0.97-1.38 |
| Coastal (part sea), against inland | November to February | 5 | 3 | 1.28 | 1.12-1.51 | 1.36 | 1.07-1.72 |
| Coastal (part sea), against inland | March to June | 5 | 3 | 0.87 | 0.58-1.17 | 0.97 | 0.73-1.18 |
| Coastal (part sea), against inland | July to October | 5 | 3 | 0.71 | 0.46-1.05 | 0.71 | 0.46-1.10 |

The second network finds the same turn of the seasons, at nearly the same size: the mountains get 1.71 times the lower land from July to October and 0.76 times from November to February, and the coast 1.28 times inland in winter. Over the whole year neither finds a mountain or a coast effect. These are only eight cells, two of them high, so the sizes are rough; the agreement on direction is what counts.

**What could mislead:**
- **This network under-weights summer** (quality.md). The July-to-October mountain lead of 1.60 is measured with the data at its weakest; the second network gives nearly the same (1.71), but on two high cells only. The direction fits what is known about Cyprus: studies report thunderstorm days peaking in December over Troodos and the south coast, with summer convection over the mountains.
- **Elevation is a cell mean.** A cell of mean 500 m contains valleys and ridges; the two cells of at least 1000 m mean contain the highest ground. Nothing here can see a single peak, mast or slope.
- **The outline leaves out the north** (quality.md), including the Kyrenia range. The test is about the Troodos and the land inside the outline, not the whole island.
- **Coastal cells are part sea.** Their strokes are divided by the whole cell area, sea included, so the coastal lead in winter is, if anything, understated per km² of land. Radio waves also travel better over water, so a network may hear coastal strokes more easily; that could add to the winter coastal lead, but it cannot explain why the lead reverses in summer.
- Cloud and ground strokes are not separated. Nothing was tested about masts, towers or the ground itself; the cells are far too coarse.

Elevation: Copernicus DEM GLO-30, European Space Agency, free to use with attribution, https://spacedata.copernicus.eu/collections/copernicus-digital-elevation-model . `elevation.csv` gives, for each grid cell, the share of land and the mean, 90th percentile and highest land elevation from the DEM, sampled every 300 m. The highest sampled point is 1,951 m, Mount Olympus. FLASHMAP: https://zenodo.org/records/18925362 .
