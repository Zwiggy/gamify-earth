# Lithuania: what does lightning prefer?
Ground strokes in May to September, 2014-2026: 1,266,316 in the box around
Lithuania, 658,857 of them inside the country.

**Method:** count strokes within a radius of a tall structure, then move
the strokes 3-8 km in a random direction and count again, 100 times. 1.00
means no different from chance. The 95 % ranges come from resampling whole
storm days 2,000 times, because one flash can give several strokes at the
same spot. `storms.py` does all of it, on every ground stroke in the box
`fetch.py` asks for.

The structures are the non-turbine structures in OpenStreetMap with a
height tag of 150 m or more in Lithuania, from the 326 m Vilnius TV Tower
down. Masts within 300 m of each other count as one site: 12 sites. OSM
height tagging in Lithuania is sparse (about 5% of mast/tower/chimney
objects carry a height), so this list is a lower bound biased toward
broadcast masts; the committed `osm-sites.csv` is the exact input
(OpenStreetMap contributors, ODbL 1.0, extracted 2026-12-29 via Overpass).

| Near | Sites | Strokes | By chance | Times chance | Range |
|---|---|---|---|---|---|
| **Structures of 150 m or more, within 300 m** | 12 | 130 | 34.2 | **3.8** | 2.7-5.1 |
| The same, stated error 0.5 km or less | 12 | 90 | 18.2 | **5.0** | 3.3-6.9 |
| The same, stated error 0.2 km or less | 12 | 14 | 3.3 | 4.2 | 1.7-7.7 |
| The same, within 500 m | 12 | 219 | 95.3 | 2.3 | 1.8-2.8 |
| The same, within 1 km | 12 | 543 | 371.9 | 1.5 | 1.3-1.7 |
| The same, within 2 km | 12 | 1715 | 1470.6 | 1.2 | 1.05-1.3 |
| Without the Vilnius TV Tower and the Visaginas mast, within 300 m | 10 | 69 | 26.1 | 2.6 | 1.9-3.6 |
| Structures of 100 to 150 m, within 300 m | 19 | 60 | 54.8 | 1.1 | 0.8-1.4 |

The effect concentrates at the structure and fades with distance, as a real
attraction should. The Vilnius TV Tower (30 strokes) and the Visaginas mast
(31) carry nearly half of it, but it stands without them. Structures of
100 to 150 m show nothing clear. `close-up.png` shows the clearest case:
around the Vilnius TV Tower in 2022-2026, 13 of the 223 ground strokes in
the 8 x 8 km frame fall within 300 m of the tower.

**Changed in review.** The first version (`test.py`) counted masts standing
side by side as separate sites, so a stroke near three of them counted three
times, and its ranges treated strokes as independent: 14 sites, 3.5 times
chance (3.0-4.1). It also gave 2.0 for "100 m or more", but that came from
the tallest masts inside that group.

**Wind turbines.** OSM lists 757 turbines in Lithuania but only 40 carry
a start date. For those 40, counting only strokes from each turbine's
start year onward: 111 observed against 46.7 expected, **2.4x chance**
(1.7-3.1). All 757 turbines without time filtering give 1.2x, diluted
by strokes that fell before the turbines existed and by the undated
majority. The dated subset is small and mostly recent, so 2.4x is a
lower-bound-flavoured estimate, not a precise turbine effect.

**Reading:** the method sees tall structures clearly in Lithuania, about as
strongly as in Estonia (with stated error 0.5 km or less: 5.0 here, 4.5
there; the ranges overlap). A second, ground-type test (bogs or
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
(NORDLIS), CC BY 4.0. Reproduce with `storms.py` (needs the raw season
files from `fetch.py`, which are not committed).
