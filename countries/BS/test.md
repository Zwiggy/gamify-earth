# The Bahamas: what does lightning prefer?
**Masts cannot be tested here.** The data is a count per 0.1 degree cell, about 11 km. A mast's effect reaches a few hundred metres. So the first step asked for in AGENTS.md, showing that the method sees tall masts, is not possible, and nothing smaller than an island can be tested.

What can be asked at this scale: **does lightning prefer the islands to the sea around them?** Counts for 2016-2026 in the north-west and centre (23.5-27.3 N, 79.6-75.4 W), where the US network sees about equally well: 4,746,756 on 3,021 days.

**Method:** add up the counts in the cells whose centre is on an island. Then slide the island's outline 3 to 8 cells (about 30 to 90 km) in every direction where it lands wholly on open sea, at least 9 km from any land, and add up again. 1.00 means no different from the sea around. The ranges (95 %) come from resampling storm days. `test.py` does all of it.

| Island cells | Cells | Counted | By chance | Times chance | Range | Sea positions used |
|---|---|---|---|---|---|---|
| **Andros** | 45 | 231,268 | 142,446 | **1.62** | 1.48-1.78 | 23 |
| **Abaco** | 15 | 58,095 | 35,359 | **1.64** | 1.51-1.79 | 73 |
| **Grand Bahama** | 12 | 66,969 | 42,852 | **1.56** | 1.42-1.73 | 123 |
| Eleuthera, Cat Island, Exuma and Long Island | 10 | 18,384 | 18,347 | 1.00 | 0.91-1.09 | 108 |

**Reading:** the three large islands get about 1.6 times the lightning of the sea beside them. The long, narrow islands, a few kilometres wide, get no more than the sea. That fits the usual explanation, heated land drawing in sea breezes that build afternoon storms, which needs an island of some width. This test cannot tell that apart from anything else that differs between land and sea.

## Does a second network see the same?
Added in review. WGLC counts strokes with a different network (the worldwide WWLLN), on cells of about 9 km, 2010-2025. `second.py` runs the same test on it: the outline slid over open sea, years resampled.

| Island cells | Cells | Times the sea around, WGLC | Range | Sea positions used | Highest of them |
|---|---|---|---|---|---|
| **Andros** | 69 | **1.61** | 1.48-1.76 | 6 | 1.16 |
| **Abaco** | 19 | **1.35** | 1.21-1.53 | 95 | 1.38 |
| **Grand Bahama** | 16 | **1.35** | 1.24-1.48 | 189 | 1.28 |
| Eleuthera, Cat Island, Exuma and Long Island | 15 | 1.08 | 1.01-1.14 | 117 | 1.26 |

The second network agrees on the pattern: the three large islands stand out and the narrow ones do not. Andros is the same in both. Abaco and Grand Bahama are weaker here (1.35 against about 1.6), and a patch of open sea can by itself come out nearly as high as Abaco does (1.38), so the size of the effect on those two is less certain than the first table suggests.

**What could mislead:**
- The network detects a little less far from the United States. The sea positions lie on all sides where there is room, but not evenly: Andros has only 23 usable positions, mostly to its west and north.
- An island cell is one whose centre falls inside a coarse outline (Natural Earth). Cells are 11 km; coast cells are part sea. For the narrow islands most "island" cells are mostly water, which by itself pulls their result towards 1.
- The same storm crosses many cells, so cells are not independent. Resampling whole days allows for that.
- With all islands taken as one outline only 5 sea positions fit, so that figure (1.57) is not shown in the table.

Borders: Natural Earth, public domain. Comparison in quality.md: WGLC, Kaplan and Lau, https://doi.org/10.5281/zenodo.4774528
