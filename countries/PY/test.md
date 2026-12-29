# Paraguay: what does lightning prefer?
The data is a count per day in cells of about 28 km, so it cannot see a mast. It can see things 30 km wide or more. So the test asks: do Paraguay's biggest cities, and its big reservoirs, get a different amount of lightning from the land around them?

**Method:** for a city, take the cells whose centre is within 25 km of the city centre and compare strokes per km² with the land cells 50 to 150 km away. For a water, take the cells whose centre is on it and compare with the land cells within 100 km. 1.00 means no different. Land is any cell whose centre is in Paraguay, Brazil, Argentina or Bolivia and not on a lake, because the land around a border city lies partly in the next country. The range (95 %) comes from resampling the seven years 2,000 times. `test.py` does all of it, on ground strokes 2019-2025.

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Asunción | 2 | 12.94 | 89 | 12.76 | 1.01 | 0.79-1.28 | 3 of 7 |
| Ciudad del Este | 1 | 11.16 | 87 | 10.74 | 1.04 | 0.91-1.18 | 3 of 7 |
| Encarnación | 3 | 12.93 | 92 | 12.82 | 1.01 | 0.89-1.12 | 3 of 7 |
| Pedro Juan Caballero | 4 | 8.96 | 88 | 9.39 | 0.95 | 0.83-1.08 | 4 of 7 |
| Coronel Oviedo | 3 | 13.46 | 88 | 12.12 | 1.11 | 1.06-1.17 | 7 of 7 |
| Concepción | 3 | 11.86 | 91 | 11.34 | 1.05 | 0.95-1.16 | 4 of 7 |
| All six cities together | 16 | 11.71 | 406 | 11.42 | 1.02 | 0.98-1.08 | 3 of 7 |
| Itaipu reservoir | 3 | 10.71 | 59 | 10.69 | 1.00 | 0.93-1.07 | 3 of 7 |
| Unnamed lake, 25.0-25.4 S 55.0-55.6 W | 1 | 11.47 | 43 | 11.58 | 0.99 | 0.91-1.07 | 3 of 7 |

**The control, and it decides the reading.** The ranges above only cover the difference between years. A place can differ from the land around it with no city there at all. So the city test was run on 1,000 random places in Paraguay (points drawn evenly over the country, as Paraguay has fewer than 1,000 cells). The middle one is at 1.00; one in twenty is at 1.16 or more, one in twenty at 0.84 or less.

| Place | Random places as far from 1, same side |
|---|---|
| Asunción (1.01) | 431 of 1000 |
| Ciudad del Este (1.04) | 319 of 1000 |
| Encarnación (1.01) | 453 of 1000 |
| Pedro Juan Caballero (0.95) | 334 of 1000 |
| Coronel Oviedo (1.11) | 118 of 1000 |
| Concepción (1.05) | 297 of 1000 |
| All six cities together (1.02) | 392 of 1000 |
| Itaipu reservoir (1.00) | 483 of 1000 |
| Unnamed lake (0.99) | 479 of 1000 |

**Reading: this shows nothing.**
- **No city stands out.** Five of the six are within 5 % of the land around them, and a third or more of the random places do as much.
- **Coronel Oviedo (1.11) is above 1 in all seven years,** but one random place in eight does as much. Not shown.
- **Asunción, by far the largest city, is at 1.01,** above 1 in only three of the seven years.
- **The waters show nothing either:** Itaipu and the unnamed lake are at 1.00 and 0.99. The control was made with the city test, not the water test, but the waters are so close to 1 that this does not matter.

**What could mislead:**
- **Asunción sits on the Paraguay river, between the darker Chaco to the west and the brighter east.** Its "land around" mixes both, so a city effect could be hidden by that mix.
- **Border cities.** Ciudad del Este, Encarnación and Pedro Juan Caballero have twin towns across the border (Foz do Iguaçu, Posadas, Ponta Porã), inside the same cells. The test sees the twin pair, not the Paraguayan half.
- **Yacyretá, the big reservoir on the Paraná by Encarnación, is not in Natural Earth's lakes,** so it could not be tested and its cells count as land. The busiest cells in the country lie on the Paraná along the southern border, at 27.4 S, 56.4 to 56.9 W (see `quality.md`); whether the water has anything to do with that was not tested.
- **The unnamed lake** is a Natural Earth polygon with no name, in Alto Paraná. Only one cell has its centre on it.
- **Reservoirs are long and narrow.** Only the cells whose centre is on the water count, and each still holds much land.
- **Seven years,** and one network.

Lakes and reservoirs: Natural Earth, public domain, https://www.naturalearthdata.com . City centres: typed in by hand, to a hundredth of a degree.
