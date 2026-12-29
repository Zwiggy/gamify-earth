# Lithuania: what does lightning prefer?
Ground strokes inside Lithuania, May to September, 2014-2026: 658,857 strokes.

**Method:** count strokes within a radius of a tall structure, then move
the structures 3-8 km in a random direction and count again (300 times
for the primary test, 200 for sensitivities). 1.00 means no different
from chance. Ranges (95%) treat the observed count as Poisson around the
chance mean. Moving the sites rather than the strokes is the same
relative displacement; sites near the coast or border can move into
lower-density areas, which if anything flatters the ratio slightly, so
the distance-band decay below is the real check.

The structures are the non-turbine structures in OpenStreetMap with a
height tag of 150 m or more in Lithuania, deduplicated (the Vilnius TV
Tower appears twice in OSM): 14 sites, from the 326 m Vilnius TV Tower
down to two 150 m masts. OSM height tagging in Lithuania is sparse
(about 5% of mast/tower/chimney objects carry a height), so this list
is a lower bound biased toward broadcast masts; the committed
`osm-sites.csv` is the exact input (OpenStreetMap contributors, ODbL 1.0,
extracted 2026-12-29 via Overpass).

| Strokes used | Within 300 m | Expected by chance | Times chance | Range |
|---|---|---|---|---|
| **All ground strokes (primary)** | 139 | 39.2 | **3.5** | 3.0-4.1 |
| Stated error 0.5 km or less (337,678 strokes) | 96 | 21.8 | **4.4** | 3.5-5.3 |
| Stated error 0.2 km or less (78,937 strokes) | 15 | 3.1 | **4.9** | 2.4-7.4 |
| Structures 100 m or more (36 sites), all strokes | 207 | 101.3 | 2.0 | 1.8-2.3 |

Distance decay for the 14 primary sites: 3.5x within 300 m, 2.3x within
500 m, 1.5x within 1 km, 1.2x within 2 km — the effect concentrates at
the structure, as a real attraction should. Per site within 300 m:
Vilnius TV Tower 30, Visaginas mast 31, Šiauliai mast 16, the rest 1-9.
`close-up.png` shows the clearest case: around the Vilnius TV Tower in
2022-2026, 13 of the 223 ground strokes in the 8 x 8 km frame fall
within 300 m of the tower.

**Wind turbines.** OSM lists 757 turbines in Lithuania but only 40 carry
a start date. For those 40, counting only strokes from each turbine's
start year onward: 117 observed against 48.0 expected, **2.4x chance**
(2.0-2.9). All 757 turbines without time filtering give 1.2x, diluted
by strokes that fell before the turbines existed and by the undated
majority. The dated subset is small and mostly recent, so 2.4x is a
lower-bound-flavoured estimate, not a precise turbine effect.

**Reading:** the method sees tall structures clearly in Lithuania, more
strongly than in Estonia (2.3x primary there), and sees them better the
better the strokes are located. A second, ground-type test (bogs or
elevation) was not done: no licence-clean Lithuanian bog/elevation
dataset was verified keyless in the time available — geoportal.lt GRPK
open data is CC BY 4.0 but whether the open extract carries heights was
not verified, and no account or terms were accepted to find out. That
is stated plainly rather than filled with a weaker test.

**Still open:** whether the ground itself matters — the map's bright
east and dark south-west hint at storm-track and sensor-geometry
effects that this data, with median stated error 0.4-1.0 km, cannot
separate from ground-type effects a few hundred metres wide.

Structures: OpenStreetMap contributors, ODbL 1.0 (`osm-sites.csv`,
`osm-turbines.csv`, extracted 2026-12-29). Lightning: Finnish
Meteorological Institute and Lithuanian Hydrometeorological Service
(NORDLIS), CC BY 4.0. Reproduce with `test.py` (needs the raw season
files from `fetch.py`, which are not committed).
