# Australia: what does lightning prefer?
Two questions: does the land get more lightning than the sea next to it, and do the big cities stand out? Cells are about 28 by 25 km, so only things 30 km wide or more can be seen.

**Land and sea.** skyecraft92 set up this test for the second map ([their write-up](second-map/test.md)): half-degree squares wholly on land, each paired with a square wholly off it, on the same latitude and at most two squares away. Chance is found by swapping land and sea at random inside the pairs, 10,000 times. Here it is repeated on this map's network, and on the other network in the same and in earlier years (`land_sea.py`):

| Network and years | Pairs | Land, strokes per km² a year | Sea | Land for one at sea | 95 % of chance | Highest of 10,000 | By year |
|---|---|---|---|---|---|---|---|
| FLASHMAP 2019-2025 | 84 | 6.61 | 2.79 | **2.37** | 0.75-1.33 | 1.67 | 1.76 to 2.86 |
| WGLC 2019-2025 | 84 | 1.32 | 0.64 | **2.06** | 0.79-1.26 | 1.50 | 1.64 to 2.59 |
| WGLC 2010-2018 | 84 | 1.10 | 0.55 | **1.98** | 0.80-1.25 | 1.52 | 1.72 to 2.68 |

**Cities.** **Method:** for each city, take the land cells within 25 km and compare strokes per km² with the land cells 50 to 150 km away. 1.00 means no different. Every row is run in two independent world networks, on 2019-2025. The range (95 %) comes from resampling the seven years (`tools/around.py`). The places were picked for size before their figures were seen.

| Place | Network | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|---|
| Sydney | FLASHMAP | 1 | 3.17 | 54 | 4.16 | 0.76 | 0.61-0.93 | 2 of 7 |
| Sydney | WGLC | 1 | 0.663 | 54 | 0.749 | 0.88 | 0.61-1.28 | 3 of 7 |
| Melbourne | FLASHMAP | 3 | 0.714 | 85 | 0.929 | 0.77 | 0.66-0.91 | 1 of 7 |
| Melbourne | WGLC | 3 | 0.0614 | 85 | 0.0834 | 0.74 | 0.49-0.95 | 2 of 7 |
| Brisbane | FLASHMAP | 4 | 7.81 | 52 | 6.9 | 1.13 | 0.98-1.28 | 5 of 7 |
| Brisbane | WGLC | 4 | 1.25 | 52 | 1.08 | 1.16 | 0.94-1.43 | 4 of 7 |
| Perth | FLASHMAP | 2 | 0.465 | 57 | 0.943 | 0.49 | 0.30-0.73 | 1 of 7 |
| Perth | WGLC | 2 | 0.0313 | 57 | 0.0819 | 0.38 | 0.14-0.52 | 0 of 7 |
| Adelaide | FLASHMAP | 2 | 0.91 | 67 | 0.695 | 1.31 | 0.80-1.80 | 3 of 7 |
| Adelaide | WGLC | 2 | 0.158 | 67 | 0.102 | 1.56 | 0.86-2.46 | 4 of 7 |
| Darwin | FLASHMAP | 2 | 21.8 | 41 | 25.1 | 0.87 | 0.75-1.02 | 1 of 7 |
| Darwin | WGLC | 2 | 5.61 | 41 | 5.54 | 1.01 | 0.88-1.21 | 3 of 7 |
| Canberra | FLASHMAP | 3 | 2.25 | 90 | 2.44 | 0.92 | 0.71-1.16 | 2 of 7 |
| Canberra | WGLC | 3 | 0.222 | 90 | 0.259 | 0.86 | 0.64-1.00 | 2 of 7 |

**The control, and it decides the reading.** Lightning changes from place to place with no city there. So the same circles were laid round every land cell of the country and every corner between cells (`tools/moved.py`). Places overlap, so they are not that many separate trials. The last column counts places as far from 1 on the same side.

