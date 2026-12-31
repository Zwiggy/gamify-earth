# Does lightning in Finland strike more often near springs?

**No, not at a scale of 200 metres.** Near springs it strikes 0.98 times as often as chance, with a range of 0.92 to 1.04. The rules were [written down and published](plan.md) before the count.

| Near | Strokes | Times chance | 95 % range | 99 % range | |
|---|---|---|---|---|---|
| Check: masts of 150 m or more, within 300 m | 206 | **10.0** | 8.0-12.3 | 7.6-12.9 | the method works |
| **A spring, within 200 m (main test)** | 11,911 | **0.98** | 0.92-1.04 | 0.91-1.05 | **no effect** |
| The same, away from all towers | 11,671 | 0.98 | 0.93-1.04 | 0.91-1.05 | no effect |
| A spring, within 500 m | 62,988 | 0.97 | 0.92-1.02 | 0.91-1.03 | no effect |
| A group of three or more springs, within 200 m | 250 | 0.94 | 0.80-1.08 | 0.77-1.14 | no effect, few strokes |
| Inside a groundwater area | 25,745 | 0.99 | 0.94-1.03 | 0.93-1.05 | no effect |
| The same, away from all towers | 24,261 | 0.98 | 0.94-1.03 | 0.92-1.04 | no effect |
| A long line in the bedrock, within 500 m | 158,850 | 1.01 | 0.99-1.02 | 0.99-1.03 | no effect |
| A crossing of two such lines, within 500 m | 8,000 | 1.04 | 0.99-1.09 | 0.97-1.11 | no effect |

**Made-up springs** (the whole map moved 2-4 km, 20 times) landed between 0.975 and 1.010. The real springs, 0.979, fall among them.

**Described only:** positive strokes, 1.08 near springs, and negative ones, 0.97. No range was worked out for these, so nothing can be read into them.

## What this does and does not say
- **It says:** springs, groundwater areas and long bedrock lines do not draw clearly more lightning from hundreds of metres around. More than about 4 % extra within 200 metres of springs is unlikely.
- **It does not test P. O. Sulin's claim of 1933,** that lightning strikes again and again where underground water veins cross. A vein is a few metres wide, and these strokes are placed to within about 200 metres. If a crossing only decides which spot is hit within a stand of trees, this count cannot see it.
- **A spring is not a crossing.** It is only the nearest thing on an open map.
- **What would test it:** exact strike points (struck trees and poles, or a network that places strikes to within tens of metres), and veins mapped by someone who does not know where lightning has struck.

**Data:** lightning, Finnish Meteorological Institute, CC BY 4.0. Springs and groundwater areas, Finnish Environment Institute (Syke), CC BY 4.0. Bedrock lines and soil map, Geological Survey of Finland (GTK), CC BY 4.0. Towers, OpenStreetMap contributors, ODbL. Outline, Natural Earth. All numbers: [result.json](result.json). Run it again: `test.py`.
