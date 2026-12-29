# Belgium: what does lightning prefer?
Two tests at two scales. This one covers the whole country with cells of about 28 by 18 km, so it can only see things 30 km wide or more. [The other](second-map/test.md), by skyecraft92, uses single strokes from Denmark's open service and asks about three tall masts.

**Method:** for each city, and for the highest ground (Signal de Botrange in the High Fens), take the land cells within 25 km and compare strokes per km² with the land cells 50 to 150 km away. 1.00 means no different. Every row is run in two independent world networks, on 2019-2025. The range (95 %) comes from resampling the seven years (`tools/around.py`). The places were picked for size and height before their figures were seen.

| Place | Network | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|---|
| Brussels | FLASHMAP | 3 | 0.472 | 112 | 0.501 | 0.94 | 0.68-1.26 | 2 of 7 |
| Brussels | WGLC | 3 | 0.179 | 112 | 0.177 | 1.02 | 0.81-1.24 | 3 of 7 |
| Antwerp | FLASHMAP | 5 | 0.531 | 97 | 0.5 | 1.06 | 0.79-1.26 | 4 of 7 |
| Antwerp | WGLC | 5 | 0.23 | 97 | 0.178 | 1.29 | 0.83-1.70 | 5 of 7 |
| Ghent | FLASHMAP | 4 | 0.324 | 87 | 0.445 | 0.73 | 0.54-0.99 | 1 of 7 |
| Ghent | WGLC | 4 | 0.118 | 87 | 0.154 | 0.77 | 0.45-1.19 | 1 of 7 |
| Liège | FLASHMAP | 3 | 0.655 | 128 | 0.62 | 1.06 | 0.59-1.50 | 2 of 7 |
| Liège | WGLC | 3 | 0.178 | 128 | 0.235 | 0.76 | 0.50-1.08 | 3 of 7 |
| Charleroi | FLASHMAP | 4 | 0.357 | 125 | 0.535 | 0.67 | 0.54-0.79 | 0 of 7 |
| Charleroi | WGLC | 4 | 0.131 | 125 | 0.183 | 0.72 | 0.52-0.92 | 2 of 7 |
| Signal de Botrange (High Fens) | FLASHMAP | 6 | 0.764 | 126 | 0.649 | 1.18 | 0.97-1.40 | 4 of 7 |
| Signal de Botrange (High Fens) | WGLC | 6 | 0.284 | 126 | 0.239 | 1.19 | 0.95-1.44 | 4 of 7 |

**The control, and it decides the reading.** Lightning changes from place to place with no city there. So the same circles were laid round every land cell of the country and every corner between cells (`tools/moved.py`). Places overlap, so they are not that many separate trials. The last column counts places as far from 1 on the same side.

| Place | Network | Times the land around | Places tried | Middle | 95 % between | Lowest and highest | As far from 1, same side |
|---|---|---|---|---|---|---|---|
| Brussels | FLASHMAP | 0.942 | 126 | 0.90 | 0.63-1.25 | 0.568-1.30 | 74 |
| Brussels | WGLC | 1.016 | 126 | 0.89 | 0.59-1.35 | 0.500-1.45 | 42 |
| Antwerp | FLASHMAP | 1.062 | 126 | 0.90 | 0.63-1.25 | 0.568-1.30 | 23 |
| Antwerp | WGLC | 1.293 | 126 | 0.89 | 0.59-1.35 | 0.500-1.45 | 6 |
| Ghent | FLASHMAP | 0.728 | 126 | 0.90 | 0.63-1.25 | 0.568-1.30 | 14 |
| Ghent | WGLC | 0.767 | 126 | 0.89 | 0.59-1.35 | 0.500-1.45 | 32 |
| Liège | FLASHMAP | 1.057 | 126 | 0.90 | 0.63-1.25 | 0.568-1.30 | 23 |
| Liège | WGLC | 0.757 | 126 | 0.89 | 0.59-1.35 | 0.500-1.45 | 30 |
| Charleroi | FLASHMAP | 0.668 | 126 | 0.90 | 0.63-1.25 | 0.568-1.30 | 5 |
| Charleroi | WGLC | 0.717 | 126 | 0.89 | 0.59-1.35 | 0.500-1.45 | 20 |
| Signal de Botrange (High Fens) | FLASHMAP | 1.177 | 126 | 0.90 | 0.63-1.25 | 0.568-1.30 | 7 |
| Signal de Botrange (High Fens) | WGLC | 1.186 | 126 | 0.89 | 0.59-1.35 | 0.500-1.45 | 13 |

And for the groups: the mean of the ratios against the mean for as many random places in the country, 1,000 times.

| Group | Network | Mean of times the land around | Middle of 1,000 random groups | 95 % between | Random groups as far from 1, same side |
|---|---|---|---|---|---|
| All five cities together | FLASHMAP | 0.89 | 0.91 | 0.79-1.04 | 391 of 1000 |
| All five cities together | WGLC | 0.91 | 0.92 | 0.75-1.09 | 467 of 1000 |

**Reading:**
- **Cities: not shown.** The five together have 0.89 and 0.91 times the strokes around them. Random groups of places have 0.91 and 0.92.
- **The High Fens: a hint at most.** 1.18 and 1.19 times the land around, but in only four of seven years, and 7 and 13 of 126 places do as much.
- **The coast: a hint that it gets less.** The land within 50 km of the sea has 0.79 times the strokes of the land behind it, in both networks. The strip of cells fits in only three places inland (0.89 to 1.18), so there is almost nothing to compare with. None of the 14 cells more than 150 km from the sea is as dark as the coast's average, in either network.
- **Masts: undecided.** skyecraft92's test was run again from a fresh download and gave the same figures. Near the 300 m mast at Sint-Pieters-Leeuw there are 12 strokes within 3 km where chance gives 5.9. That is one of six tries, and they rightly do not call it shown.

**What could mislead:**
- **Seven years with few, big storm days** (see `quality.md`).
- **Small country.** Much of the land around each city is in the next country, and the 126 places overlap heavily.
- **Three to six cells per place,** and a centre can sit near a cell's edge.

City centres: typed in by hand, to a hundredth of a degree. FLASHMAP: CC BY 4.0, https://zenodo.org/records/18925362 . WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
