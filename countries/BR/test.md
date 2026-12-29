# Brazil: what does lightning prefer?
The data is a count per day in cells of about 28 km, so it cannot see a mast. It can see things 30 km wide or more. So the test asks: do Brazil's big cities, and its big lakes and reservoirs, get a different amount of lightning from the land around them?

**Method:** for a city, take the cells whose centre is within 25 km of the city centre and compare strokes per km² with the land cells 50 to 150 km away. For a water, take the cells whose centre is on it and compare with the land cells within 100 km. 1.00 means no different. Sea cells are never used. The range (95 %) comes from resampling the seven years 2,000 times. `test.py` does all of it, on ground strokes 2019-2025.

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **São Paulo** | 2 | 12.33 | 65 | 7.00 | **1.76** | 1.58-1.93 | 7 of 7 |
| Rio de Janeiro | 1 | 6.70 | 48 | 9.42 | 0.71 | 0.50-0.89 | 1 of 7 |
| Belo Horizonte | 3 | 8.65 | 86 | 6.60 | 1.31 | 1.24-1.38 | 7 of 7 |
| Brasília | 2 | 7.47 | 85 | 7.11 | 1.05 | 0.93-1.18 | 4 of 7 |
| Salvador | 1 | 1.63 | 42 | 1.62 | 1.01 | 0.54-1.71 | 1 of 7 |
| Fortaleza | 2 | 1.04 | 37 | 1.69 | 0.62 | 0.49-0.77 | 0 of 7 |
| Curitiba | 3 | 5.63 | 77 | 5.74 | 0.98 | 0.87-1.12 | 2 of 7 |
| Manaus | 2 | 11.19 | 82 | 11.23 | 1.00 | 0.92-1.07 | 2 of 7 |
| Recife | 1 | 0.16 | 39 | 0.52 | 0.31 | 0.16-0.63 | 1 of 7 |
| Porto Alegre | 4 | 6.00 | 74 | 6.02 | 1.00 | 0.82-1.16 | 4 of 7 |
| **Belém** | 3 | 16.00 | 64 | 9.12 | **1.75** | 1.59-1.89 | 7 of 7 |
| Goiânia | 4 | 6.44 | 84 | 6.29 | 1.02 | 0.89-1.21 | 3 of 7 |
| All twelve cities together | 28 | 7.65 | 759 | 6.58 | 1.16 | 1.13-1.20 | 7 of 7 |
| Lagoa Mirim | 5 | 5.75 | 54 | 6.05 | 0.95 | 0.85-1.04 | 1 of 7 |
| Sobradinho reservoir | 13 | 3.30 | 125 | 3.15 | 1.05 | 0.93-1.17 | 4 of 7 |
| Tucuruí reservoir | 5 | 8.44 | 61 | 6.23 | 1.35 | 1.24-1.51 | 7 of 7 |
| Itaipu reservoir | 3 | 10.71 | 59 | 10.69 | 1.00 | 0.94-1.06 | 3 of 7 |

**The control, and it decides the reading.** The ranges above only cover the difference between years. A place can differ from the land around it with no city there at all. So the city test was run on 1,000 random places inside Brazil. Half of them come out between about 0.8 and 1.1; one in twenty is at 1.31 or more, one in twenty at 0.61 or less. Only 4 of 1,000 reach 1.75.

**The second network.** Added in review (`tools/moved.py`). The city circle was laid round every land cell of Brazil and every corner between cells, and each water's own shape was moved to dry land in Brazil, in both networks. Moved places overlap, so they are not that many separate trials.

