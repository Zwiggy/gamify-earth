# Finland's lake levels: what is good and what could mislead

- **How much there is:** 14,800,633 days from 784 places, 1847-2026. The oldest, Saimaa at Lauritsala, has not missed a day since 1847. 759 have at least a year of days, 501 a usual year. Places with under 20 years between the first and the last day were not fetched.
- **The zero is each place's own.** Some count from a mark on a rock, others from the sea. So the map shows the difference from what is usual at that place, never the raw number. Two lakes cannot be compared by height.
- **The zero has changed at 26 places.** Pudasjärvi reads 43 to 211 cm until 1964, and about 12,950 after 2001. Each stretch is compared only with itself, and the map uses the newest. **A change of under 3 m would not be noticed.**
- **Filled-in lines:** over long gaps the service draws a straight line. In Kätkänjärvi it climbs for over ten years from the old zero to the new one, about 147 metres. 125,370 such days are left out.
- **Also left out:** 3,920 values marked possibly wrong or worked out by a model, 2,430 days in short stretches with an impossible level, and 1,137 lone days far from both neighbours. One day at Pitkäjärvi reads 2,083,204 cm.
- **Regulated lakes:** 455 lakes in [regulated.csv](regulated.csv), from the environment institute's lake register, with the first year where it is given. **The register does not list river pools by power stations,** such as Harjavalta. So a place that does not carry its lake's name is left unmarked.
- **"Not in the register" is not "untouched".** Such a lake can lie downstream of a regulated one, or have been lowered long ago to win farmland. Jyrhämäjärvi jumps 40 cm in a day hundreds of times, as a power station's pool does, yet it is not in the register. The test therefore has a stricter list too.
- **River heights:** 6,366,853 days from 604 places without a lake number, 1868-2026, in the folder [rivers](rivers/stations.csv). 573 have at least a year of days, 302 a usual year. Most are on rivers, often on both sides of a dam. About 50 carry a small lake's name, and the map draws those as lakes. No trend has been tested in them.
  - **A height is not an amount of water.** Ice, water plants or a closed gate can lift it.
  - The zero has changed at 42 of them, by jumps of over 3 m. A great ice jam could look the same. Left out: 15,852 filled-in days, 3,569 days in short stretches, 2,066 marked values and 366 lone days. Two places by the sea are left out too.
- **Ice and wind:** a lake frozen to its gauge, or pushed by wind to one end, can be off by some centimetres.
- **"Usual" means 1991-2026,** at places with at least 8 years.
