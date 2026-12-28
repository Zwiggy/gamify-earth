# Botswana: what does lightning prefer?
The data is a count per day in cells of about 28 km north to south and 25 to 26 km east to west, so it cannot see a mast. It can see things 30 km wide or more. So the test asks: do the Makgadikgadi salt pans, and Botswana's biggest towns, get a different amount of lightning from the land around them?

**Method:** for a pan, take the cells whose centre is on it and compare strokes per km² with the land cells within 100 km. The pans are not in Natural Earth's lakes; they are in its dry lake beds ("playas", 1:10 million, public domain), as two polygons: the western pan (Ntwetwe) and the eastern pan (Sua). Each is tested, and the two together. For a town, take the cells whose centre is within 25 km of the town centre and compare with the land cells 50 to 150 km away. 1.00 means no different. Land is any cell whose centre is in Botswana or a neighbouring country (South Africa, Namibia, Zimbabwe, Zambia, Angola) and not on a lake or a dry lake bed. The range (95 %) comes from resampling the seven years 2,000 times. `test.py` does all of it, on ground strokes 2019-2025, and then the same on WGLC (WWLLN network) as a second opinion.

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Makgadikgadi, western pan (Ntwetwe) | 2 | 5.11 | 46 | 5.81 | 0.88 | 0.71-1.06 | 2 of 7 |
| Makgadikgadi, eastern pan (Sua) | 4 | 5.64 | 65 | 6.25 | 0.90 | 0.82-1.02 | 1 of 7 |
| Makgadikgadi, both pans together | 6 | 5.46 | 86 | 6.22 | 0.88 | 0.79-0.99 | 1 of 7 |
| Lake Xau | 0 | - | - | - | - | - | - |
| Gaborone | 2 | 10.39 | 90 | 10.52 | 0.99 | 0.89-1.14 | 2 of 7 |
| Francistown | 2 | 5.92 | 90 | 5.77 | 1.03 | 0.85-1.18 | 3 of 7 |
| Maun | 3 | 7.49 | 84 | 7.04 | 1.06 | 0.91-1.23 | 4 of 7 |
| All three towns together | 7 | 7.85 | 264 | 7.77 | 1.01 | 0.96-1.06 | 4 of 7 |

**The same in WGLC**, on the same cells and years:

| Place (WGLC) | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Makgadikgadi, western pan (Ntwetwe) | 2 | 0.308 | 46 | 0.350 | 0.88 | 0.66-1.15 | 3 of 7 |
| Makgadikgadi, eastern pan (Sua) | 4 | 0.306 | 65 | 0.357 | 0.86 | 0.74-1.00 | 1 of 7 |
| Makgadikgadi, both pans together | 6 | 0.307 | 86 | 0.361 | 0.85 | 0.72-1.01 | 1 of 7 |
| Gaborone | 2 | 0.417 | 90 | 0.487 | 0.86 | 0.69-1.12 | 3 of 7 |
| Francistown | 2 | 0.269 | 90 | 0.278 | 0.97 | 0.72-1.24 | 3 of 7 |
| Maun | 3 | 0.478 | 84 | 0.464 | 1.03 | 0.89-1.20 | 3 of 7 |
| All three towns together | 7 | 0.401 | 264 | 0.408 | 0.98 | 0.91-1.08 | 3 of 7 |

**Lake Xau could not be tested.** It is the only lake inside Botswana in Natural Earth's lakes, but it is smaller than a cell and no cell has its centre on it.

**Leaving out 2025,** whose end looks short in the source (see `quality.md`), changes little: in FLASHMAP for 2019-2024 the western pan is at 0.91, the eastern at 0.90, both together 0.88, Gaborone 1.00, Francistown 1.03, Maun 1.08, the three towns 1.02.

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from the land around it with no town or pan there at all. So each test was also run on 1,000 random places in Botswana (points drawn evenly over the country), in both networks:
- for the towns, the same town test. In FLASHMAP the middle one is at 0.99; one in twenty is at 1.15 or more, one in twenty at 0.80 or less. In WGLC: 0.98, 1.21 and 0.75.
- for each pan, a round patch of land as large as the pan's cells (radius 21 km for the western pan, 30 km for the eastern, 37 km for both), against the land within 100 km of it. In FLASHMAP one in twenty is at 0.83 to 0.85 or less, depending on the size; in WGLC at 0.79 to 0.83 or less.

| Place | FLASHMAP | Random places as far from 1, same side | WGLC | Random places as far from 1, same side |
|---|---|---|---|---|
| Makgadikgadi, western pan | 0.88 | 135 of 1000 | 0.88 | 204 of 1000 |
| Makgadikgadi, eastern pan | 0.90 | 126 of 1000 | 0.86 | 123 of 1000 |
| Makgadikgadi, both pans together | 0.88 | 85 of 1000 | 0.85 | 97 of 1000 |
| Gaborone | 0.99 | 500 of 1000 | 0.86 | 193 of 1000 |
| Francistown | 1.03 | 341 of 1000 | 0.97 | 466 of 1000 |
| Maun | 1.06 | 230 of 1000 | 1.03 | 360 of 1000 |
| All three towns together | 1.01 | 426 of 1000 | 0.98 | 496 of 1000 |

**Reading: a hint at the pans, nothing at the towns.**
- **The Makgadikgadi pans are a little darker than the land around them, in both networks:** 0.88 here and 0.85 in WGLC for the two together, below 1 in six of the seven years in both. But about one random patch of land in ten is as dark (85 and 97 of 1,000), so this is not shown. It points the same way as the Etosha pan in Namibia (0.72 there), only weaker.
- **No town stands out.** Gaborone, Francistown and Maun are within 6 % of the land around them in FLASHMAP, and a fifth or more of the random places do as much. Gaborone is at 0.86 in WGLC, but one random place in five does that too.
- **Seven places were tested.** At the one-in-twenty line, none passes in either network.

**What could mislead:**
- **The dark area around the pans is wider than Natural Earth's polygons.** Two of the five darkest cells in the country are on or beside the western pan, one of them south-west of it, off the polygon (see `quality.md`). Only six cells have their centre on a pan, and cells off the pan in the "land around" are dark too. So the test may understate a contrast, or the dark patch may be the dry Kalahari around the pans rather than the pans. It cannot say which, and it cannot say whether the salt crust, the flat bare ground or something else would cause it.
- **The Okavango delta could not be tested.** It is in neither Natural Earth file used here, and drawing its shape by hand would be guessing. Its cells count as land.
- **The two networks disagree on the north-south slope** (see `quality.md`). Each test compares a place with the land within 100 or 150 km, so a slope across the country changes the ratios little, but the land around Gaborone takes in the south-east, where WGLC's share of this grid is lowest.
- **Two or three cells per town.** A town centre can sit near a cell's edge, and the cells also hold countryside.
- **Seven years,** and one network for the map.

Lakes and dry lake beds: Natural Earth, public domain, https://www.naturalearthdata.com . Town centres: typed in by hand, to a hundredth of a degree. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