| Place | Network | Times the land around | Places tried | Middle | 95 % between | Lowest and highest | As far from 1, same side |
|---|---|---|---|---|---|---|---|
| São Paulo | FLASHMAP | 1.761 | 22518 | 0.97 | 0.53-1.44 | 0.154-2.89 | 110 |
| São Paulo | WGLC | 1.594 | 22518 | 0.98 | 0.55-1.44 | 0.156-2.60 | 244 |
| Rio de Janeiro | FLASHMAP | 0.711 | 22518 | 0.97 | 0.53-1.44 | 0.154-2.89 | 1578 |
| Rio de Janeiro | WGLC | 0.873 | 22518 | 0.98 | 0.55-1.44 | 0.156-2.60 | 5705 |
| Belo Horizonte | FLASHMAP | 1.311 | 22518 | 0.97 | 0.53-1.44 | 0.154-2.89 | 1125 |
| Belo Horizonte | WGLC | 1.119 | 22518 | 0.98 | 0.55-1.44 | 0.156-2.60 | 4223 |
| Brasília | FLASHMAP | 1.051 | 22518 | 0.97 | 0.53-1.44 | 0.154-2.89 | 6814 |
| Brasília | WGLC | 1.016 | 22518 | 0.98 | 0.55-1.44 | 0.156-2.60 | 8770 |
| Salvador | FLASHMAP | 1.009 | 22518 | 0.97 | 0.53-1.44 | 0.154-2.89 | 9075 |
| Salvador | WGLC | 1.234 | 22518 | 0.98 | 0.55-1.44 | 0.156-2.60 | 1856 |
| Fortaleza | FLASHMAP | 0.616 | 22518 | 0.97 | 0.53-1.44 | 0.154-2.89 | 879 |
| Fortaleza | WGLC | 0.852 | 22518 | 0.98 | 0.55-1.44 | 0.156-2.60 | 4821 |
| Curitiba | FLASHMAP | 0.981 | 22518 | 0.97 | 0.53-1.44 | 0.154-2.89 | 11674 |
| Curitiba | WGLC | 0.972 | 22518 | 0.98 | 0.55-1.44 | 0.156-2.60 | 11056 |
| Manaus | FLASHMAP | 0.996 | 22518 | 0.97 | 0.53-1.44 | 0.154-2.89 | 12636 |
| Manaus | WGLC | 1.067 | 22518 | 0.98 | 0.55-1.44 | 0.156-2.60 | 6269 |
| Recife | FLASHMAP | 0.314 | 22518 | 0.97 | 0.53-1.44 | 0.154-2.89 | 111 |
| Recife | WGLC | 0.367 | 22518 | 0.98 | 0.55-1.44 | 0.156-2.60 | 112 |
| Porto Alegre | FLASHMAP | 0.997 | 22518 | 0.97 | 0.53-1.44 | 0.154-2.89 | 12700 |
| Porto Alegre | WGLC | 0.974 | 22518 | 0.98 | 0.55-1.44 | 0.156-2.60 | 11163 |
| Belém | FLASHMAP | 1.755 | 22518 | 0.97 | 0.53-1.44 | 0.154-2.89 | 117 |
| Belém | WGLC | 1.481 | 22518 | 0.98 | 0.55-1.44 | 0.156-2.60 | 436 |
| Goiânia | FLASHMAP | 1.023 | 22518 | 0.97 | 0.53-1.44 | 0.154-2.89 | 8326 |
| Goiânia | WGLC | 0.966 | 22518 | 0.98 | 0.55-1.44 | 0.156-2.60 | 10710 |
| Represa de Tucuruí (5 cells) | FLASHMAP | 1.355 | 10213 | 0.99 | 0.73-1.27 | 0.333-1.74 | 102 |
| Represa de Tucuruí (5 cells) | WGLC | 1.406 | 10213 | 0.98 | 0.70-1.27 | 0.358-1.65 | 51 |
| Represa Itaipu (3 cells) | FLASHMAP | 1.002 | 10568 | 0.98 | 0.71-1.30 | 0.279-1.80 | 4565 |
| Represa Itaipu (3 cells) | WGLC | 0.936 | 10568 | 0.98 | 0.70-1.29 | 0.345-1.86 | 3482 |
| Represa de Sobradinho (13 cells) | FLASHMAP | 1.048 | 8620 | 0.99 | 0.78-1.21 | 0.500-1.63 | 2063 |
| Represa de Sobradinho (13 cells) | WGLC | 1.118 | 8620 | 0.99 | 0.77-1.21 | 0.472-1.63 | 739 |
| Lagoa Mirim (5 cells) | FLASHMAP | 0.950 | 10035 | 0.99 | 0.74-1.25 | 0.322-1.83 | 3427 |
| Lagoa Mirim (5 cells) | WGLC | 0.957 | 10035 | 0.99 | 0.73-1.25 | 0.389-1.84 | 3756 |

São Paulo and Belém stand out in both networks: 1 to 2 places in 100 or fewer do as much. Tucuruí does too, more clearly than in the first control, because its own shape is a fairer comparison than a city circle. Belo Horizonte is ordinary in WGLC (1.12).

**Reading:**
- **São Paulo and Belém stand out.** Both have about one and three quarter times the ground strokes of the land around them, in every one of the seven years, and only 4 random places in 1,000 do as much. For São Paulo that fits a study with Brazil's own network, which found 60 to 100 % more flashes over three large cities of the south-east than around them in the summers of 2000-2002 (Naccarato, Pinto and Pinto, 2003, https://doi.org/10.1029/2003GL017496 ; read from its abstract).
- **Belo Horizonte (1.31) is at the edge:** about one random place in twenty does as much. Not shown.
- **The Tucuruí reservoir (1.35 here, 1.41 in WGLC) stands out from copies of its own shape:** about 1 in 100 here and 1 in 200 in WGLC do as much. With four waters tried, one such result is a hint, not proof.
- **The other cities and waters show nothing.** Brasília, Curitiba, Manaus, Porto Alegre, Goiânia, Salvador, Lagoa Mirim, Sobradinho and Itaipu are within a few percent of 1 or well inside what random places do. Rio de Janeiro and Fortaleza are below 1, but about one random place in ten or twenty is as low.
- **"All twelve together, 1.16" should not be read as a city effect:** it rests on two cities.

**What could mislead:**
- **This does not show that the city is the cause.** São Paulo lies on a plateau just behind a steep coastal range, and Belém on a river mouth where sea and river breezes meet. Either could gather storms with no city there. The test cannot separate ground from city.
- **Coast cities are compared with inland land.** For Rio, Salvador, Fortaleza and Recife the "land around" lies inland; Recife's 0.31 says the coast strip is drier in lightning than the inland, not something about the city.
- **Two or three cells per city.** A city centre can sit near a cell's edge, and the cells also hold countryside.
- **Reservoirs are long and narrow.** Only the cells whose centre is on the water count, and each still holds much land.
- **Seven years.** Over Spain this grid may underrate one side of a region (`countries/ES/quality.md`).

Lakes and reservoirs: Natural Earth, public domain, https://www.naturalearthdata.com . City centres: typed in by hand, to a hundredth of a degree.
