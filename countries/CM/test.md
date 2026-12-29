# Cameroon: what does lightning prefer?
The data is a count per day in cells of about 28 km (27.8 km north-south, 27.1 to 27.8 km east-west in Cameroon), so it cannot see a mast. It can see things 30 km wide or more. So the test asks four things: does lightning change from the wet south to the dry far north; does the coast, and Mount Cameroon on it, get a different amount from the land further in; does Lake Chad; and do the biggest cities, Douala and Yaoundé and four more, get a different amount from the land around them?

**Method:** `test.py` does all of it, on ground strokes 2019-2025, and then the same on WGLC (WWLLN network), a second network. 1.00 means no different. The range (95 %) comes from resampling the seven years 2,000 times; it only covers the difference between years. The controls decide the reading. Land is any cell whose centre is inside a country's border and not on a lake; sea is a cell whose centre is inside no country, and sea cells are never land. **No region was outlined by hand.** The latitude bands, the lines at 8.5 E and 16.25 E that set off the land west and east of Cameroon, and the line at 7 N for the coast test are simple straight lines; the coast is set by distance from the sea; Lake Chad and the M'Bakaou reservoir are Natural Earth's outlines; places are circles around centres typed in by hand.

## 1. From the wet south to the dry far north
Strokes per km² a year in bands of one degree of latitude, for the Cameroonian land and, as a control, for the land at the same latitudes west of Cameroon (west of 8.5 E: Nigeria, Niger, Benin; no land south of 4 N) and east of it (east of 16.25 E: Chad and the Central African Republic). Cells in brackets.

| Band | Cameroon | West of Cameroon | East of Cameroon | Cameroon, WGLC | West, WGLC | East, WGLC |
|---|---|---|---|---|---|---|
| 2-3 N | 9.80 (80) | - | 23.26 (124) | 0.845 | - | 1.587 |
| 3-4 N | 8.79 (89) | - | 20.40 (124) | 0.771 | - | 1.424 |
| 4-5 N | 8.75 (98) | 16.57 (26) | 17.96 (124) | 0.932 | 3.072 | 1.386 |
| 5-6 N | 9.83 (91) | 16.34 (51) | 15.52 (124) | 1.029 | 2.238 | 1.337 |
| 6-7 N | 13.95 (77) | 9.79 (87) | 13.78 (124) | 1.442 | 1.355 | 1.237 |
| 7-8 N | 13.92 (57) | 6.84 (104) | 13.49 (124) | 1.303 | 0.887 | 1.259 |
| 8-9 N | 7.81 (42) | 6.07 (104) | 13.61 (124) | 0.672 | 0.784 | 1.173 |
| 9-10 N | 4.56 (18) | 5.71 (103) | 11.74 (124) | 0.378 | 0.765 | 0.929 |
| 10-11 N | 4.58 (28) | 5.77 (103) | 9.61 (124) | 0.311 | 0.720 | 0.693 |
| 11-12 N | 4.35 (11) | 5.39 (104) | 7.01 (124) | 0.268 | 0.633 | 0.450 |
| 12-13 N | 4.08 (6) | 4.76 (104) | 5.36 (124) | 0.201 | 0.555 | 0.295 |

| Bands compared | Cells | Strokes per km² a year | Cells set against | Strokes per km² a year | Times the other | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Cameroon: 10-13 N against 2-4 N** | 45 | 4.46 | 169 | 9.27 | **0.48** | 0.44-0.53 | 0 of 7 |
| Cameroon: 6-8 N against 2-4 N | 134 | 13.94 | 169 | 9.27 | 1.50 | 1.41-1.58 | 7 of 7 |
| Cameroon: 10-13 N against 6-8 N | 45 | 4.46 | 134 | 13.94 | 0.32 | 0.29-0.35 | 0 of 7 |
| West of Cameroon: 10-13 N against 6-8 N | 311 | 5.30 | 191 | 8.19 | 0.65 | 0.56-0.75 | 0 of 7 |
| East of Cameroon: 10-13 N against 2-4 N | 372 | 7.33 | 248 | 21.83 | 0.34 | 0.31-0.36 | 0 of 7 |
| East of Cameroon: 6-8 N against 2-4 N | 248 | 13.63 | 248 | 21.83 | 0.62 | 0.58-0.67 | 0 of 7 |
| East of Cameroon: 10-13 N against 6-8 N | 372 | 7.33 | 248 | 13.63 | 0.54 | 0.49-0.60 | 0 of 7 |

The same in WGLC:

