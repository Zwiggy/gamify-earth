# Spain: what does lightning prefer?
Two tests at two scales. This one covers the whole country with world grids whose cells are about 28 by 21 km, so it can see things 30 km wide or more: big cities, mountain ranges, islands, the coast. [The other](test-andalusia.md) covers Andalusia with single flashes from Spain's own network, and can see a wind turbine.

**Method:** for a city, or the highest peak of a mountain range, take the land cells within 25 km and compare strokes per km² with the land cells 50 to 150 km away. For an island, its cells against the sea within 100 km. 1.00 means no different. Every row is run in both world networks, on 2019-2025. The range (95 %) comes from resampling the seven years 2,000 times (`test_country.py`). The list is the seven biggest city areas, and the top of each big range. Each row was chosen before its own figure was seen, but the map was already known to be bright in the north-east. The Maestrazgo is in the list because amsalejandro27 ([second-map](second-map/quality.md)) quoted Spain's weather service AEMET, which puts the country's peak there.

| Place | Network | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the area around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|---|
| Madrid | FLASHMAP | 3 | 0.68 | 108 | 0.83 | 0.82 | 0.73-0.92 | 2 of 7 |
| Madrid | WGLC | 3 | 0.15 | 108 | 0.19 | 0.81 | 0.66-1.00 | 2 of 7 |
| Barcelona | FLASHMAP | 2 | 1.73 | 50 | 1.92 | 0.90 | 0.66-1.29 | 2 of 7 |
| Barcelona | WGLC | 2 | 0.43 | 50 | 0.64 | 0.66 | 0.51-0.89 | 1 of 7 |
| Valencia | FLASHMAP | 3 | 2.27 | 63 | 1.65 | 1.37 | 1.02-1.72 | 6 of 7 |
| Valencia | WGLC | 3 | 0.95 | 63 | 0.48 | 1.97 | 1.45-2.69 | 6 of 7 |
| Seville | FLASHMAP | 2 | 0.39 | 87 | 0.40 | 0.99 | 0.54-1.55 | 3 of 7 |
| Seville | WGLC | 2 | 0.10 | 87 | 0.10 | 1.04 | 0.58-1.67 | 3 of 7 |
| Zaragoza | FLASHMAP | 3 | 1.49 | 112 | 1.77 | 0.84 | 0.66-1.04 | 1 of 7 |
| Zaragoza | WGLC | 3 | 0.43 | 112 | 0.46 | 0.95 | 0.57-1.27 | 1 of 7 |
| Málaga | FLASHMAP | 2 | 0.65 | 59 | 0.36 | 1.82 | 0.96-3.08 | 4 of 7 |
| Málaga | WGLC | 2 | 0.24 | 59 | 0.10 | 2.39 | 0.73-5.49 | 3 of 7 |
| Bilbao | FLASHMAP | 4 | 1.30 | 64 | 1.19 | 1.10 | 0.79-1.56 | 1 of 7 |
| Bilbao | WGLC | 4 | 0.26 | 64 | 0.25 | 1.04 | 0.73-1.37 | 3 of 7 |
| All seven cities together | FLASHMAP | 19 | 1.26 | 479 | 1.13 | 1.11 | 1.02-1.20 | 6 of 7 |
| All seven cities together | WGLC | 19 | 0.38 | 479 | 0.30 | 1.27 | 1.09-1.46 | 5 of 7 |
| Aneto (Pyrenees) | FLASHMAP | 3 | 2.63 | 112 | 1.59 | 1.66 | 1.43-1.81 | 6 of 7 |
| Aneto (Pyrenees) | WGLC | 3 | 0.76 | 112 | 0.48 | 1.58 | 1.33-1.80 | 6 of 7 |
| Torre Cerredo (Cantabrian range) | FLASHMAP | 4 | 0.74 | 69 | 0.80 | 0.93 | 0.72-1.15 | 2 of 7 |
| Torre Cerredo (Cantabrian range) | WGLC | 4 | 0.08 | 69 | 0.13 | 0.62 | 0.46-0.82 | 1 of 7 |
| Moncayo (Iberian range) | FLASHMAP | 3 | 1.49 | 109 | 1.50 | 0.99 | 0.90-1.06 | 4 of 7 |
| Moncayo (Iberian range) | WGLC | 3 | 0.31 | 109 | 0.35 | 0.87 | 0.70-0.96 | 1 of 7 |
| **Peñarroya (Maestrazgo)** | FLASHMAP | 3 | 3.10 | 87 | 1.70 | 1.82 | 1.33-2.49 | 7 of 7 |
| **Peñarroya (Maestrazgo)** | WGLC | 3 | 0.92 | 87 | 0.51 | 1.81 | 1.40-2.39 | 7 of 7 |
| Peñalara (Central range) | FLASHMAP | 2 | 0.95 | 109 | 0.82 | 1.17 | 1.01-1.37 | 5 of 7 |
| Peñalara (Central range) | WGLC | 2 | 0.22 | 109 | 0.17 | 1.29 | 1.18-1.46 | 7 of 7 |
| Mulhacén (Sierra Nevada) | FLASHMAP | 3 | 0.40 | 63 | 0.50 | 0.80 | 0.59-0.94 | 1 of 7 |
| Mulhacén (Sierra Nevada) | WGLC | 3 | 0.08 | 63 | 0.13 | 0.60 | 0.42-0.75 | 0 of 7 |
| All six peaks together | FLASHMAP | 18 | 1.53 | 467 | 1.17 | 1.31 | 1.20-1.46 | 7 of 7 |
| All six peaks together | WGLC | 18 | 0.39 | 467 | 0.31 | 1.26 | 1.12-1.43 | 6 of 7 |
| Mallorca | FLASHMAP | 8 | 2.03 | 76 | 2.08 | 0.98 | 0.75-1.19 | 5 of 7 |
| Mallorca | WGLC | 8 | 0.74 | 76 | 0.71 | 1.04 | 0.81-1.27 | 4 of 7 |
| Ibiza | FLASHMAP | 1 | 1.62 | 50 | 1.77 | 0.92 | 0.68-1.15 | 3 of 7 |
| Ibiza | WGLC | 1 | 0.57 | 50 | 0.64 | 0.89 | 0.63-1.12 | 3 of 7 |

