# Nepal: what does lightning prefer?
The data is a count per day in cells of 27.8 km north-south and about 24 to 25 km east-west, so it cannot see a mast. It can see things 30 km wide or more. Nepal runs east-west in belts: the plain along the Indian border, the middle hills, the high mountains. So the test asks: does the south of the country get more lightning than the north, the east more than the west, and do its biggest cities get a different amount from the land around them?

**Method:** `test.py` does all of it, on ground strokes 2019-2025, and runs every row in WGLC (WWLLN network) too.
- **Belts.** Each column of cells (0.25 degrees of longitude) is split into a southern, a middle and a northern third of its cells in Nepal. The country is only 150 to 250 km from south to north, so a column holds 1 to 10 cells: these thirds are rough, and they are not the belts themselves (the plain is narrower than a third).
- **West and east.** The halves are split at 83.625 E, the middle longitude of the cells. The east half lies further south, so the comparison is also made within the southern third and within the northern third.
- **Cities:** the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away. Land is any cell whose centre is in Nepal, India, China, Bangladesh or Bhutan and not on a lake: the land around Biratnagar lies partly in India. Natural Earth has no lake inside Nepal.
- "Times" is strokes per km² in the first set over the second. 1.00 means no different. The range (95 %) comes from resampling the seven years 2,000 times.

FLASHMAP (GLD360 network):

| Test | Cells | Strokes per km² a year | Cells compared with | Strokes per km² a year | Times | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Middle third against southern third | 70 | 2.24 | 81 | 5.33 | 0.42 | 0.38-0.46 | 0 of 7 |
| Northern third against southern third | 61 | 0.87 | 81 | 5.33 | 0.16 | 0.15-0.18 | 0 of 7 |
| East half against west half | 108 | 3.82 | 104 | 2.22 | 1.72 | 1.50-1.99 | 7 of 7 |
| East against west, southern third only | 40 | 6.86 | 41 | 3.83 | 1.79 | 1.55-2.17 | 7 of 7 |
| East against west, northern third only | 32 | 1.12 | 29 | 0.60 | 1.87 | 1.50-2.31 | 7 of 7 |
| Kathmandu | 3 | 2.28 | 91 | 3.54 | 0.64 | 0.55-0.74 | 0 of 7 |
| Pokhara | 4 | 5.19 | 92 | 2.89 | 1.80 | 1.59-1.98 | 7 of 7 |
| Biratnagar | 4 | 15.14 | 91 | 9.13 | 1.66 | 1.21-2.15 | 6 of 7 |

WGLC (WWLLN network), same cells:

| Test | Strokes per km² a year | Compared with | Times | Range | Years above 1 |
|---|---|---|---|---|---|
| Middle third against southern third | 0.316 | 0.573 | 0.55 | 0.45-0.67 | 0 of 7 |
| Northern third against southern third | 0.139 | 0.573 | 0.24 | 0.20-0.30 | 0 of 7 |
| East half against west half | 0.392 | 0.334 | 1.17 | 1.08-1.26 | 6 of 7 |
| East against west, southern third only | 0.632 | 0.514 | 1.23 | 1.09-1.36 | 6 of 7 |
| East against west, northern third only | 0.159 | 0.118 | 1.35 | 1.00-1.76 | 6 of 7 |
| Kathmandu | 0.277 | 0.348 | 0.80 | 0.55-1.10 | 2 of 7 |
| Pokhara | 0.716 | 0.323 | 2.22 | 2.01-2.51 | 7 of 7 |
| Biratnagar | 1.199 | 0.787 | 1.52 | 1.31-1.75 | 7 of 7 |

**The controls, and they decide the reading.** The ranges above only cover the difference between years.
- For the belts, the cells of each column were given thirds at random, 1,000 times. For west and east, the columns were put into two groups of the same sizes at random, 1,000 times.
- For the cities, the city test was run on 1,000 random places anywhere in Nepal (points drawn evenly over the country), and on 1,000 random places in the same third as the city. The second matters: the land around a place in the hills takes in both the bright south and the dark north. Kathmandu's nearest Nepal cell is in the middle third; Pokhara's and Biratnagar's are in the southern third (Pokhara at its northern edge).

