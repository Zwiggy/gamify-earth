# Zimbabwe: what does lightning prefer?
The data is a count per day in cells of about 28 km (26 to 27 km east to west), so it cannot see a mast. It can see things 30 km wide or more. So the test asks: do Lake Kariba, the eastern highlands and Zimbabwe's biggest cities get a different amount of lightning from the land around them?

**Method:** for a city, take the cells whose centre is within 25 km of the city centre and compare strokes per km² with the land cells 50 to 150 km away. For Lake Kariba, take the cells whose centre is on the lake and compare with the land cells within 100 km; the lake is taken whole, also the part in Zambia. For the eastern highlands, take the cells in Zimbabwe east of 32.5 E between 18 S and 20.5 S (Nyanga to Chipinge, along the Mozambique border) and compare with the land cells within 100 km, on both sides of the border. 1.00 means no different. Land is any cell whose centre is in Zimbabwe or a neighbouring country (with Malawi) and not on a lake. The range (95 %) comes from resampling the seven years 2,000 times. `test.py` does all of it, on ground strokes 2019-2025, and then the same on WGLC (WWLLN network) as a second opinion.

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Harare | 3 | 4.77 | 86 | 4.80 | 0.99 | 0.84-1.17 | 2 of 7 |
| Bulawayo | 2 | 5.48 | 88 | 5.61 | 0.98 | 0.80-1.27 | 1 of 7 |
| Mutare | 3 | 5.30 | 84 | 5.10 | 1.04 | 0.87-1.23 | 4 of 7 |
| All three cities together | 8 | 5.15 | 240 | 5.25 | 0.98 | 0.87-1.10 | 3 of 7 |
| Lake Kariba | 6 | 4.43 | 108 | 5.37 | 0.83 | 0.71-0.96 | 1 of 7 |
| The eastern highlands | 15 | 4.09 | 107 | 4.89 | 0.84 | 0.79-0.89 | 0 of 7 |

**The same in WGLC**, on the same cells and years:

| Place (WGLC) | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Harare | 3 | 0.27 | 86 | 0.28 | 0.96 | 0.78-1.12 | 4 of 7 |
| Bulawayo | 2 | 0.26 | 88 | 0.26 | 1.01 | 0.68-1.50 | 2 of 7 |
| Mutare | 3 | 0.34 | 84 | 0.35 | 0.96 | 0.76-1.22 | 3 of 7 |
| Lake Kariba | 6 | 0.33 | 108 | 0.33 | 1.00 | 0.83-1.24 | 3 of 7 |
| The eastern highlands | 15 | 0.25 | 107 | 0.35 | 0.72 | 0.63-0.79 | 0 of 7 |

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from the land around it with no city, lake or mountain there at all. So each test was also run on 1,000 random places in Zimbabwe (points drawn evenly over the country), in both networks:
- for the cities, the same city test. In FLASHMAP the middle one is at 0.97; one in twenty is at 1.22 or more, one in twenty at 0.75 or less. In WGLC: 0.95, 1.30 and 0.66.
- for Lake Kariba, a round patch of land 38 km in radius, as large as the lake, against the land within 100 km of it. One in twenty is at 1.15 or more and one in twenty at 0.81 or less in FLASHMAP (1.22 and 0.72 in WGLC).
- for the highlands, their own shape moved to each random place (keeping the cells that fall on land, and only places where at least half of them do). One in twenty is at 1.16 or more and one in twenty at 0.84 or less in FLASHMAP (1.18 and 0.79 in WGLC).

| Place | FLASHMAP | Random places as far from 1, same side | WGLC | Random places as far from 1, same side |
|---|---|---|---|---|
| Harare | 0.99 | 554 of 1000 | 0.96 | 528 of 1000 |
| Bulawayo | 0.98 | 512 of 1000 | 1.01 | 392 of 1000 |
| Mutare | 1.04 | 309 of 1000 | 0.96 | 526 of 1000 |
| All three cities together | 0.98 | 517 of 1000 | 0.98 | 554 of 1000 |
| Lake Kariba | 0.83 | 64 of 1000 | 1.00 | 413 of 1000 |
| The eastern highlands | 0.84 | 49 of 1000 | 0.72 | 21 of 1000 |

**Reading:**
- **The eastern highlands get less ground lightning than the land around them**, in both networks: 0.84 in FLASHMAP and 0.72 in WGLC, below 1 in all seven years in both. Only 49 random places in 1,000 are as low in FLASHMAP, and 21 in WGLC. This is the only result that both networks back, and it is near the one-in-twenty line in FLASHMAP.
- **Lake Kariba shows nothing that holds:** 0.83 in FLASHMAP, which 64 random patches in 1,000 match, and exactly 1.00 in WGLC. These are the figures the Zambia pull request got for the same lake (0.83 and 1.00), so the code here agrees with that work. WGLC's share of FLASHMAP is highest around the lake (`quality.md`), which fits the two networks parting here.
- **Harare, Bulawayo and Mutare show nothing.** All three are within 4 % of the land around them in both networks, and about half of the random places are as far from 1.
- **Six places were tested.** At the one-in-twenty line, one of them could pass by chance.

**What could mislead:**
- **Why the highlands are darker is not shown.** The test cannot say whether the mountains do it. The highland cells are also at the country's edge, where the land around is partly Mozambique's lowlands to the east and partly the dark country just west of the highlands (`quality.md`: Zimbabwe's darkest cells are at 19.9 to 20.4 S, 32.4 E). The choice of box, east of 32.5 E from 18 to 20.5 S, was made after seeing the map, so the result is weaker than its count of random places suggests.
- **The north-south slope between the networks** (`quality.md`) changes WGLC's ratios a little where the land around lies more to the north or south than the place; the controls are run in both networks, so they carry the same slope.
- **Lake Kariba lies on the border,** and its land around is partly in Zambia. Its control patches are round and on land in Zimbabwe; the lake is long and narrow.
- **Two or three cells per city.** A city centre can sit near a cell's edge, and the cells also hold countryside.
- **No smaller lakes could be tested.** Natural Earth's 1:10 million lakes hold only Lake Kariba inside Zimbabwe.
- **The end of 2025 seems to be missing strokes in FLASHMAP** (see `quality.md`); if it lowers every place by the same share, the ratios do not change, but that was not checked.
- **Seven years,** and one network for the map.

Lakes and reservoirs: Natural Earth, public domain, https://www.naturalearthdata.com . City centres: typed in by hand, to a hundredth of a degree. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
