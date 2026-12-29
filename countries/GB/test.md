# United Kingdom: what does lightning prefer?
This covers the whole country with cells of about 28 by 16 km, so it can only see things 30 km wide or more. [The second map's test](second-map/test.md), by skyecraft92, asked about five tall masts with single strokes.

**Method:** for each city, and for the highest ground of five hill areas, take the land cells within 25 km and compare strokes per km² with the land cells 50 to 150 km away. 1.00 means no different. Every row is run in two independent world networks, on 2019-2025. The range (95 %) comes from resampling the seven years (`tools/around.py`). The places were picked for size and height before their figures were seen.

| Place | Network | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|---|
| London | FLASHMAP | 6 | 0.173 | 83 | 0.161 | 1.07 | 0.82-1.35 | 3 of 7 |
| London | WGLC | 6 | 0.0484 | 83 | 0.041 | 1.18 | 0.86-1.75 | 4 of 7 |
| Birmingham | FLASHMAP | 6 | 0.164 | 125 | 0.137 | 1.20 | 0.97-1.33 | 5 of 7 |
| Birmingham | WGLC | 6 | 0.0493 | 125 | 0.0451 | 1.09 | 0.77-1.34 | 4 of 7 |
| Manchester | FLASHMAP | 4 | 0.125 | 107 | 0.121 | 1.04 | 0.76-1.30 | 3 of 7 |
| Manchester | WGLC | 4 | 0.048 | 107 | 0.0359 | 1.34 | 1.04-1.46 | 5 of 7 |
| Leeds | FLASHMAP | 5 | 0.0887 | 97 | 0.126 | 0.70 | 0.47-1.04 | 1 of 7 |
| Leeds | WGLC | 5 | 0.0228 | 97 | 0.0391 | 0.58 | 0.37-0.76 | 1 of 7 |
| Newcastle | FLASHMAP | 5 | 0.0829 | 72 | 0.0913 | 0.91 | 0.25-1.44 | 2 of 7 |
| Newcastle | WGLC | 5 | 0.0245 | 72 | 0.0252 | 0.98 | 0.22-1.78 | 2 of 7 |
| Bristol | FLASHMAP | 4 | 0.109 | 99 | 0.121 | 0.90 | 0.55-1.38 | 2 of 7 |
| Bristol | WGLC | 4 | 0.021 | 99 | 0.0334 | 0.63 | 0.40-1.01 | 2 of 7 |
| Glasgow | FLASHMAP | 4 | 0.0414 | 99 | 0.0642 | 0.65 | 0.32-1.15 | 1 of 7 |
| Glasgow | WGLC | 4 | 0.0136 | 99 | 0.0232 | 0.59 | 0.41-0.75 | 1 of 7 |
| Belfast | FLASHMAP | 3 | 0.0237 | 71 | 0.0479 | 0.50 | 0.23-0.77 | 1 of 7 |
| Belfast | WGLC | 3 | 0.00824 | 71 | 0.0198 | 0.42 | 0.12-0.66 | 0 of 7 |
| Ben Nevis | FLASHMAP | 6 | 0.0695 | 92 | 0.0688 | 1.01 | 0.26-1.99 | 2 of 7 |
| Ben Nevis | WGLC | 6 | 0.0337 | 92 | 0.0275 | 1.23 | 0.25-2.33 | 3 of 7 |
| Scafell Pike (Lake District) | FLASHMAP | 5 | 0.0939 | 96 | 0.0844 | 1.11 | 0.69-1.65 | 4 of 7 |
| Scafell Pike (Lake District) | WGLC | 5 | 0.031 | 96 | 0.0249 | 1.25 | 0.61-2.15 | 4 of 7 |
| Snowdon | FLASHMAP | 2 | 0.0704 | 61 | 0.112 | 0.63 | 0.39-0.98 | 3 of 7 |
| Snowdon | WGLC | 2 | 0.0269 | 61 | 0.0378 | 0.71 | 0.33-1.33 | 3 of 7 |
| Kinder Scout (Peak District) | FLASHMAP | 3 | 0.106 | 120 | 0.134 | 0.80 | 0.50-1.13 | 2 of 7 |
| Kinder Scout (Peak District) | WGLC | 3 | 0.0306 | 120 | 0.0436 | 0.70 | 0.40-1.29 | 2 of 7 |
| Pen y Fan (Brecon Beacons) | FLASHMAP | 3 | 0.0577 | 90 | 0.114 | 0.51 | 0.38-0.68 | 1 of 7 |
| Pen y Fan (Brecon Beacons) | WGLC | 3 | 0.0171 | 90 | 0.0318 | 0.54 | 0.33-0.83 | 1 of 7 |

**The control, and it decides the reading.** Lightning changes from place to place with no city or summit there. So the same circles were laid round every land cell of the country and every corner between cells (`tools/moved.py`). Places overlap, so they are not that many separate trials. The last column counts places as far from 1 on the same side.

| Place | Network | Times the land around | Places tried | Middle | 95 % between | Lowest and highest | As far from 1, same side |
|---|---|---|---|---|---|---|---|
| London | FLASHMAP | 1.075 | 1054 | 0.89 | 0.45-1.80 | 0.258-2.45 | 307 |
| London | WGLC | 1.179 | 1054 | 0.89 | 0.36-1.93 | 0.180-5.00 | 241 |
| Birmingham | FLASHMAP | 1.198 | 1054 | 0.89 | 0.45-1.80 | 0.258-2.45 | 198 |
| Birmingham | WGLC | 1.094 | 1054 | 0.89 | 0.36-1.93 | 0.180-5.00 | 315 |
| Manchester | FLASHMAP | 1.037 | 1054 | 0.89 | 0.45-1.80 | 0.258-2.45 | 349 |
| Manchester | WGLC | 1.339 | 1054 | 0.89 | 0.36-1.93 | 0.180-5.00 | 139 |
| Leeds | FLASHMAP | 0.701 | 1054 | 0.89 | 0.45-1.80 | 0.258-2.45 | 250 |
| Leeds | WGLC | 0.584 | 1054 | 0.89 | 0.36-1.93 | 0.180-5.00 | 194 |
| Newcastle | FLASHMAP | 0.907 | 1054 | 0.89 | 0.45-1.80 | 0.258-2.45 | 551 |
| Newcastle | WGLC | 0.975 | 1054 | 0.89 | 0.36-1.93 | 0.180-5.00 | 625 |
| Bristol | FLASHMAP | 0.899 | 1054 | 0.89 | 0.45-1.80 | 0.258-2.45 | 531 |
| Bristol | WGLC | 0.631 | 1054 | 0.89 | 0.36-1.93 | 0.180-5.00 | 249 |
| Glasgow | FLASHMAP | 0.646 | 1054 | 0.89 | 0.45-1.80 | 0.258-2.45 | 170 |
| Glasgow | WGLC | 0.587 | 1054 | 0.89 | 0.36-1.93 | 0.180-5.00 | 196 |
| Belfast | FLASHMAP | 0.495 | 1054 | 0.89 | 0.45-1.80 | 0.258-2.45 | 48 |
| Belfast | WGLC | 0.416 | 1054 | 0.89 | 0.36-1.93 | 0.180-5.00 | 46 |
| Ben Nevis | FLASHMAP | 1.011 | 1054 | 0.89 | 0.45-1.80 | 0.258-2.45 | 378 |
| Ben Nevis | WGLC | 1.227 | 1054 | 0.89 | 0.36-1.93 | 0.180-5.00 | 200 |
| Scafell Pike (Lake District) | FLASHMAP | 1.113 | 1054 | 0.89 | 0.45-1.80 | 0.258-2.45 | 259 |
| Scafell Pike (Lake District) | WGLC | 1.246 | 1054 | 0.89 | 0.36-1.93 | 0.180-5.00 | 187 |
| Snowdon | FLASHMAP | 0.631 | 1054 | 0.89 | 0.45-1.80 | 0.258-2.45 | 151 |
| Snowdon | WGLC | 0.712 | 1054 | 0.89 | 0.36-1.93 | 0.180-5.00 | 332 |
| Kinder Scout (Peak District) | FLASHMAP | 0.796 | 1054 | 0.89 | 0.45-1.80 | 0.258-2.45 | 383 |
| Kinder Scout (Peak District) | WGLC | 0.702 | 1054 | 0.89 | 0.36-1.93 | 0.180-5.00 | 313 |
| Pen y Fan (Brecon Beacons) | FLASHMAP | 0.508 | 1054 | 0.89 | 0.45-1.80 | 0.258-2.45 | 52 |
| Pen y Fan (Brecon Beacons) | WGLC | 0.537 | 1054 | 0.89 | 0.36-1.93 | 0.180-5.00 | 149 |

And for the groups: the mean of the ratios against the mean for as many random places in the country, 1,000 times.

| Group | Network | Mean of times the land around | Middle of 1,000 random groups | 95 % between | Random groups as far from 1, same side |
|---|---|---|---|---|---|
| All eight cities together | FLASHMAP | 0.87 | 0.93 | 0.74-1.21 | 273 of 1000 |
| All eight cities together | WGLC | 0.85 | 0.92 | 0.70-1.33 | 284 of 1000 |
| All five summits together | FLASHMAP | 0.81 | 0.93 | 0.67-1.26 | 197 of 1000 |
| All five summits together | WGLC | 0.88 | 0.92 | 0.62-1.36 | 418 of 1000 |

**Reading:**
- **Cities: not shown.** The eight together have 0.87 and 0.85 times the strokes around them. Random groups have 0.93 and 0.92.
- **High ground: not shown.** The five together have 0.81 and 0.88; random groups 0.93 and 0.92.
- **Belfast and the Brecon Beacons are low** (0.50 and 0.51 here, 0.42 and 0.54 in WGLC). About 5 in 100 places are as low (14 in 100 for the Beacons in WGLC), and thirteen were tried, so chance is enough.
- **The coast could not be tested.** No place in the country is more than 150 km from the sea, so the coast strip fits nowhere inland.
- **Masts: undecided.** skyecraft92's test was run again from a fresh download and gave the same figures: 0 to 16 strokes near each mast, too few to say anything.
- What the map does show is plain: far more lightning in the south-east half than in the north and west. This test does not say why.

**What could mislead:**
- **Few strokes.** A place has a few hundred in seven years, often from a handful of days.
- **Two to six cells per place,** and a centre can sit near a cell's edge.
- **The two networks weigh west and east differently** (`quality.md`). Comparing with land at most 150 km away limits that.

City centres and summits: typed in by hand, to a hundredth of a degree. FLASHMAP: CC BY 4.0, https://zenodo.org/records/18925362 . WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
