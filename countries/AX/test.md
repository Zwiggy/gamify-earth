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
strokes from that turbine's start year onward, then move the strokes
3-8 km in a random direction and count again, 300 times (`test.py` moves
the turbines instead, 200 times for the distance bands). 1.00 means no different from chance.
Moving the sites rather than the strokes is the same relative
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

| Near, within 300 m | Things | Strokes | By chance | Times chance | Range | Storm days with a hit |
|---|---|---|---|---|---|---|
| **Turbines, all ground strokes (primary)** | 24 | 18 | 16.9 | **1.07** | 0.3-2.0 | 8 |
| Turbines, stated error 0.5 km or less | 24 | 14 | 11.4 | 1.2 | 0.2-2.7 | 6 |
| Turbines, stated error 0.2 km or less | 24 | 9 | 4.6 | 1.9 | 0.0-5.0 | 3 |
| Masts of 80 m or more | 6 | 10 | 10.5 | 0.95 | 0.35-1.6 | 8 |

These rows come from `storms.py`, added in review: each stroke counts once,
even near two turbines, and the ranges come from resampling whole storm
days, because one storm gives many strokes. `test.py`, the first version,
counts a stroke once per turbine and treats strokes as independent: 22
against 20.8, 1.06 (0.66-1.60). The answer is the same; the honest range is
wider.

Distance bands for the 24 dated turbines, from `test.py`: 1.06x within 300 m, 0.71x
within 500 m, 0.84x within 1 km, 0.92x within 2 km. There is no
distance decay of the kind Lithuania (3.8x at 300 m) and Estonia (3.2x)
show, because there is no clear excess to decay from.

**Reading, plainly: no clear effect.** The primary test sits on chance
(1.07x). The better-located strokes give higher ratios, but on 14 and 9
strokes from 6 and 3 storm days, with ranges that comfortably include 1.00.
What the test does rule out is an effect as strong as at the tall masts of
Lithuania (3.8x) or Estonia (3.2x with all strokes): that would have put
some 55 to 65 strokes near these turbines, not 18. A weaker one could hide
in counts this small. The turbines are also shorter than those masts and
mostly stand in the sea, where a strike to water near a turbine is not a
strike to the turbine. Åland has no mast tall enough to show that the method
works here; the same network and method do see tall masts in Finland, Estonia
and Lithuania. Level 5 is claimed as *tested*, with the result reported as no
clear effect, not as an effect found.

`close-up.png` shows the Båtskär cluster since it was built
(2007-2026): 8 of the 342 ground strokes in the 8 x 8 km frame fall
within 300 m of one of its six turbines, with no visible clustering.

**Still open:** whether better location accuracy in the newest seasons
(0.2 km median since 2017) plus more Långnabba years will let the
error-filtered hint resolve either way. Re-running `storms.py` in a few
seasons is the honest next step; the committed inputs make that a
one-command job once the season files are fetched.

Structures: OpenStreetMap contributors, ODbL 1.0 (`osm-turbines.csv`,
`osm-sites.csv`, extracted 2026-12-29). Lightning: Finnish
Meteorological Institute (NORDLIS network), CC BY 4.0. Reproduce with
`storms.py` and `test.py` (needs the raw season files from `fetch.py`, which are not
committed).