| Bands compared (WGLC) | Cells | Strokes per km² a year | Cells set against | Strokes per km² a year | Times the other | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Cameroon: 10-13 N against 2-4 N** | 45 | 0.286 | 169 | 0.806 | **0.35** | 0.29-0.43 | 0 of 7 |
| Cameroon: 6-8 N against 2-4 N | 134 | 1.383 | 169 | 0.806 | 1.72 | 1.61-1.82 | 7 of 7 |
| Cameroon: 10-13 N against 6-8 N | 45 | 0.286 | 134 | 1.383 | 0.21 | 0.17-0.24 | 0 of 7 |
| West of Cameroon: 10-13 N against 6-8 N | 311 | 0.636 | 191 | 1.100 | 0.58 | 0.54-0.61 | 0 of 7 |
| East of Cameroon: 10-13 N against 2-4 N | 372 | 0.480 | 248 | 1.505 | 0.32 | 0.28-0.36 | 0 of 7 |
| East of Cameroon: 6-8 N against 2-4 N | 248 | 1.248 | 248 | 1.505 | 0.83 | 0.77-0.90 | 1 of 7 |
| East of Cameroon: 10-13 N against 6-8 N | 372 | 0.480 | 248 | 1.248 | 0.38 | 0.34-0.43 | 0 of 7 |

**Second control: 1,000 random places drawn evenly over Cameroon,** the cell under each, by band (strokes per km² a year, percentiles 5, 25, 50, 75, 95):

| Band | Places | FLASHMAP | WGLC |
|---|---|---|---|
| 2-4 N | 278 | 6.62, 7.45, 8.92, 11.22, 14.27 | 0.557, 0.652, 0.768, 0.967, 1.189 |
| 4-6 N | 332 | 4.56, 6.71, 7.55, 9.37, 14.46 | 0.412, 0.564, 0.713, 0.906, 1.793 |
| 6-8 N | 223 | 8.73, 12.27, 14.04, 16.25, 20.22 | 0.846, 1.233, 1.332, 1.532, 2.275 |
| 8-10 N | 94 | 4.08, 4.55, 6.54, 8.43, 11.29 | 0.316, 0.374, 0.534, 0.750, 1.116 |
| 10-13 N | 71 | 2.47, 3.82, 4.44, 4.77, 5.73 | 0.150, 0.234, 0.256, 0.305, 0.378 |

None of the 71 random places north of 10 N is above even the lowest 5 % of the places south of 4 N, in either network.

## 2. The coast and Mount Cameroon
The Cameroonian land within 50 km of the sea against the Cameroonian land further in, and bands by distance from the sea against the land more than 300 km in; south of 7 N only, because north of it every cell is more than 300 km from the sea.

| Place | Cells | Strokes per km² a year | Cells set against | Strokes per km² a year | Times the other | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Coast, land within 50 km of the sea**, against all land further in | 18 | 11.91 | 418 | 10.03 | **1.19** | 1.12-1.25 | 7 of 7 |
| Coast, 0-50 km, against the next band, 50-100 km | 18 | 11.91 | 29 | 10.74 | 1.11 | 1.07-1.16 | 7 of 7 |
| Band 0-50 km, against land more than 300 km in | 18 | 11.91 | 243 | 10.63 | 1.12 | 1.05-1.19 | 6 of 7 |
| Band 50-100 km, against land more than 300 km in | 29 | 10.74 | 243 | 10.63 | 1.01 | 0.96-1.07 | 3 of 7 |
| Band 100-200 km, against land more than 300 km in | 69 | 9.54 | 243 | 10.63 | 0.90 | 0.86-0.94 | 0 of 7 |
| Band 200-300 km, against land more than 300 km in | 77 | 8.31 | 243 | 10.63 | 0.78 | 0.75-0.81 | 0 of 7 |
| Coast 0-50 km without the 4 cells within 50 km of Mount Cameroon, against all land further in | 14 | 13.21 | 418 | 10.03 | 1.32 | 1.24-1.39 | 7 of 7 |

The same in WGLC:

