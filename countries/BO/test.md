# Bolivia: what does lightning prefer?
The data is a count per day in cells of about 28 km, so it cannot see a mast. It can see things 30 km wide or more. So the test asks: do Bolivia's biggest cities, and its two big lakes, get a different amount of lightning from the land around them?

**Method:** for a city, take the cells whose centre is within 25 km of the city centre and compare strokes per km² with the land cells 50 to 150 km away. For a lake, take the cells whose centre is on it and compare with the land cells within 100 km. Lake Titicaca is taken whole, with Peru's part. 1.00 means no different. Land is any cell whose centre is in Bolivia, Peru, Brazil, Paraguay, Argentina or Chile and not on a lake, because the land around a border city or lake lies partly in the next country. The range (95 %) comes from resampling the seven years 2,000 times. `test.py` does all of it, on ground strokes 2019-2025.

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| La Paz and El Alto | 2 | 5.34 | 81 | 8.53 | 0.63 | 0.56-0.68 | 0 of 7 |
| Santa Cruz de la Sierra | 3 | 7.13 | 84 | 6.41 | 1.11 | 0.97-1.25 | 4 of 7 |
| Cochabamba | 2 | 3.54 | 86 | 14.73 | 0.24 | 0.20-0.28 | 0 of 7 |
| Sucre | 4 | 13.19 | 84 | 11.21 | 1.18 | 1.06-1.26 | 6 of 7 |
| Oruro | 1 | 9.64 | 85 | 9.45 | 1.02 | 0.92-1.14 | 4 of 7 |
| Tarija | 4 | 11.02 | 85 | 13.38 | 0.82 | 0.73-0.92 | 1 of 7 |
| All six cities together | 16 | 9.08 | 417 | 10.84 | 0.84 | 0.80-0.87 | 0 of 7 |
| Cochabamba, land around without the ten busiest cells in Bolivia | 2 | 3.54 | 77 | 11.22 | 0.32 | 0.26-0.37 | 0 of 7 |
| Lake Titicaca | 11 | 8.99 | 88 | 9.44 | 0.95 | 0.89-1.02 | 3 of 7 |
| Lake Poopó | 2 | 8.99 | 57 | 10.07 | 0.89 | 0.82-0.97 | 2 of 7 |

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from the land around it with no city or lake there at all. So the city test was run on 1,000 random places in Bolivia (points drawn evenly over the country). The middle one is at 0.98; one in twenty is at 1.46 or more, one in twenty at 0.52 or less. That spread is wide: Bolivia goes from the high plain to the lowlands, and lightning changes fast from place to place. For each lake, the lake's own shape of cells was moved to 1,000 random places in Bolivia where all its cells are land, and tested the same way.

| Place | Times the land around | Random places as far from 1, same side |
|---|---|---|
| La Paz and El Alto | 0.63 | 76 of 1000 |
| Santa Cruz de la Sierra | 1.11 | 250 of 1000 |
| Cochabamba | 0.24 | **8 of 1000** |
| Sucre | 1.18 | 179 of 1000 |
| Oruro | 1.02 | 404 of 1000 |
| Tarija | 0.82 | 222 of 1000 |
| All six cities together | 0.84 | 235 of 1000 |
| Cochabamba, without the ten busiest cells | 0.32 | **17 of 1000** |
| Lake Titicaca (its shape moved) | 0.95 | 419 of 1000 |
| Lake Poopó (its shape moved) | 0.89 | 267 of 1000 |

**The second network, for the lakes.** WGLC (WWLLN network), on the same cells and years, with the same moved-shape control:

| Place (WGLC) | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 | Random places as far from 1 |
|---|---|---|---|---|---|---|---|---|
| Lake Titicaca | 11 | 3.52 | 88 | 2.90 | 1.22 | 1.15-1.28 | 7 of 7 | 105 of 1000 |
| Lake Poopó | 2 | 2.25 | 57 | 2.65 | 0.85 | 0.78-0.90 | 0 of 7 | 217 of 1000 |

**The second network, for the cities.** Added in review (`tools/moved.py`): the same circle laid round every land cell of Bolivia and every corner between cells, in both networks.

