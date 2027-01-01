# Does lightning strike the same spot again? The plan

Written on 2027-01-01, before any count of repeated spots was made. Only the quality of the files had been looked at: gaps, doubles, and how exactly strikes are placed.

**Why:** in 1933 the Finnish engineer P. O. Sulin wrote that lightning strikes again and again where underground water veins cross. Before asking about the veins, ask the simpler question: away from tall things, does it come back to the same spot at all?

**Data:** single ground strikes around Kennedy Space Center, Florida, from NASA's weather archive.
- Main: the MERLIN network, 30 May 2017 to December 2026.
- To repeat it: the older CGLSS network, 2010 to April 2017 (earlier files give no error sizes).
- Area: within 30 km of 28.55 N, 80.65 W. Only strikes whose error ellipse has a long half-axis of 0.2 km or less.
- Tall things: the US aviation authority's list of obstacles (FAA Digital Obstacle File). Water: the US Census Bureau's water areas.

**The count:** pairs of strikes on *different days* that lie within 100 metres of each other. Strokes of one flash, and one storm standing still, can then not count as a return.

**What chance would give:** move every day's whole pattern 300 to 600 metres in a random direction, and count again, 1,000 times. The storms, the seasons and the wide pattern stay. Only the exact spots are lost. Moves are whole arc seconds, because the files are rounded to those.

**Edges:** the chosen ground has shores and holes around obstacles. A strike moved over the edge is lost, and that alone would make chance look too low. So the number compared is a ratio: cross-day pairs within 100 metres, against cross-day pairs 300 to 600 metres apart, each divided by how much ground there was to find them on. Without repeated spots it is 1. The same ratio is worked out for every one of the 1,000 moved copies, after cutting them to the same ground.

**Main test (chance under 5 %):** dry land, more than 500 metres from every listed obstacle. Are there more pairs than chance gives?

**Others (chance under 1 % each):**
1. The same with CGLSS, 2010-2017.
2. Across the two networks: does a MERLIN strike lie within 100 metres of an old CGLSS strike more often than chance gives?

**Checks that must come out right, or the main result does not count:**
- The sea, more than 1 km from land: no repeated spots. If there are, the network itself favours some spots.
- Within 500 metres of obstacles of 100 metres or more: clearly more pairs. If not, the method is blind.
- Made-up data without repeated spots: the test should say "yes" about 5 times in 100.

**If the main answer is yes,** it says that something at those spots draws lightning, and not what it is. Trees, poles, masts under the list's limits and water all remain possible. The list leaves out most things under 61 metres (200 feet). **If it is no,** say how large a share of returning strikes could still hide.

## Changed on 1 January 2027, after the first number
The first run gave 0.99 for the land and 0.95 for its moved copies, and would have been called a clear yes. But the copies should have given about 1. Strikes had been chosen first and moved after, so the copies still lost strikes along every shore and hole. The run was stopped there, before the sea, the obstacles and CGLSS.

Now the copies are made from **all** the strikes, also those over water and near obstacles, and cut to the chosen ground **after** the move, as the real strikes are. So that towers do not spill their strikes over the land, strikes within 150 metres of an obstacle are first thinned to the density 300 to 600 metres from it. The questions, the limits and the checks are the same.
