# Does the Moon move a compass in Finland?

**Yes, by a hair.** In southern Finland the field swings with the Moon's tide, every 12 hours and 25 minutes, by 0.48 nanotesla to each side. That turns a compass by 0.002 degrees. No eye could see it. It took six and a half years of readings to find.

The rules were [written down and published](plan.md) before any of this was worked out.

![Compass direction, the needle's calm day, and the Moon's wave](map.png)

| Question | Answer | How often chance does as well | Needed | |
|---|---|---|---|---|
| **Does the Moon move the compass? (main test)** | 0.48 nT every 12.42 hours | **0.5 %** | under 5 % | **yes** |
| Does the needle swing more in the day when the Sun is stronger? | yes, a little: rank correlation 0.15 | 0.04 % | under 1 % | yes |
| Are spring and autumn stormier? 1932-2026 | 6.6 % of spells against 3.2 % | 0.01 % | under 1 % | yes |

**None of this is a new discovery.** That the Moon, the Sun and the seasons move the needle has been known since the 1800s. Here anyone can find it again from open files.

## The Moon
| Stations | Strength, nT | Usual for nearby periods | Chance |
|---|---|---|---|
| **The four southern ones together** | 0.48 | 0.14 | **0.5 %** |
| Nurmijärvi | 0.63 | 0.15 | 0 of 400 |
| Hankasalmi | 0.40 | 0.15 | 1.0 % |
| Mekrijärvi | 0.52 | 0.16 | 0.5 % |
| Oulujärvi | 0.45 | 0.15 | 0.5 % |
| First half of the years | 0.63 | 0.18 | 0.25 % |
| Second half | 0.33 | 0.21 | 12 % |

The second half does not pass alone. Those were the stormy years around the Sun's peak, and the wave was weaker in them.

**What the test can see:** a made-up wave of 0.25 nT was found in 52 % of tries, one of 0.5 nT in all of them.

**Looked at after seeing the result:**
- **The timing fits.** The needle is farthest to the west about 20 minutes after the Moon has stood highest or lowest. At all four stations that moment falls within one hour of the same time. Year by year it stays within about two hours from 2020 to 2024, and is three and a half hours off in 2025.
- **The two nearby periods that beat the Moon's are its neighbours.** They lie at 12.403 hours, which is the Moon's wave growing and shrinking once a year. A smaller peak stands at the same distance on the other side. So the Moon's pull seems to change with the seasons.

**What carries it?** The Moon raises tides in the air too. They move the charged air about 100 km up, and that makes electric currents. Salt water moving with the tide also makes a field. This test cannot tell the two apart.

## The Sun
On a calm June day the needle at Nurmijärvi swings by about a quarter of a degree: farthest east in the morning, farthest west soon after midday. In December it hardly moves. The Sun's light makes the currents that pull it.

The Sun turns once in about 27 days, and its bright side comes and goes. On the 1,341 calm days the swing followed it: correlation 0.15, and none of 2,285 shifted series reached more than 0.11. The link is real but weak. The summer swing also grew from 41 nT in 2020 to 61 nT in 2023 and shrank to 52 nT by 2026, much as the Sun did. That was not tested.

## The seasons
In 89 of the 95 years since 1932, storms (Kp 5 or more) were more common in March, April, September and October than in June, July, December and January. The [aurora layer](../../aurora/FI/test.md) had seen it in six of seven years, which did not settle it. This does. It is about the whole Earth, because Kp comes from stations around the world.

## Where the needle points
| Station | Measured | World model | Turns each year, measured | Model |
|---|---|---|---|---|
| Nurmijärvi, 2020-2026 | 9.75° east | 10.34° | 0.159° | 0.164° |
| Oulujärvi, 2020-2024 | 13.54° | 12.69° | 0.194° | 0.192° |
| Mekrijärvi, 2020-2024 | 15.90° | 13.38° | 0.177° | 0.169° |

The direction is the mean of the last twelve months used. By the model, a compass at Nurmijärvi pointed 2.9° **west** of north in 1900, and now points 10.5° **east**. The field there grows by about 57 nT a year, a thousandth part.

**The biggest turn within an hour:** 8.6° at Kevo, in the storm of 12 November 2025. At Nurmijärvi 2.9°, in the storm of May 2024.

## Changes after seeing results
- The timing of the Moon's wave and its yearly neighbours were not in the plan.
- The biggest turns were first worked out from the east part of the field alone. In the north, where the compass points well off true north, that is not exact. They now use the part across the needle.

## Limits
- Six and a half years is only about half of the Sun's 11-year rhythm.
- Nothing here is for navigation.

**Run it again:** `fetch.py`, `test.py`, `tables.py`, then `magnetic/draw.py`. Kp: [GFZ](https://doi.org/10.5880/Kp.0001), CC BY 4.0. The Sun's radio strength F10.7: [Space Weather Canada](https://www.spaceweather.gc.ca/solar_flux_data/daily_flux_values/fluxtable.txt). World model: [IGRF-14](https://www.ncei.noaa.gov/products/international-geomagnetic-reference-field), by IAGA. All numbers: [result.json](result.json).