| Place | Network | Times the land around | Places tried | Middle | 95 % between | Lowest and highest | As far from 1, same side |
|---|---|---|---|---|---|---|---|
| Sydney | FLASHMAP | 0.762 | 22128 | 0.97 | 0.61-1.38 | 0.029-2.56 | 2158 |
| Sydney | WGLC | 0.885 | 22128 | 0.96 | 0.58-1.45 | 0.061-3.55 | 7358 |
| Melbourne | FLASHMAP | 0.769 | 22128 | 0.97 | 0.61-1.38 | 0.029-2.56 | 2288 |
| Melbourne | WGLC | 0.736 | 22128 | 0.96 | 0.58-1.45 | 0.061-3.55 | 2548 |
| Brisbane | FLASHMAP | 1.133 | 22128 | 0.97 | 0.61-1.38 | 0.029-2.56 | 4188 |
| Brisbane | WGLC | 1.159 | 22128 | 0.96 | 0.58-1.45 | 0.061-3.55 | 4035 |
| Perth | FLASHMAP | 0.494 | 22128 | 0.97 | 0.61-1.38 | 0.029-2.56 | 253 |
| Perth | WGLC | 0.383 | 22128 | 0.96 | 0.58-1.45 | 0.061-3.55 | 89 |
| Adelaide | FLASHMAP | 1.309 | 22128 | 0.97 | 0.61-1.38 | 0.029-2.56 | 1035 |
| Adelaide | WGLC | 1.557 | 22128 | 0.96 | 0.58-1.45 | 0.061-3.55 | 240 |
| Darwin | FLASHMAP | 0.870 | 22128 | 0.97 | 0.61-1.38 | 0.029-2.56 | 5722 |
| Darwin | WGLC | 1.012 | 22128 | 0.96 | 0.58-1.45 | 0.061-3.55 | 9046 |
| Canberra | FLASHMAP | 0.920 | 22128 | 0.97 | 0.61-1.38 | 0.029-2.56 | 8216 |
| Canberra | WGLC | 0.858 | 22128 | 0.96 | 0.58-1.45 | 0.061-3.55 | 6245 |

And for the groups: the mean of the ratios against the mean for as many random places in the country, 1,000 times.

| Group | Network | Mean of times the land around | Middle of 1,000 random groups | 95 % between | Random groups as far from 1, same side |
|---|---|---|---|---|---|
| All seven cities together | FLASHMAP | 0.89 | 0.98 | 0.84-1.15 | 122 of 1000 |
| All seven cities together | WGLC | 0.94 | 0.98 | 0.82-1.18 | 314 of 1000 |

**The coast against the inland** could not be tested this way: the strip of coast cells fits nowhere inland, and most inland cells have as little lightning as the coast does on average, because the south and the middle are dark.

**Can the grids see a mast?** No. skyecraft92 tried it with ten broadcast masts of 200 m and more: 1.02 times chance, and 92 % of the moved points stay in the same cell. Single strokes are needed.

**Reading:**
- **Land gets about twice the lightning of the sea beside it: shown.** 2.4 and 2.1 to 1 in the two networks, 2.0 to 1 in the earlier years, above 1.6 in every single year, and far outside anything 10,000 random swaps gave.
- **Cities: not shown.** The seven together have 0.89 and 0.94 times the strokes around them. Random groups have 0.98.
- **Perth is low: a hint.** 0.49 and 0.38 times the land around. Only 1 in 100 places here is as low, and 4 in 1,000 in WGLC. But seven cities were tried, and Perth sits on a dark coast with brighter land inland, so this is hardly about the city.
- **Adelaide is high in both** (1.31 and 1.56), but in only three and four of seven years.

**What could mislead:**
- **It does not show why land gets more.** Ground that heats up by day is the usual explanation; this test does not separate causes.
- **Neighbouring pairs are not independent:** one storm covers several. The range by chance is therefore too narrow. The size of the difference and its return every year are the stronger evidence.
- **Networks may hear land and sea differently.** Two networks give the same answer, but both are heard through the same kind of radio signal.
- **"Sea" means outside the project's simplified coastline,** so a few of those squares hold slivers of land or small islands.
- **One to four cells per city.** Sydney has one.
- **The way of grouping matters.** A first version pooled all the cities' cells before dividing. It gave 1.16 and 1.28, which only 10 and 1 of 1,000 random groups reached. That came from Darwin and Brisbane, which lie in stormy regions and outweighed the rest. The mean of the seven ratios, used here, treats each city the same.

City centres: typed in by hand, to a hundredth of a degree. FLASHMAP: CC BY 4.0, https://zenodo.org/records/18925362 . WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
