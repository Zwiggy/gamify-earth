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

**Reading:**
- **São Paulo and Belém stand out.** Both have about one and three quarter times the ground strokes of the land around them, in every one of the seven years, and only 4 random places in 1,000 do as much. For São Paulo that fits a study with Brazil's own network, which found 60 to 100 % more flashes over three large cities of the south-east than around them in the summers of 2000-2002 (Naccarato, Pinto and Pinto, 2003, https://doi.org/10.1029/2003GL017496 ; read from its abstract).
- **Belo Horizonte (1.31) and the Tucuruí reservoir (1.35) are at the edge:** about one random place in twenty does as much. Not shown.
- **The other cities and waters show nothing.** Brasília, Curitiba, Manaus, Porto Alegre, Goiânia, Salvador, Lagoa Mirim, Sobradinho and Itaipu are within a few percent of 1 or well inside what random places do. Rio de Janeiro and Fortaleza are below 1, but about one random place in ten or twenty is as low.
- **"All twelve together, 1.16" should not be read as a city effect:** it rests on two cities.

**What could mislead:**
- **This does not show that the city is the cause.** São Paulo lies on a plateau just behind a steep coastal range, and Belém on a river mouth where sea and river breezes meet. Either could gather storms with no city there. The test cannot separate ground from city.
- **Coast cities are compared with inland land.** For Rio, Salvador, Fortaleza and Recife the "land around" lies inland; Recife's 0.31 says the coast strip is drier in lightning than the inland, not something about the city.
- **Two or three cells per city.** A city centre can sit near a cell's edge, and the cells also hold countryside.
- **Reservoirs are long and narrow.** Only the cells whose centre is on the water count, and each still holds much land.
- **Seven years,** and one network. Over Spain this grid may underrate one side of a region (`countries/ES/quality.md`).

Lakes and reservoirs: Natural Earth, public domain, https://www.naturalearthdata.com . City centres: typed in by hand, to a hundredth of a degree.
