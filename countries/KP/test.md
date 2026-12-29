# North Korea: what does lightning prefer?
Cells are about 28 by 21 km, so this can only see things 30 km wide or more: big cities and mountains.

**Method:** for each city and mountain, take the land cells within 25 km and compare strokes per km² with the land cells 50 to 150 km away. 1.00 means no different. Every row is run in two independent world networks, on 2019-2025. The range (95 %) comes from resampling the seven years (`tools/around.py`). The places were picked for size and height before their figures were seen.

| Place | Network | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|---|
| Pyongyang | FLASHMAP | 4 | 1.84 | 72 | 1.85 | 0.99 | 0.86-1.13 | 4 of 7 |
| Pyongyang | WGLC | 4 | 0.102 | 72 | 0.118 | 0.87 | 0.62-1.13 | 2 of 7 |
| Hamhung | FLASHMAP | 2 | 0.989 | 79 | 1.18 | 0.84 | 0.56-1.10 | 2 of 7 |
| Hamhung | WGLC | 2 | 0.0621 | 79 | 0.0678 | 0.92 | 0.47-1.52 | 3 of 7 |
| Chongjin | FLASHMAP | 3 | 0.554 | 65 | 1.01 | 0.55 | 0.36-0.89 | 1 of 7 |
| Chongjin | WGLC | 3 | 0.0317 | 65 | 0.0472 | 0.67 | 0.28-1.39 | 1 of 7 |
| Nampo | FLASHMAP | 4 | 1.65 | 53 | 2.03 | 0.82 | 0.66-0.94 | 1 of 7 |
| Nampo | WGLC | 4 | 0.124 | 53 | 0.127 | 0.98 | 0.61-1.29 | 2 of 7 |
| Wonsan | FLASHMAP | 2 | 0.538 | 77 | 1.39 | 0.39 | 0.19-0.73 | 1 of 7 |
| Wonsan | WGLC | 2 | 0.0394 | 77 | 0.0869 | 0.45 | 0.13-0.99 | 1 of 7 |
| Sinuiju | FLASHMAP | 3 | 2.5 | 75 | 2.17 | 1.15 | 0.92-1.38 | 6 of 7 |
| Sinuiju | WGLC | 3 | 0.131 | 75 | 0.103 | 1.26 | 1.00-1.56 | 5 of 7 |
| Paektu | FLASHMAP | 4 | 1.27 | 106 | 1.23 | 1.03 | 0.89-1.17 | 4 of 7 |
| Paektu | WGLC | 4 | 0.0699 | 106 | 0.053 | 1.32 | 0.98-1.61 | 4 of 7 |
| Kwanmobong | FLASHMAP | 4 | 0.835 | 75 | 1.06 | 0.79 | 0.66-0.99 | 2 of 7 |
| Kwanmobong | WGLC | 4 | 0.0376 | 75 | 0.0498 | 0.75 | 0.59-0.95 | 1 of 7 |
| Puksubaeksan | FLASHMAP | 4 | 0.592 | 84 | 1.06 | 0.56 | 0.39-0.79 | 1 of 7 |
| Puksubaeksan | WGLC | 4 | 0.0269 | 84 | 0.0561 | 0.48 | 0.23-0.85 | 1 of 7 |
| Myohyangsan | FLASHMAP | 4 | 1.93 | 92 | 1.58 | 1.22 | 0.97-1.53 | 6 of 7 |
| Myohyangsan | WGLC | 4 | 0.128 | 92 | 0.0842 | 1.52 | 0.90-2.28 | 4 of 7 |
| Kumgangsan | FLASHMAP | 2 | 0.916 | 54 | 1.25 | 0.73 | 0.59-0.86 | 0 of 7 |
| Kumgangsan | WGLC | 2 | 0.0578 | 54 | 0.0761 | 0.76 | 0.44-1.05 | 1 of 7 |

**The control, and it decides the reading.** Lightning changes from place to place with no city or mountain there. So the same circles were laid round every land cell of the country and every corner between cells (`tools/moved.py`). Places overlap, so they are not that many separate trials. The last column counts places as far from 1 on the same side.

