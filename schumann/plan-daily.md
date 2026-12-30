# The plan for the day-by-day test, written before any result was seen
30 December 2026, while the daily lightning file was still downloading. The monthly result was already known.

**Question:** on days when the world has more lightning than is usual for that month, is the Earth's hum louder than usual for that month?

- **The hum:** the same 183 days in Spain as in the [first test](plan.md), measured in the same way. A day is the mean of its 8 half hours, after each half hour is divided by the usual strength for that coil and hour. Logarithms are used, and a day needs all 8 half hours from both coils.
- **The lightning:** strokes in the whole world on that UTC day, WGLC, daily, squares of half a degree.
- **Slow changes are taken out completely:** each day is compared only with the other days of the same month of the same year (four at most). Seasons, the Sun's cycle, yearly drift and El Niño cannot help.
- **Test 1:** rank correlation of the hum and the lightning of the whole world.
- **Test 2:** the same with lightning weighted by how well the station should hear it, by distance and direction, coil by coil and both together.
- **Chance:** the days are shuffled inside each month, 10,000 times. One-sided.
- **It counts as a yes** if Test 1 is positive and chance does as well in under 5 % of the shuffles. Test 2 is reported whatever it says.
- **A check that should fail:** the lightning of the same dates one year later or earlier.
- **Known weak points:** WGLC catches only a part of the flashes, and that part changes from day to day. Storms on the Sun also change the hum from day to day.