**The control, and it decides the reading.** The ranges above only cover the difference between years. Spain's lightning changes a lot from place to place with no city or summit there. So the same circles were laid round every land cell of Spain and every corner between cells (`tools/moved.py`). Places overlap, so they are not that many separate trials. The islands' shapes were moved over open sea.

| Place | Network | Times the land around | Places tried | Middle | 95 % between | Lowest and highest | As far from 1, same side |
|---|---|---|---|---|---|---|---|
| Madrid | FLASHMAP | 0.823 | 1718 | 0.96 | 0.57-1.74 | 0.438-3.02 | 378 |
| Madrid | WGLC | 0.806 | 1718 | 0.95 | 0.53-1.88 | 0.319-4.32 | 477 |
| Barcelona | FLASHMAP | 0.903 | 1718 | 0.96 | 0.57-1.74 | 0.438-3.02 | 656 |
| Barcelona | WGLC | 0.661 | 1718 | 0.95 | 0.53-1.88 | 0.319-4.32 | 188 |
| Valencia | FLASHMAP | 1.374 | 1718 | 0.96 | 0.57-1.74 | 0.438-3.02 | 145 |
| Valencia | WGLC | 1.971 | 1718 | 0.95 | 0.53-1.88 | 0.319-4.32 | 33 |
| Seville | FLASHMAP | 0.990 | 1718 | 0.96 | 0.57-1.74 | 0.438-3.02 | 969 |
| Seville | WGLC | 1.041 | 1718 | 0.95 | 0.53-1.88 | 0.319-4.32 | 593 |
| Zaragoza | FLASHMAP | 0.841 | 1718 | 0.96 | 0.57-1.74 | 0.438-3.02 | 433 |
| Zaragoza | WGLC | 0.949 | 1718 | 0.95 | 0.53-1.88 | 0.319-4.32 | 854 |
| Málaga | FLASHMAP | 1.823 | 1718 | 0.96 | 0.57-1.74 | 0.438-3.02 | 31 |
| Málaga | WGLC | 2.394 | 1718 | 0.95 | 0.53-1.88 | 0.319-4.32 | 13 |
| Bilbao | FLASHMAP | 1.098 | 1718 | 0.96 | 0.57-1.74 | 0.438-3.02 | 461 |
| Bilbao | WGLC | 1.043 | 1718 | 0.95 | 0.53-1.88 | 0.319-4.32 | 586 |
| Aneto (Pyrenees) | FLASHMAP | 1.658 | 1718 | 0.96 | 0.57-1.74 | 0.438-3.02 | 60 |
| Aneto (Pyrenees) | WGLC | 1.584 | 1718 | 0.95 | 0.53-1.88 | 0.319-4.32 | 100 |
| Torre Cerredo (Cantabrian range) | FLASHMAP | 0.928 | 1718 | 0.96 | 0.57-1.74 | 0.438-3.02 | 753 |
| Torre Cerredo (Cantabrian range) | WGLC | 0.617 | 1718 | 0.95 | 0.53-1.88 | 0.319-4.32 | 124 |
| Moncayo (Iberian range) | FLASHMAP | 0.988 | 1718 | 0.96 | 0.57-1.74 | 0.438-3.02 | 956 |
| Moncayo (Iberian range) | WGLC | 0.869 | 1718 | 0.95 | 0.53-1.88 | 0.319-4.32 | 641 |
| **Peñarroya (Maestrazgo)** | FLASHMAP | 1.823 | 1718 | 0.96 | 0.57-1.74 | 0.438-3.02 | 31 |
| **Peñarroya (Maestrazgo)** | WGLC | 1.809 | 1718 | 0.95 | 0.53-1.88 | 0.319-4.32 | 55 |
| Peñalara (Central range) | FLASHMAP | 1.169 | 1718 | 0.96 | 0.57-1.74 | 0.438-3.02 | 327 |
| Peñalara (Central range) | WGLC | 1.292 | 1718 | 0.95 | 0.53-1.88 | 0.319-4.32 | 222 |
| Mulhacén (Sierra Nevada) | FLASHMAP | 0.796 | 1718 | 0.96 | 0.57-1.74 | 0.438-3.02 | 312 |
| Mulhacén (Sierra Nevada) | WGLC | 0.601 | 1718 | 0.95 | 0.53-1.88 | 0.319-4.32 | 108 |
| Mallorca (8 cells) | FLASHMAP | 0.975 | 891 | 0.96 | 0.57-1.53 | 0.360-3.29 | 478 |
| Mallorca (8 cells) | WGLC | 1.044 | 891 | 0.96 | 0.51-1.61 | 0.292-2.53 | 334 |
| Menorca (0 cells) | both | not testable | 0 | | | | |
| Ibiza (1 cells) | FLASHMAP | 0.915 | 1048 | 0.93 | 0.42-1.91 | 0.153-4.04 | 501 |
| Ibiza (1 cells) | WGLC | 0.886 | 1048 | 0.93 | 0.34-2.11 | 0.093-3.79 | 474 |

