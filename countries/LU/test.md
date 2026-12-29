# Luxembourg: what does lightning prefer?
The data is a count per month and 0.05 degree cell, about 3.6 by 5.6 km, 228 months, 2007-2025, cloud strokes probably included. Luxembourg is small: it has five masts of 200 m or more, standing in three cells. So this is a small test, and it says so.

**Can this see a mast?** Only just. In Finland and Denmark the ground within 300 metres of a tall mast was struck about eight times as often as chance. Spread over a cell of 20 km², that would add about a tenth to the cell's count, and less if cloud strokes, which do not come down the mast, are counted too. Germany, with the same data and 103 such cells, shows 5 % more (countries/DE/test.md).

**Method:** add up the strokes in the cells that hold a thing. Then move that set of cells 3 to 9 km in each of ten directions, never onto another listed cell, and add up again. 1.00 means no different from the cells beside. The ranges (95 %) come from resampling the 228 months. `test.py` does all of it.

| Cells that hold | Cells | Strokes | By chance | Times chance | Range |
|---|---|---|---|---|---|
| **A mast of 200 m or more** | 3 | 9,957 | 8,815 | **1.13** | 1.02-1.24 |
| One or more wind turbines | 33 | 97,114 | 97,239 | 1.00 | 0.96-1.03 |
| The centre of Luxembourg City (3 by 3 cells), against cells 20-40 km away | 9 | 25,157 | 24,454 | 1.03 | 0.80-1.28 |

The masts: Hosingen (300 m), Dudelange (285 m) and the three masts of the Junglinster long-wave station (215 m each, in one cell).

**Could any three cells do that?** Added in review; `chance.py`. Luxembourg has 98 cells with no listed mast or turbine, and every possible set of three of them, 152,096 sets, was compared with its surroundings in the same way. The middle one is 1.00 and 95 % of them lie between 0.90 and 1.14. **3.3 % come out as high as the three mast cells,** about one in thirty. The mast cells are each above their surroundings: Dudelange 1.21, Junglinster 1.08, Hosingen 1.10.

**Reading:** the three mast cells have 13 % more strokes than the cells beside them. That points the same way as Germany and is about the size a mast's pull would give, or a little more. But three cells is very few, and one set in thirty does as much with no mast at all. So **this is a hint that agrees with Germany, not a finding of its own.** In Germany, with 103 cells, the same effect is clear and is not caused by hills (`countries/DE/test.md`). Cells with wind turbines, 77 turbines in 33 cells, are no different from their neighbours. Luxembourg City cannot be told from the country around it; one city gives a range too wide to say anything.

**What could mislead, and it matters here:**
- **Three cells.** The range in the table only measures how the months vary. The luck of which three places these are is larger, as the count of all sets of three shows.
- **Masts stand on hills.** A transmitter is put on high ground, and high ground may draw more lightning with or without a mast. This test cannot separate the two; the test in Germany can, and finds no effect of hills. Turbines also stand on high ground here and show nothing, which speaks a little against the hill explanation, but they are half as tall or less.
- The counting changed over the years (quality.md). That raises and lowers all cells of a month together, so it should not favour mast cells.
- The heights are OpenStreetMap's tags and were not checked against another list. Turbines without the tag `generator:source=wind` are missed.
- Nothing was tested about the ground itself.

Masts and turbines: OpenStreetMap contributors, ODbL, https://www.openstreetmap.org/copyright , fetched 2026-12-28.
