# Spain, a second map: can it see masts?
By amsalejandro27, from [pull request #15](https://github.com/esaruoho/gamify-earth/pull/15). The test of the whole country is [here](../test.md).

First the control test: can this data see tall masts at all? Finland's
stroke-level data sees masts of 150 m or more at 8.3 times chance within
300 m. Spain's source is a 0.1 degree climatology grid, so the same test
was run at the only scale the data has: the grid cell.

**Method:** take every OpenStreetMap communication or monitoring mast/tower
in Spain with a stated height of 80-220 m (obvious height errors excluded),
one per 0.1 degree cell: 20 cells. Compare the mean May-October stroke
density of those cells with the same 20 points moved 0.2-0.5 degrees
(roughly 20-50 km) in random directions, keeping only landings inside the
Spain grid, repeated 20,000 times. 1.00 means no different from chance.

| Near | Times chance | Shift-null range (2.5-97.5 %) |
|---|---|---|
| **Masts/towers of 80 m or more, same 0.1 degree cell** | **0.90** | **0.79-1.02** |

Mean density was 0.200 strokes per km² per season in mast cells against
0.222 for the shifted points; 94 % of shifts scored at least as high as
the real mast cells.

**Reading:** no effect, and none should be expected. A mast that attracts
strokes within 300 m covers about 0.28 km²; a grid cell here is about
95 km². Even an eightfold excess inside that circle would raise the whole
cell by only about 2 %, far below the cell-to-cell variation of a
climatology that also undercounts weak strokes. The method cannot see
tall masts, so it cannot see anything smaller either: no claim about
faults, rivers, rock or soil is made from this grid.

**What would make the test possible:** stroke- or flash-level point data
for a full season, such as EUMETSAT MTG Lightning Imager flashes (needs a
Data Store account) or an open AEMET stroke archive if one appears. Then
the Finland test could be run as written, counting within 300 m against
the same strokes moved a few kilometres at random.

Masts: OpenStreetMap contributors, ODbL, queried 2026-12-28
(`man_made=mast|tower`, `tower:type=communication|monitoring`, height
80-220 m). Lightning: Kaplan & Lau WGLC / WWLLN, CC BY-SA 4.0.
