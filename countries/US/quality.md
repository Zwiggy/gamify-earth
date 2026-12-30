# United States: how good is the data?
Checked 2026-12-30. Three networks are joined, so read this before comparing Alaska or Hawaii with the rest.

## Lower 48 states: 2003-2025
- **One method for all years.** The network has been rebuilt several times. The authors ran one method over the whole archive, which is why it is used here and not NOAA's daily files. As they advise, weak negative flashes (under 10 kA) are taken off and positive ones under 15 kA are not counted.
- **Still fewer in recent years.** The 48 states average 0.64 times as many flashes per km² in 2014-2025 as in 2003-2013. This check cannot say how much of that is weather and how much is the network. Do not read it as a trend.
- **The pattern is steady.** The order of the states is the same in odd and even years (rank correlation 0.99) and nearly the same in the first and second half (0.96).
- **A second network agrees.** Against FLASHMAP (Vaisala's GLD360), 2019-2025, quarter-degree cells correlate 0.92, and there are 0.31 to 0.33 flashes here for each stroke there in every single year. By region the figure runs from 0.29 (south-east) to 0.43 (northern plains), so the plains may be up to a third too bright beside the south-east. Against WWLLN (WGLC) the correlation is 0.90. The first two networks belong to the same company, so they are not fully independent.
- **Squares of 0.1 degree, about 11 by 9 km.** Nothing finer is open. No positions, no exact times. Set against the land around it, one square's odd years and even years correlate 0.50: about half of what makes a single square stand out is chance.
- **Hours are by the sun** (local solar time), not by the clock.

## Alaska: 2013-2026
- **Another network.** 1,363,646 strokes to the ground became 1,008,504 flashes: strokes within 1 second and 10 km of the first one were joined. 2012 is left out because two networks are mixed in it.
- **It sees unevenly.** Compared with FLASHMAP, 2019-2025, it has between 0.30 and 1.16 strokes for each one there, depending on the year, and less in the north-east (0.12 to 0.92) than in the south-east of the interior (0.41 to 1.43). The two maps correlate 0.74. The owner says the data may not suit trend studies.
- **Positions.** The middle stated error is 1 km, given in whole kilometres. The sharp map has squares of 3 km and leaves out 19 % of strokes, whose error is larger. Where under a third is good enough, mostly the coasts, islands and the far north, it keeps the big squares.

## Hawaii: 2019-2025
- **An estimate.** No open network covers it. The figure is FLASHMAP's strokes times 0.322, the number of flashes per stroke in the lower 48. Nobody has checked that this factor holds over an ocean.
- **Coarse.** 25 squares of about 28 km. The shore squares hold strokes over the sea too. WWLLN gives the same picture (correlation 0.78), with most lightning from October to March.

## Joining them
The board draws all three on one scale, as flashes over 23 years. Within one source, compare freely. Across the seams, a difference under about two times may be the networks and not the lightning.

## States
A cell belongs to a state if its middle is inside the outline and not in a lake; `states.json` holds the figures. Small states have few cells: Rhode Island 27, Delaware 49, the District of Columbia 1. "Busiest area" is the best block of 3 by 3 cells, about 30 km. Neighbouring blocks are often nearly as busy.

**Not checked:** how many real flashes are missed, and whether tall towers are struck more: that needs single strikes.