And for the groups: as many random places on mainland Spain and the Balearics, taken together.

| Group | Network | Times the land around | Middle of 1,000 random groups | 95 % between | Random groups as high |
|---|---|---|---|---|---|
| All seven cities together | FLASHMAP | 1.11 | 1.01 | 0.77-1.39 | 275 of 1000 |
| All seven cities together | WGLC | 1.27 | 1.00 | 0.74-1.54 | 148 of 1000 |
| All six peaks together | FLASHMAP | 1.31 | 1.02 | 0.76-1.43 | 72 of 1000 |
| All six peaks together | WGLC | 1.26 | 1.01 | 0.71-1.63 | 170 of 1000 |

**Reading:**
- **The Maestrazgo stands out.** The land around Peñarroya, in the mountains between Teruel and Castellón, has 1.8 times the strokes of the land around it, in both networks and in every one of the seven years. Only 31 of 1,718 places here do as much, and 55 in WGLC. Fifteen places were tried, so one at 2 or 3 in 100 could come up by luck. What speaks against luck is that Spain's own network, with other sensors and in other years (2003-2012), had its peak there too.
- **The central Pyrenees are a weaker case:** 1.66 and 1.58, above 1 in six of seven years; 3 to 6 places in 100 do as much. A hint.
- **Mountains as such: not shown.** The six peaks together have 1.3 times the strokes around them, but 72 random groups in 1,000 do as much here and 170 in WGLC. Sierra Nevada, with the highest peak on the mainland, is below 1 in both.
- **Cities: not shown.** Together 1.11 and 1.27, which random groups often match (275 and 148 in 1,000).
- **Málaga and Valencia look high but do not hold up well.** Málaga has the highest figures of all (1.82 and 2.39), but is above 1 in only four and three of the seven years, so a few storms make it. Valencia is rare in WGLC (33 places) and not here (145). Both are coast cities compared with land behind them.
- **Mallorca and Ibiza get as much as the sea around them.** Menorca is too small for these cells.
- **The coast could not be tested.** The coast strip fits nowhere inland, and many inland cells have as little lightning as the coast does.

**What could mislead:**
- **The groups pool all their cells,** so a place in a stormy region weighs more. Taking the mean of the ratios instead (`tools/around.py`) gives 1.12 and 1.27 for the cities and 1.23 and 1.13 for the peaks. Random groups as high: 151 and 39 of 1,000 for the cities, 39 and 167 for the peaks. Each is unusual in one network and not in the other, so the reading stays: not shown.
- **It does not show why the Maestrazgo is bright.** Mountains near a warm sea are one likely reason; this test cannot separate them, or say anything about the rock.
- **Two to four cells per place,** and a centre can sit near a cell's edge.
- **This network may see the west too dark** (`quality.md`). Comparing with land at most 150 km away limits that.
- **Seven years,** and the network found more strokes in the later ones.

**Can the grids see a mast?** No. amsalejandro27 tried it with 20 masts and towers of 80 to 220 m: 0.90 times chance, range 0.79 to 1.02 ([second-map/test.md](second-map/test.md)). Repeated in review with a new list from OpenStreetMap: 0.91 (0.81 to 1.03). Single flashes are needed, as in [Andalusia](test-andalusia.md): there the ground within 300 m of a wind turbine is struck 1.49 times as often as chance, and near communication towers 1.76 times.

City centres and summits: typed in by hand, to a hundredth of a degree. Lakes: Natural Earth, public domain. FLASHMAP: CC BY 4.0. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