| Place | Network | Times the land around | Places tried | Middle | 95 % between | Lowest and highest | As far from 1, same side |
|---|---|---|---|---|---|---|---|
| Pyongyang | FLASHMAP | 0.993 | 424 | 0.92 | 0.44-1.52 | 0.355-2.37 | 281 |
| Pyongyang | WGLC | 0.865 | 424 | 0.87 | 0.42-1.98 | 0.325-2.82 | 208 |
| Hamhung | FLASHMAP | 0.836 | 424 | 0.92 | 0.44-1.52 | 0.355-2.37 | 162 |
| Hamhung | WGLC | 0.915 | 424 | 0.87 | 0.42-1.98 | 0.325-2.82 | 236 |
| Chongjin | FLASHMAP | 0.547 | 424 | 0.92 | 0.44-1.52 | 0.355-2.37 | 37 |
| Chongjin | WGLC | 0.672 | 424 | 0.87 | 0.42-1.98 | 0.325-2.82 | 90 |
| Nampo | FLASHMAP | 0.816 | 424 | 0.92 | 0.44-1.52 | 0.355-2.37 | 148 |
| Nampo | WGLC | 0.978 | 424 | 0.87 | 0.42-1.98 | 0.325-2.82 | 279 |
| Wonsan | FLASHMAP | 0.388 | 424 | 0.92 | 0.44-1.52 | 0.355-2.37 | 1 |
| Wonsan | WGLC | 0.454 | 424 | 0.87 | 0.42-1.98 | 0.325-2.82 | 16 |
| Sinuiju | FLASHMAP | 1.152 | 424 | 0.92 | 0.44-1.52 | 0.355-2.37 | 62 |
| Sinuiju | WGLC | 1.262 | 424 | 0.87 | 0.42-1.98 | 0.325-2.82 | 52 |
| Paektu | FLASHMAP | 1.032 | 424 | 0.92 | 0.44-1.52 | 0.355-2.37 | 118 |
| Paektu | WGLC | 1.318 | 424 | 0.87 | 0.42-1.98 | 0.325-2.82 | 41 |
| Kwanmobong | FLASHMAP | 0.787 | 424 | 0.92 | 0.44-1.52 | 0.355-2.37 | 129 |
| Kwanmobong | WGLC | 0.755 | 424 | 0.87 | 0.42-1.98 | 0.325-2.82 | 140 |
| Puksubaeksan | FLASHMAP | 0.556 | 424 | 0.92 | 0.44-1.52 | 0.355-2.37 | 39 |
| Puksubaeksan | WGLC | 0.479 | 424 | 0.87 | 0.42-1.98 | 0.325-2.82 | 18 |
| Myohyangsan | FLASHMAP | 1.223 | 424 | 0.92 | 0.44-1.52 | 0.355-2.37 | 48 |
| Myohyangsan | WGLC | 1.519 | 424 | 0.87 | 0.42-1.98 | 0.325-2.82 | 22 |
| Kumgangsan | FLASHMAP | 0.735 | 424 | 0.92 | 0.44-1.52 | 0.355-2.37 | 106 |
| Kumgangsan | WGLC | 0.760 | 424 | 0.87 | 0.42-1.98 | 0.325-2.82 | 141 |

And for the groups: the mean of the ratios against the mean for as many random places in the country, 1,000 times.

| Group | Network | Mean of times the land around | Middle of 1,000 random groups | 95 % between | Random groups as far from 1, same side |
|---|---|---|---|---|---|
| All six cities together | FLASHMAP | 0.79 | 0.92 | 0.72-1.18 | 117 of 1000 |
| All six cities together | WGLC | 0.86 | 0.91 | 0.69-1.29 | 359 of 1000 |
| All five mountains together | FLASHMAP | 0.87 | 0.92 | 0.69-1.22 | 342 of 1000 |
| All five mountains together | WGLC | 0.97 | 0.90 | 0.66-1.38 | 649 of 1000 |

**Reading:**
- **Wonsan is low: a hint.** 0.39 and 0.45 times the land around it. Only 1 of 424 places is as low here, and 16 in WGLC. Eleven places were tried. Wonsan lies on the east coast, and the other two cities there (Hamhung and Chongjin) are below 1 as well, so this looks like the dark east coast and not the city.
- **Cities: not shown.** The six together have 0.79 and 0.86 times the strokes around them. 117 and 359 random groups in 1,000 are as low.
- **Mountains: not shown.** The five together have 0.87 and 0.97; random groups have 0.92 and 0.90. Paektu, the highest, is 1.03 and 1.32. Myohyangsan is the highest of the five (1.22 and 1.52), but 48 and 22 of 424 places do as much.
- **The coast could not be tested.** The coast strip fits nowhere inland.
- **Masts could not be tested.** That needs single strokes.

**What could mislead:**
- **WGLC hears little here,** so its rows rest on few strokes.
- **Two to four cells per place,** and a centre can sit near a cell's edge.
- **Seven years,** with a few very big storm days.
- **Much of the land around the border places is in China or South Korea.** Both networks cover it the same way.

City centres and summits: typed in by hand, to a hundredth of a degree. FLASHMAP: CC BY 4.0, https://zenodo.org/records/18925362 . WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
