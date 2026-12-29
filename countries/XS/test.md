# Somaliland: what does lightning prefer?
Cells are about 28 by 27 km, so this can only see things 30 km wide or more: a mountain, a coast, a big town. Single masts need single strokes.

**Method:** for the five largest towns and the highest mountain, take the land cells within 25 km and compare strokes per km² with the land cells 50 to 150 km away. 1.00 means no different. Every row is run in two independent world networks, on 2019-2025. The range (95 %) comes from resampling the seven years (`tools/around.py`). The places were picked for size and height before their figures were seen, but after the map had been looked at.

| Place | Network | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|---|
| Hargeisa | FLASHMAP | 3 | 2.57 | 76 | 1.95 | 1.31 | 1.19-1.43 | 6 of 7 |
| Hargeisa | WGLC | 3 | 0.109 | 76 | 0.101 | 1.08 | 0.86-1.39 | 2 of 7 |
| Burao | FLASHMAP | 4 | 0.881 | 76 | 1.05 | 0.84 | 0.74-0.94 | 1 of 7 |
| Burao | WGLC | 4 | 0.0493 | 76 | 0.0687 | 0.72 | 0.58-0.92 | 1 of 7 |
| Borama | FLASHMAP | 3 | 4.09 | 79 | 2.63 | 1.56 | 1.45-1.66 | 7 of 7 |
| Borama | WGLC | 3 | 0.206 | 79 | 0.138 | 1.49 | 1.27-1.71 | 7 of 7 |
| Berbera | FLASHMAP | 2 | 0.423 | 46 | 1.56 | 0.27 | 0.16-0.41 | 0 of 7 |
| Berbera | WGLC | 2 | 0.032 | 46 | 0.0833 | 0.38 | 0.15-0.76 | 1 of 7 |
| Erigavo | FLASHMAP | 1 | 2.2 | 59 | 0.878 | 2.51 | 2.06-2.92 | 7 of 7 |
| Erigavo | WGLC | 1 | 0.0583 | 59 | 0.0526 | 1.11 | 0.85-1.53 | 5 of 7 |
| Shimbiris (highest mountain) | FLASHMAP | 4 | 3.55 | 46 | 0.878 | 4.04 | 3.19-5.07 | 7 of 7 |
| Shimbiris (highest mountain) | WGLC | 4 | 0.104 | 46 | 0.0511 | 2.04 | 1.61-2.51 | 7 of 7 |

**The control, and it decides the reading.** Lightning changes from place to place with no town or mountain there. So the same circles were laid round every land cell and every corner between cells (`tools/moved.py`). Places overlap, so they are not that many separate trials. The last column counts places as far from 1 on the same side.

| Place | Network | Times the land around | Places tried | Middle | 95 % between | Lowest and highest | As far from 1, same side |
|---|---|---|---|---|---|---|---|
| Hargeisa | FLASHMAP | 1.314 | 454 | 0.82 | 0.29-2.45 | 0.141-6.85 | 82 |
| Hargeisa | WGLC | 1.080 | 454 | 0.92 | 0.41-1.91 | 0.253-3.07 | 143 |
| Burao | FLASHMAP | 0.836 | 454 | 0.82 | 0.29-2.45 | 0.141-6.85 | 235 |
| Burao | WGLC | 0.717 | 454 | 0.92 | 0.41-1.91 | 0.253-3.07 | 98 |
| Borama | FLASHMAP | 1.558 | 454 | 0.82 | 0.29-2.45 | 0.141-6.85 | 59 |
| Borama | WGLC | 1.485 | 454 | 0.92 | 0.41-1.91 | 0.253-3.07 | 35 |
| Berbera | FLASHMAP | 0.271 | 454 | 0.82 | 0.29-2.45 | 0.141-6.85 | 9 |
| Berbera | WGLC | 0.385 | 454 | 0.92 | 0.41-1.91 | 0.253-3.07 | 8 |
| Erigavo | FLASHMAP | 2.510 | 454 | 0.82 | 0.29-2.45 | 0.141-6.85 | 11 |
| Erigavo | WGLC | 1.107 | 454 | 0.92 | 0.41-1.91 | 0.253-3.07 | 128 |
| Shimbiris (highest mountain) | FLASHMAP | 4.044 | 454 | 0.82 | 0.29-2.45 | 0.141-6.85 | 2 |
| Shimbiris (highest mountain) | WGLC | 2.043 | 454 | 0.92 | 0.41-1.91 | 0.253-3.07 | 7 |

The towns together: the mean of the ratios against the mean for as many random places, 1,000 times.

| Group | Network | Mean of times the land around | Middle of 1,000 random groups | 95 % between | Random groups as far from 1, same side |
|---|---|---|---|---|---|
| The five towns | FLASHMAP | 1.30 | 0.95 | 0.63-1.90 | 122 of 1000 |
| The five towns | WGLC | 0.95 | 0.96 | 0.69-1.42 | 484 of 1000 |

**The coast.** The land within 50 km of the sea against the other land within 100 km of that strip, then the same strip moved to the inland places it fits.

| Place | Network | Times the land around | Places tried | Middle | 95 % between | Lowest and highest | As far from 1, same side |
|---|---|---|---|---|---|---|---|
| The coast | FLASHMAP | 0.610 | 20 | 0.78 | 0.67-1.01 | 0.649-1.04 | 0 |
| The coast | WGLC | 0.688 | 20 | 0.92 | 0.76-0.98 | 0.746-0.98 | 0 |

**Reading:**
- **The highest mountain gets more: likely.** Shimbiris has 4.04 times the strokes of the land around it, and 2.04 times in the second network, above 1 in all seven years in both. Only 2 and 7 of 454 places do as much. Six places were tried, so this is not a fluke of picking one, but it is one mountain.
- **Erigavo's figure is the same mountain.** The town lies about 20 km away. It has 2.51 times the land around it in FLASHMAP and 1.11 in WGLC.
- **Towns: not shown.** The five together have 1.30 and 0.95 times the strokes around them. 122 and 484 random groups in 1,000 do as much.
- **The coast is darker than the land just behind it:** 0.61 and 0.69 times, lower than all 20 inland places the strip fits. Berbera, on the coast, is low for the same reason (0.27 and 0.38). But the coast is not the darkest land: of the 92 cells more than 150 km inland, 89 are as dark in FLASHMAP and 57 in WGLC. So the bright band is the mountains between the coast and the plateau.
- **Masts could not be tested.** That needs single strokes.

**What could mislead:**
- **WGLC hears little here,** one stroke for every sixteen, so its rows rest on few strokes.
- **One to four cells per place,** and a centre can sit near a cell's edge.
- **Twenty places for the coast strip overlap heavily.** They are worth far fewer separate trials.
- **Seven years.**

Town centres and the summit: typed in by hand, to a hundredth of a degree. FLASHMAP: CC BY 4.0, https://zenodo.org/records/18925362 . WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 . Borders: Natural Earth, public domain.