| Place | Network | Times the land around | Places tried | Middle | 95 % between | Lowest and highest | As far from 1, same side |
|---|---|---|---|---|---|---|---|
| La Paz and El Alto | FLASHMAP | 0.626 | 2938 | 0.97 | 0.39-1.70 | 0.106-5.39 | 226 |
| La Paz and El Alto | WGLC | 0.507 | 2938 | 0.96 | 0.42-1.71 | 0.108-5.37 | 126 |
| Santa Cruz de la Sierra | FLASHMAP | 1.112 | 2938 | 0.97 | 0.39-1.70 | 0.106-5.39 | 713 |
| Santa Cruz de la Sierra | WGLC | 1.120 | 2938 | 0.96 | 0.42-1.71 | 0.108-5.37 | 695 |
| Cochabamba | FLASHMAP | 0.240 | 2938 | 0.97 | 0.39-1.70 | 0.106-5.39 | 17 |
| Cochabamba | WGLC | 0.172 | 2938 | 0.96 | 0.42-1.71 | 0.108-5.37 | 7 |
| Sucre | FLASHMAP | 1.176 | 2938 | 0.97 | 0.39-1.70 | 0.106-5.39 | 525 |
| Sucre | WGLC | 1.168 | 2938 | 0.96 | 0.42-1.71 | 0.108-5.37 | 552 |
| Oruro | FLASHMAP | 1.020 | 2938 | 0.97 | 0.39-1.70 | 0.106-5.39 | 1185 |
| Oruro | WGLC | 0.953 | 2938 | 0.96 | 0.42-1.71 | 0.108-5.37 | 1411 |
| Tarija | FLASHMAP | 0.824 | 2938 | 0.97 | 0.39-1.70 | 0.106-5.39 | 703 |
| Tarija | WGLC | 0.739 | 2938 | 0.96 | 0.42-1.71 | 0.108-5.37 | 440 |

**Reading:**
- **The lakes show nothing.** Lake Titicaca is at 0.95 and Lake Poopó at 0.89; 419 and 267 of 1,000 moved shapes do as much.
- **The two networks do not agree about Lake Titicaca.** WGLC puts it at 1.22, above the land around it in all seven years; this grid puts it at 0.95. In WGLC 105 of 1,000 moved shapes do as much, so WGLC does not show it either. The lake does not stand out in either network, and they disagree on which way it leans.
- **Five of the six cities show nothing of their own.** Santa Cruz, Sucre, Oruro and Tarija are within 18 % of the land around them, and a sixth or more of the random places do as much. La Paz and El Alto are lower (0.63), but one random place in thirteen is as low.
- **Cochabamba is much darker than the land around it (0.24), and only 8 random places in 1,000 are as dark.** Nine of the ten busiest cells in Bolivia, on the Chapare slope, are in its ring of land, 81 to 139 km away. Without them it is still 0.32, and 17 random places in 1,000 are as dark. WGLC finds the same place even darker against its surroundings (0.17, with 7 of 2,938 places as dark; here 17 of 2,938). So both networks find the place dark. **But this test cannot say it is the city.** Cochabamba fills the floor of a valley closed in by mountains, and several of the darkest cells in Bolivia lie in the high Andes with no big city, south of the Chapare and east of Lake Titicaca (`quality.md`). The test compares a place with the land around it; it cannot tell a city from the valley it is built in.
- **"All six together, 0.84" should not be read as a city effect:** it is pulled down by Cochabamba and La Paz, and one random place in four is as low.

**What could mislead:**
- **The land around a place in the Andes mixes high plain, ranges and lowland slopes,** which get very different amounts of lightning. A city on the edge of one of them is compared with a mix.
- **Lake Poopó** is taken from Natural Earth's outline. How much water it held in 2019-2025 was not checked. Only two cells have their centre on it.
- **Lake Titicaca's 11 cells include shore,** and the land around it includes both the high plain and the mountains east of the lake, which hold some of the darkest cells in the country.
- **The salt flats (Uyuni, Coipasa) are not in Natural Earth's lakes,** so they count as land.
- **Two to four cells per city.** A city centre can sit near a cell's edge, and the cells also hold countryside.
- **Seven years,** and one network for the map. The two networks also disagree on the time of year (see `quality.md`).

Lakes: Natural Earth, public domain, https://www.naturalearthdata.com . City centres: typed in by hand, to a hundredth of a degree. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