| Place (WGLC) | Cells | Strokes per km² a year | Cells set against | Strokes per km² a year | Times the other | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Coast, land within 50 km of the sea**, against all land further in | 18 | 1.825 | 418 | 0.958 | **1.91** | 1.74-2.06 | 7 of 7 |
| Coast, 0-50 km, against the next band, 50-100 km | 18 | 1.825 | 29 | 1.348 | 1.35 | 1.24-1.47 | 7 of 7 |
| Band 0-50 km, against land more than 300 km in | 18 | 1.825 | 243 | 0.937 | 1.95 | 1.79-2.12 | 7 of 7 |
| Band 50-100 km, against land more than 300 km in | 29 | 1.348 | 243 | 0.937 | 1.44 | 1.33-1.58 | 7 of 7 |
| Band 100-200 km, against land more than 300 km in | 69 | 0.982 | 243 | 0.937 | 1.05 | 0.92-1.19 | 3 of 7 |
| Band 200-300 km, against land more than 300 km in | 77 | 0.855 | 243 | 0.937 | 0.91 | 0.87-0.96 | 1 of 7 |
| Coast 0-50 km without the 4 cells within 50 km of Mount Cameroon, against all land further in | 14 | 2.055 | 418 | 0.958 | 2.15 | 1.98-2.31 | 7 of 7 |

## 3. Mount Cameroon and six cities
The cells whose centre is within 25 km of the place, against the land cells 50 to 150 km away (land of any country, never sea or lake; for Mount Cameroon this takes in part of Bioko, in Equatorial Guinea).

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Mount Cameroon, summit (34 km from the sea) | 3 | 6.36 | 48 | 15.30 | 0.42 | 0.37-0.46 | 0 of 7 |
| Douala (21 km) | 2 | 11.88 | 55 | 10.27 | 1.16 | 1.06-1.26 | 6 of 7 |
| Yaoundé (200 km) | 2 | 7.11 | 82 | 7.14 | 1.00 | 0.92-1.07 | 5 of 7 |
| Bamenda (226 km) | 2 | 8.03 | 82 | 13.55 | 0.59 | 0.53-0.65 | 0 of 7 |
| Bafoussam (199 km) | 2 | 4.02 | 82 | 11.37 | 0.35 | 0.32-0.38 | 0 of 7 |
| Garoua (732 km) | 2 | 4.23 | 84 | 5.82 | 0.73 | 0.61-0.87 | 1 of 7 |
| Maroua (906 km) | 3 | 5.27 | 84 | 4.76 | 1.11 | 0.95-1.30 | 3 of 7 |

The same in WGLC:

| Place (WGLC) | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Mount Cameroon, summit | 3 | 0.865 | 48 | 2.044 | 0.42 | 0.38-0.48 | 0 of 7 |
| Douala | 2 | 1.563 | 55 | 1.296 | 1.21 | 1.09-1.31 | 6 of 7 |
| Yaoundé | 2 | 0.629 | 82 | 0.638 | 0.99 | 0.82-1.22 | 3 of 7 |
| Bamenda | 2 | 1.060 | 82 | 1.575 | 0.67 | 0.58-0.77 | 0 of 7 |
| Bafoussam | 2 | 0.355 | 82 | 1.288 | 0.28 | 0.24-0.31 | 0 of 7 |
| Garoua | 2 | 0.303 | 84 | 0.491 | 0.62 | 0.56-0.70 | 0 of 7 |
| Maroua | 3 | 0.325 | 84 | 0.351 | 0.93 | 0.79-1.08 | 3 of 7 |

(Distance from the sea: from the place to the nearest sea cell centre.)

## 4. Lake Chad and the M'Bakaou reservoir
The cells whose centre is on the lake, against the land cells within 100 km. Natural Earth's outline of Lake Chad is only the open water of its southern pool, on the borders of Cameroon, Chad and Nigeria: 3 cells (12.875 N 14.375 E, 13.125 N 14.375 E, 13.125 N 14.625 E), one of them inside Cameroon. The M'Bakaou reservoir, on the Adamawa plateau, has one cell (6.375 N 12.875 E).

| Water | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Lake Chad | 3 | 2.45 | 55 | 3.99 | 0.61 | 0.53-0.72 | 0 of 7 |
| Lake Chad (WGLC) | 3 | 0.141 | 55 | 0.206 | 0.68 | 0.53-0.83 | 0 of 7 |
| M'Bakaou reservoir | 1 | 13.57 | 40 | 12.38 | 1.10 | 0.98-1.22 | 5 of 7 |
| M'Bakaou reservoir (WGLC) | 1 | 1.345 | 40 | 1.228 | 1.10 | 0.98-1.22 | 5 of 7 |

