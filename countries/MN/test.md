# Mongolia: what does lightning prefer?
The data is a count per day in cells of about 28 km north-south and 17 to 21 km east-west, so it cannot see a mast. It can see things 30 km wide or more. So the test asks: do Mongolia's big lakes, and Ulaanbaatar, its one big city, get a different amount of lightning from the land around them? High ground against low ground would be the obvious question for Mongolia, but it needs elevation data, so it is not tried here.

**Method:** for the city, take the cells whose centre is within 25 km of the city centre and compare strokes per km² with the land cells 50 to 150 km away. For a lake, take the cells whose centre is on it and compare with the land cells within 100 km. Land may be in Russia, China or Kazakhstan too; lake cells are never counted as land. 1.00 means no different. Areas use the cosine of the latitude. The range (95 %) comes from resampling the seven years 2,000 times. `test.py` does all of it, on ground strokes 2019-2025.

| Place | Cells | Strokes per km² a year | Land cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| Ulaanbaatar | 4 | 0.32 | 124 | 0.61 | 0.52 | 0.43-0.63 | 0 of 7 |
| Uvs Nuur | 7 | 0.33 | 93 | 0.44 | 0.76 | 0.37-1.05 | 2 of 7 |
| Khövsgöl Nuur | 5 | 0.37 | 95 | 0.57 | 0.65 | 0.47-0.82 | 0 of 7 |
| Khyargas Nuur | 3 | 0.09 | 76 | 0.17 | 0.52 | 0.37-0.66 | 0 of 7 |
| Khar-Us Nuur | 3 | 0.07 | 75 | 0.09 | 0.70 | 0.35-1.37 | 1 of 7 |
| Khar Nuur | 2 | 0.04 | 63 | 0.09 | 0.41 | 0.29-0.64 | 1 of 7 |
| All five lakes together | 20 | 0.23 | 308 | 0.35 | 0.67 | 0.50-0.82 | 0 of 7 |

**The control, and it decides the reading.** The ranges above only cover the difference between years. A place can differ from the land around it with nothing there at all. So the city test was run on 1,000 random places inside Mongolia. The middle one comes out at 0.92; one in twenty is at 0.53 or less, one in twenty at 1.41 or more. As low as each place above: Ulaanbaatar and Khyargas Nuur (0.52) 45 of 1,000, Khar Nuur (0.41) 20 of 1,000, Khövsgöl Nuur 143, Khar-Us Nuur 190, Uvs Nuur 279, the five lakes together 163.

**Reading:**
- **Nothing stands out clearly.** Every place is matched by at least one random place in fifty.
- **Ulaanbaatar has about half the ground strokes of the land around it,** in every one of the seven years. But 45 random places in 1,000 are as low, so it is at the edge, not shown. And the city sits just west of the step where this grid gets much brighter to the east (`quality.md`): its ring of land reaches out to that brighter east, which alone pulls the figure down. The second world grid does not see that step, so this low figure may come from the network, not the city.
- **The lakes all come out below 1,** from 0.41 to 0.76, and the five together at 0.67 with no year above 1. That is the direction one would expect if cold water in summer damps storms. But each one alone is within what random places do; Khar Nuur (0.41, 20 of 1,000) and Khyargas Nuur (0.52, 45 of 1,000) come nearest, and both are only two or three cells. A hint, not shown.

**What could mislead:**
- **The control is made for a city, not for a lake.** It compares a small circle with a ring around it; a lake is compared with all land within 100 km. And it is for one place: five lakes together should vary less than one random place, so the control is too wide for the "together" row. A fairer control for the lakes was not built.
- **Two to seven cells per place.** Each still holds shore and land, and Khar-Us and Khar Nuur have so few strokes (under 0.1 per km² a year) that one storm moves them a lot.
- **The lakes lie in basins, and the land around them rises to mountains.** If storms favour the high ground, the lakes come out low with no help from the water. Without elevation data the two cannot be separated.
- **The network may see parts of the country unevenly** (`quality.md`), and differently from year to year. Seven years, one network.

Lakes: Natural Earth, public domain, https://www.naturalearthdata.com (Har Us Nuur and Har Nuur there are Khar-Us Nuur and Khar Nuur here). City centre: typed in by hand, to a hundredth of a degree.