| Test | FLASHMAP | Random draws as far from 1, same side | WGLC | Random draws as far from 1, same side |
|---|---|---|---|---|
| Middle third against southern | 0.42 | 0 of 1000 | 0.55 | 0 of 1000 |
| Northern third against southern | 0.16 | 0 of 1000 | 0.24 | 0 of 1000 |
| East half against west half | 1.72 | 0 of 1000 | 1.17 | 27 of 1000 |
| East against west, southern third | 1.79 | 0 of 1000 | 1.23 | 1 of 1000 |
| East against west, northern third | 1.87 | 26 of 1000 | 1.35 | 188 of 1000 |
| Kathmandu, places anywhere | 0.64 | 392 of 1000 | 0.80 | 397 of 1000 |
| Kathmandu, places in the middle third | 0.64 | 394 of 1000 | 0.80 | 423 of 1000 |
| Pokhara, places anywhere | 1.80 | 21 of 1000 | 2.22 | 7 of 1000 |
| Pokhara, places in the southern third | 1.80 | 38 of 1000 | 2.22 | 17 of 1000 |
| Biratnagar, places anywhere | 1.66 | 49 of 1000 | 1.52 | 125 of 1000 |
| Biratnagar, places in the southern third | 1.66 | 84 of 1000 | 1.52 | 203 of 1000 |

For random places anywhere in Nepal, one in twenty is at 0.16 or less and one in twenty at 1.65 or more here (0.16 and 1.72 in WGLC). The spread is wide because some places are far darker than the land around them.

**Reading:**
- **The south gets far more lightning than the north, in both networks, every year.** The middle third has 0.42 times and the northern third 0.16 times the strokes per km² of the southern third here; 0.55 and 0.24 in WGLC. No random split comes close. The networks agree on the order but not on the size: WGLC makes the north less dark. `quality.md` shows the same.
- **The east gets more than the west, in both networks,** also within the southern third, where no random split does as much in either network (1 of 1000 in WGLC). But the size differs a lot: 1.72 times here, 1.17 in WGLC. Within the northern third the east-west difference is weaker and not clear in WGLC (188 of 1000).
- **Pokhara is brighter than the land around it in both networks, every year,** 1.80 times here and 2.22 in WGLC. Few random places do as much (21 and 7 of 1000), and few places in the same third (38 and 17 of 1000). This is the only city that stands out.
- **Kathmandu is darker than the land around it (0.64 here, 0.80 in WGLC), but that is common:** about two random places in five are as dark. Not shown.
- **Biratnagar, in the brightest corner of the country, is brighter than the land around it (1.66 here, 1.52 in WGLC),** but 49 to 203 of the 1,000 random places do as much, depending on the network and the control. Not shown.

**What could mislead:**
- **The belts and the halves are not causes.** The south, the east and Pokhara differ from the rest, but this test cannot say why. The belts differ in many ways at once: distance from the Indian plain, moisture, rain, land cover, and height. **No elevation data was used, so nothing here says anything about height.**
- **Pokhara is not shown to be a city effect.** It is a lake town at the foot of high mountains; its 25 km takes in hills and valleys around it, and its land around takes in the dark high north (and Tibet beyond the border) as well as the brighter hills to the south. Being where the hills meet the mountains, or something about the valley, could explain it as well as the town. The "same third" control helps only partly: Pokhara sits at the northern edge of its third.
- **Kathmandu's land around** takes in the bright plain to the south and the dark mountains to the north, so its ratio says more about where the ring falls than about the city.
- **Biratnagar is a border city.** Its cells take in Indian land, and its land around is mostly Indian plain to the south and hills to the north.
- **Thirds of cells.** A column holds 1 to 10 cells, so a third can be a single cell, and a cell can hold the edge of two belts.
- **Seven years,** and two networks that disagree on the season (`quality.md`).

City centres: typed in by hand, to a hundredth of a degree. Lakes: Natural Earth, public domain, https://www.naturalearthdata.com .
