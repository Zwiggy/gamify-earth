# Åland: what does lightning prefer?
Ground strokes in the Åland bounding box, May to September, 2005-2026:
67,147 strokes. The box is used rather than the land polygon because
several turbine clusters stand offshore or on islets.

**First, the tall-mast check the method asks for:** Åland has no
structure of 150 m or more in OpenStreetMap. The tallest mast inside
the land polygon with a height tag is 94.8 m; six masts of 80 m or more
are committed in `osm-sites.csv`. Within 300 m of those six, over all
22 seasons: 10 observed against 10.5 expected by chance, **0.95x** —
no effect, on counts too small to see one. So the tall structures here
are the wind turbines: Båtskär's six are 100 m to the tip, Långnabba's
ten V136s about 180 m (112 m tower, 136 m rotor).

**Method:** count strokes within a radius of a turbine, counting only
strokes from that turbine's start year onward, then move the turbines
3-8 km in a random direction and count again (300 times for the primary
test, 200 for the distance bands). 1.00 means no different from chance.
Ranges (95%) treat the observed count as Poisson around the chance
mean. Moving the sites rather than the strokes is the same relative
displacement, but in an archipelago a shifted site often lands in open
sea or nearer a mainland coast where stroke density differs — the
below-chance ratios at 500 m and beyond suggest the null is, if
anything, flattering to chance here, so the 300 m line is the one to
read.

The turbines are the 32 wind generators OpenStreetMap lists in the
archipelago box west of mainland Finland; 24 carry a start year (OSM
`start_date`, except Långnabba's ten, dated 2022 from the operator's
report of its 17 May 2022 inauguration — the source is noted per row in
the committed `osm-turbines.csv`, OpenStreetMap contributors, ODbL 1.0,
extracted 2026-12-29 via Overpass). The eight undated turbines are
excluded from the time-filtered test.

| Strokes used | Within 300 m | Expected by chance | Times chance | Range |
|---|---|---|---|---|
| **All ground strokes (primary)** | 22 | 20.8 | **1.06** | 0.66-1.60 |
| Stated error 0.5 km or less | 18 | 14.4 | 1.25 | 0.74-1.98 |
| Stated error 0.2 km or less | 10 | 6.4 | 1.57 | 0.75-2.89 |
| Masts 80 m or more (6 sites), all strokes | 10 | 10.5 | 0.95 | 0.46-1.75 |

Distance bands for the 24 dated turbines: 1.06x within 300 m, 0.71x
within 500 m, 0.84x within 1 km, 0.92x within 2 km. There is no
distance decay of the kind Lithuania (3.5x at 300 m) and Estonia (2.3x)
show, because there is no clear excess to decay from.

**Reading, plainly: no clear effect.** The primary test sits on chance
(1.06x), and the better-located subsets rise the way a real attraction
should (1.25x, then 1.57x) but on 18 and 10 strokes, with ranges that
comfortably include 1.00. One Långnabba turbine accounts for 5 of the
22 primary strokes; remove it and the ratio drops below chance. This
is a power problem as much as a physics answer: 22 seasons pooled give
an expected chance count of only about 21 within 300 m, so even a
Lithuania-sized effect at the best-located strokes would be hard to
separate from luck, and Åland's turbines are shorter than a broadcast
mast and mostly stand in the sea, where a strike to water near a
turbine is not a strike to the turbine. Level 5 is claimed as
*tested*, with the result reported as no clear effect — not as an
effect found.

`close-up.png` shows the Båtskär cluster since it was built
(2007-2026): 8 of the 342 ground strokes in the 8 x 8 km frame fall
within 300 m of one of its six turbines, with no visible clustering.

**Still open:** whether better location accuracy in the newest seasons
(0.2 km median since 2017) plus more Långnabba years will let the
error-filtered hint resolve either way. Re-running `test.py` in a few
seasons is the honest next step; the committed inputs make that a
one-command job once the season files are fetched.

Structures: OpenStreetMap contributors, ODbL 1.0 (`osm-turbines.csv`,
`osm-sites.csv`, extracted 2026-12-29). Lightning: Finnish
Meteorological Institute (NORDLIS network), CC BY 4.0. Reproduce with
`test.py` (needs the raw season files from `fetch.py`, which are not
committed).
