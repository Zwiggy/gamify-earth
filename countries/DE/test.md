# Germany: what does lightning prefer?
The data is a count per month and 0.05 degree cell, about 3.5 by 5.6 km: 125,763,416 strokes in 228 months, 2007-2025, cloud strokes probably included.

**Can this see a mast?** Only just. In Finland and Denmark the ground within 300 metres of a tall mast was struck about eight times as often as chance. Spread over a cell of 20 km², that would add about a tenth to the cell's count, and less if cloud strokes, which do not come down the mast, are counted too. So the test asks whether cells that hold a mast have a few per cent more strokes than the cells beside them.

**Method:** add up the strokes in the cells that hold a thing. Then move that set of cells 3 to 9 km in each of fourteen directions, never onto another listed structure, and add up again. 1.00 means no different from the cells beside. The ranges (95 %) come from resampling the 228 months. `test.py` does all of it.

| Cells that hold | Cells | Strokes | By chance | Times chance | Range |
|---|---|---|---|---|---|
| A mast or tower of 300 m or more | 15 | 55,230 | 52,266 | 1.06 | 0.98-1.15 |
| **A mast or tower of 200 to 300 m** | 51 | 203,368 | 191,536 | **1.06** | 1.03-1.10 |
| A mast or tower of 150 to 200 m | 106 | 414,726 | 404,723 | 1.03 | 1.00-1.05 |
| A chimney of 150 m or more | 75 | 298,179 | 292,902 | 1.02 | 1.00-1.04 |
| **Any of these, 200 m or more** | 103 | 406,128 | 386,561 | **1.05** | 1.03-1.08 |
| The centre of a city of over 500,000 people, against cells 20-40 km away | 126 | 537,170 | 498,358 | 1.08 | 1.01-1.14 |
| The centre of a city of 200,000 to 500,000 | 225 | 803,319 | 775,708 | 1.04 | 0.97-1.10 |
| The centre of a city of 100,000 to 200,000 | 335 | 1,367,257 | 1,290,293 | 1.06 | 1.02-1.10 |

## The mast, or the hill it stands on?
Added in review. A transmitter is often put on high ground, so the hill could be what draws the lightning. `hills.py` tests that with open height data. It takes 2,000 sets of cells that hold no listed structure and compares each with the cells around it in the same way: first cells picked anywhere in Germany, then cells that stand as high above their surroundings as the mast cells do, at a like height above the sea.

| Cells that hold | Cells | Times the cells around | Random cells (95 %) | As high | Hills like theirs, no mast (95 %) | As high |
|---|---|---|---|---|---|---|
| **A mast or tower of 200 m or more** | 64 | **1.062** | 0.975-1.026 | 0 of 2,000 | 0.972-1.025 | 0 of 2,000 |
| A mast or tower of 150 to 200 m | 104 | 1.025 | 0.980-1.020 | 20 of 2,000 | 0.983-1.022 | 32 of 2,000 |
| A chimney of 150 m or more | 75 | 1.018 | 0.977-1.024 | 145 of 2,000 | 0.976-1.022 | 118 of 2,000 |
| **Any of these, 200 m or more** | 103 | **1.051** | 0.981-1.020 | 0 of 2,000 | 0.978-1.018 | 0 of 2,000 |

High ground by itself shows nothing at this scale. Sorted by how far a cell stands above its neighbours, the 18,125 cells with no listed structure stay between 0.996 and 1.006 times the cells around them, from the valleys to the highest summits.

**Reading:** cells with a mast or tower of 200 m or more have about 5 % more strokes than their neighbours, and the size is what a mast's pull on its nearest few hundred metres would give. **It is the mast and not the hill:** no set of like hills without a mast came out as high. The tallest group points the same way but has too few cells to be sure. Structures of 150 to 200 m show a weaker sign of the same. Chimneys show little. City centres have a few per cent more than the country 20 to 40 km away; the middle group does not clear 1.

**What could mislead, and it matters here:**
- **Hills are matched cell by cell,** on the highest point in a cell of about 20 km². A sharp summit inside a cell that is otherwise like its neighbours is not singled out, and small masts that are missing from the list may stand on some of the "empty" hills. That would make the difference smaller, not larger.
- Cities differ from the country around them in many ways: heat, dust, and also where they lie, often in river valleys. The test says nothing about why.
- The counting changed over the years (quality.md). That raises and lowers all cells of a month together, so it should not favour mast cells, but it means recent years weigh more.
- Structures with a height tag above 370 m were dropped as tagging mistakes: nothing in Germany is taller than 368 m. A city centre is the cell holding OpenStreetMap's city point and the eight cells around it.
- Nothing was tested about the ground itself.

Heights: Terrain Tiles on AWS (Tilezen), from SRTM (courtesy of the U.S. Geological Survey) and EU-DEM (produced using Copernicus data and information funded by the European Union), https://registry.opendata.aws/terrain-tiles/ . Masts, towers, chimneys and cities: OpenStreetMap contributors, ODbL, https://www.openstreetmap.org/copyright , fetched 2026-12-28. Comparison in quality.md: Danish Meteorological Institute, CC BY 4.0.