(The two M'Bakaou rows came out the same to two decimals; by year they differ: 0.88 to 1.28 here, 0.87 to 1.38 in WGLC. Lake Chad by year: 0.47 to 0.86 here, 0.49 to 0.98 in WGLC.)

## The controls, and they decide the reading
A place can differ from the land around it with no city, mountain or lake there at all. So each test was also run on random places, in both networks:
- for the places: 1,000 random places drawn evenly over Cameroon; 1,000 at about the same distance from the sea as the place (within 50 km of it); and 1,000 within one degree of latitude of the place;
- for the coast: 1,000 random places within 50 km of the sea and 1,000 more than 300 km from it, each a small circle against its ring as for the places;
- for each water: its own cells moved to 1,000 random places where every moved cell is land; for Lake Chad between 11.5 and 14.5 N (the same dry belt, in any country), for the reservoir anywhere in Cameroon.

| Random places | 2.5 % | 5 % | 25 % | 50 % | 75 % | 95 % | 97.5 % |
|---|---|---|---|---|---|---|---|
| Anywhere in Cameroon | 0.54 | 0.64 | 0.86 | 0.96 | 1.07 | 1.35 | 1.51 |
| Anywhere in Cameroon, WGLC | 0.51 | 0.59 | 0.82 | 0.94 | 1.06 | 1.37 | 1.51 |
| Within 50 km of the sea | 0.33 | 0.36 | 0.79 | 0.92 | 1.10 | 1.68 | 1.85 |
| Within 50 km of the sea, WGLC | 0.34 | 0.36 | 0.91 | 1.22 | 1.36 | 2.22 | 2.44 |
| More than 300 km from the sea | 0.67 | 0.75 | 0.87 | 0.97 | 1.09 | 1.27 | 1.37 |
| More than 300 km from the sea, WGLC | 0.63 | 0.70 | 0.86 | 0.95 | 1.06 | 1.26 | 1.36 |
| Lake Chad's cells moved, 11.5-14.5 N | 0.82 | 0.85 | 0.94 | 0.99 | 1.06 | 1.16 | 1.22 |
| Lake Chad's cells moved, WGLC | 0.77 | 0.81 | 0.90 | 0.98 | 1.06 | 1.18 | 1.23 |
| The reservoir's cell moved, in Cameroon | 0.59 | 0.72 | 0.89 | 0.97 | 1.07 | 1.29 | 1.41 |
| The reservoir's cell moved, WGLC | 0.60 | 0.65 | 0.87 | 0.96 | 1.07 | 1.30 | 1.39 |

Random places (of 1,000) as far from 1 on the same side:

| Place | FLASHMAP | anywhere | same distance from the sea | same latitude | WGLC | anywhere | same distance from the sea | same latitude |
|---|---|---|---|---|---|---|---|---|
| Mount Cameroon | 0.42 | 11 | 40 | 11 | 0.42 | 13 | 41 | 12 |
| Douala | 1.16 | 131 | 222 | 59 | 1.21 | 105 | 467 | 82 |
| Yaoundé | 1.00 | 617 | 769 | 650 | 0.99 | 608 | 762 | 675 |
| Bamenda | 0.59 | 32 | 146 | 82 | 0.67 | 85 | 250 | 136 |
| Bafoussam | 0.35 | 6 | 35 | 14 | 0.28 | 6 | 28 | 12 |
| Garoua | 0.73 | 83 | 265 | 245 | 0.62 | 66 | 178 | 145 |
| Maroua | 1.11 | 176 | 191 | 145 | 0.93 | 478 | 813 | 619 |
| Lake Chad (cells moved) | 0.61 | 1 | | | 0.68 | 1 | | |
| M'Bakaou reservoir (cell moved) | 1.10 | 185 | | | 1.10 | 196 | | |

**Reading:**
- **The dry far north gets about half the ground lightning of the wet south, and the Adamawa band gets the most.** 10-13 N has 0.48 times the strokes per km² of 2-4 N here and 0.35 in WGLC, every year; none of 71 random places north of 10 N reaches even the lowest 5 % of places south of 4 N. But the slope is not smooth: 6-8 N, the Adamawa plateau and the land around it, has 1.50 times the south (1.72 in WGLC), and the drop comes between 8 and 10 N. The control land east of Cameroon also falls to the north (0.34 here, 0.32 in WGLC), but it has no peak at 6-8 N (0.62 and 0.83 times its own south), and west of Cameroon the land falls from 4-6 N northwards. So the drop to the north is regional; the peak at 6-8 N is Cameroon's own, and both networks see it.
- **WGLC makes the north darker than this grid does** (0.35 against 0.48; see `quality.md`, where WGLC's share of this grid falls from about 0.09 to 0.05 to the north). Which is right cannot be told from here.
- **The coast is a little brighter than the land further in, and much more so in WGLC.** The first 50 km have 1.19 times the strokes of the land further in, every year; without the 4 cells around Mount Cameroon 1.32. WGLC finds 1.91 (2.15). But random places by the sea are spread widely, against their own rings, from 0.36 to 1.68 (5 to 95 %), and random inland places from 0.75 to 1.27; a strip of 18 cells against the rest is not the same test as a circle against its ring, so the controls only say that a difference of 1.19 is not unusual in Cameroon, and 1.91 is. So this grid shows a modest bright coast; WGLC a strong one. This fits `quality.md`: WGLC's share of this grid is highest near the sea (0.153 in the first 50 km, 0.091 more than 200 km in).
- **Further in, 100-300 km from the sea, it is darker** (0.90 and 0.78 times the land more than 300 km in; WGLC 1.05 and 0.91). The band 200-300 km holds most of the dark western highlands.
- **Mount Cameroon is darker than the land around it:** 0.42 in both networks, below 1 in every year. Only 11 of 1,000 random places in Cameroon are as low, 40 of 1,000 at the same distance from the sea and 11 at the same latitude. But its ring holds the brightest cells of the country, by the Nigerian border (up to 36.4 strokes per km² a year, see `quality.md`), and part of Bioko; and its cells may be partly sea. So the summit is dark against a very bright ring; the test does not show that the mountain does it.
- **Bafoussam (0.35) and Bamenda (0.59) are darker than the land around them,** in both networks (0.28 and 0.67 in WGLC). Bafoussam is beyond nearly all random places (6 of 1,000 anywhere, 14 at the same latitude, 35 at the same distance from the sea); Bamenda less so (32, 82 and 146). Both sit in the dark block of the western highlands (5-6 N, 10-11 E, one degree, about 110 km, wide; see `quality.md`), which is much wider than either city and lies on the Bamboutos mountains. So this does not show a city effect.
- **Douala, Yaoundé, Garoua and Maroua show nothing that holds.** Douala is a little brighter than its ring (1.16, 1.21 in WGLC), but 59 random places at its latitude and 222 at its distance from the sea are as high. Yaoundé is exactly at 1.00 (0.99). Garoua (0.73, 0.62 in WGLC) is matched by 245 random places at its latitude; Maroua (1.11) is not even on the same side in WGLC (0.93).
- **Lake Chad gets less ground lightning than the land around it:** 0.61 here and 0.68 in WGLC, below 1 in every year, and only 1 of 1,000 random places in the same dry belt is as low, in both networks. It is three cells.
- **The M'Bakaou reservoir shows nothing:** 1.10 in both networks, matched by 185 and 196 random places of 1,000. It is one cell.
- **Many things were tested.** Seven places, two waters, the coast and the bands. At the one-in-twenty line, about one could pass by chance.

**What could mislead:**
- **The south-to-north slope is the climate:** the far north has a short rainy season, the south two. The test only shows that both networks find it and that the neighbours share the drop; nothing here says what drives it.
- **The peak at 6-8 N lies on and around the Adamawa plateau;** height was not tested, so the plateau is named only as a place.
- **The latitude bands hold very different numbers of cells** (6 at 12-13 N, 98 at 4-5 N), so the northern bands are noisier.
- **Why Lake Chad is dark is not shown.** Natural Earth's outline is only the open water of one part of the lake, which grows and shrinks; the land around it is partly swamp and flood plain, and the two darkest cells of Cameroon (12.9 N 14.1 E and 14.4 E, see `quality.md`) lie on or by it. The test cannot tell the water from the swamps, the shore or the dry belt's edge.
- **The coast is set off from the land by distance to the nearest cell centre at sea.** Coast cells can be partly sea. The coast test also holds the brightest cells of the country, by the Nigerian border in the south-west; whether the sea, the hills there or something else makes them bright was not tested.
- **Mount Cameroon, Bafoussam and Bamenda are on high ground.** Mountains can change where storms form and where a network locates strokes. Height was not tested.
- **Two or three cells per place.** A centre can sit near a cell's edge, and the cells also hold countryside. City and summit centres were typed in by hand, to a hundredth of a degree.
- **The end of 2025 may be short in FLASHMAP** (see `quality.md`, a weak sign in Cameroon); if it lowers every place by the same share, the ratios do not change, but that was not checked.
- **The two networks disagree on which years were busy** (see `quality.md`). The ratios here are within one year, so this matters less, but the ranges by year carry it.
- **Seven years,** and one network for the map.

Lakes and reservoirs: Natural Earth, public domain, https://www.naturalearthdata.com . Borders and sea: the project's borders (Natural Earth). WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
