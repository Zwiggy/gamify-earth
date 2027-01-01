# The plan for the electric field tests, written before any result was seen
1 January 2027. So far only the monthly middle values, the gaps and the largest swings had been looked at. No daily rhythm, no lightning.

**The data:** the field at Sodankylä, every minute, 975 days from June 2017 to May 2021 (`fetch.py`). Strikes: the Finnish Meteorological Institute's ground strokes. World lightning: WGLC, daily.

**This is not a new discovery.** In fair weather the field follows one clock over the whole Earth, highest at about 19 UTC, because the world's thunderstorms keep it up. Ships found this a century ago (the Carnegie curve). [Tacza and others, 2021](https://doi.org/10.3389/feart.2020.614639) have studied it at this very station. We ask whether it shows in the open files with our own rules.

**A quiet hour** has at least 50 minutes, every one of them between 0 and 300 volts per metre. A quiet day has at least 18 quiet hours. An hour is compared with the median of its own day.

## Main test: does the world's clock show in the polar night?
- The Sun also moves the field, through mist, warmth and wind, and its clock is a local one. So the main test uses only the dark time, 24 November to 18 January, when the noon Sun stays under 2 degrees at the station.
- **Measure:** the mean curve of the quiet days, 24 hours in UTC, correlated with the Carnegie curve for December to February ([Harrison 2013](https://doi.org/10.1007/s10712-012-9210-2), table 4).
- **Chance:** the clock of each block of three days is turned by a random number of hours, 10,000 times.
- **Yes** if chance does as well in under 5 %.
- Reported too: the hour of the peak with its uncertainty, every season on its own, and the same with fair weather by the weather station (no rain, wind 1 to 8 m/s, at most 3 eighths of cloud).

## Second test: more lightning in the world, stronger field the same day?
- The median of the quiet hours of each day (at least 12) against the world's strokes that UTC day. Rank correlation, one-sided. Each day is compared only with days of the same month of the same year: they are shuffled inside the month 10,000 times.
- **Yes** under 1 %. A check that should fail: the lightning of the same dates a year later and earlier.

## Third test: does the field swing before lightning strikes nearby?
- **Events:** the first stroke within 10 km after 3 hours with none within 10 km, if the field was measured for at least 25 of the 30 minutes before it.
- **Measure:** the share of events where the field went beyond 500 volts per metre, either way, 30 to 1 minutes before.
- **Chance:** the same clock time on other days at most 15 days away, with no stroke within 30 km in the 3 hours before or the hour after. One is drawn for each event, 10,000 times.
- **Yes** under 1 %.
- Reported too: how early the swing came, and how often a swing in June to August was *not* followed by a stroke within 10 km in an hour. Whatever the answer, it is not a way to know when it is safe outside.

## A check of the clock
Strokes within 5 km should make the field jump in the same minute. If the jumps come at another minute, the clock in the files is not UTC and everything above is moved to match.

**Not tested:** whether the field is changing over the years. Four years with gaps are too few, and snow under the mast lowers the winter values.
