# Australia: lightning and the land/sea boundary
Tested 2026-12-28 on nine years of native 0.5° WGLC monthly stroke densities. Run `python3 countries/AU/second-map/test.py` (same archive/cache as fetch.py). Fixed random seed 20261228.

**Mast sensitivity control, first:** ten listed Australian civil broadcast structures of 200 m or more (Prestons 224 m, Dalby 219 m, Sydney Channel 7/10 216 m, Delahey 215 m, Dalwallinu 213 m, Saint George 207 m, Mount Dandenong 205 m, Brisbane Channel 10 202 m, Horsham 201 m, Wagin 200 m; [source list](https://en.wikipedia.org/wiki/List_of_tallest_structures_in_Australia)). Coordinates are public listed site locations; commissioning/operating dates over the whole archive were not independently verified. Site sample is exploratory, not exhaustive.

Compare mean native cell density at those sites with the same density field shifted 3–8 km in random directions relative to the sites (equivalently shift the site sampling points in the opposite direction), 10,000 trials. Observed 0.4154 strokes/km²/year vs mean null 0.4092; ratio **1.015**. Central 95% of shifted densities relative to observed: 0.925–1.025. 91.76% of shifted samples stay in the same native cell. **No detectable mast-scale effect; the positive control cannot resolve it.** This is not evidence against mast attraction. Do not test smaller features or use regridded display cells as independent observations.

**Broad geographic contrast:** compare native cells with all 25 subcell centres inside the Australian boundary against nearby native cells with zero centres inside the boundary, within the same latitude and 1–2 cells away. Restrict to 39.75°S–12.25°S to avoid neighbouring countries and use each cell once. This operational land/sea proxy can still include slivers of coast or small islands; it is not a fine coastline survey. Compare to 10,000 random within-pair land/sea label swaps, keeping density values intact.

| Native-scale test | Result |
|---|---:|
| Distinct paired land and sea cells | 84 pairs |
| Annual mean land-cell density (strokes/km²/year) | 1.278 |
| Annual mean sea-proxy density | 0.666 |
| Land/sea ratio | **1.918** |
| Random label-swap ratio, central 95% | 0.811–1.238 |
| Ratio across individual years | 1.705–2.553 |

**Interpretation:** a broad land/sea contrast is visible at the native scale, consistent across the nine years. The label swaps are a descriptive chance benchmark, not a formal significance test (spatial correlations and unequal exposure to weather/sensors violate independent pairs). This does not establish a causal effect of the coastline, geology or conductivity. The mast control failed at kilometre scale; no finer-ground conclusion is justified. Level 5 is proposed for completing and documenting both the control and the broad-scale test, subject to maintainer acceptance given the coarse native measurements.

Source density: Kaplan & Lau (2019), [PANGAEA.904253](https://doi.org/10.1594/PANGAEA.904253), CC BY 4.0. Border: Natural Earth via the repository.
