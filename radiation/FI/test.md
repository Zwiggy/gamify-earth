# What moves the radiation outdoors in Finland?

**Snow and rain, clearly.** Snow lowers it at every one of 257 stations, and rain lifts it at 175 of 176. **Volunteers with pocket counters see the same broad map as the official stations,** but between near neighbours that is not settled.

The rules were [written down and published](plan.md) before the two sets were compared.

![Official stations, volunteers, and snow](map.png)

| Question | Answer | How often chance does as well | Needed | |
|---|---|---|---|---|
| **Do volunteers and stations see the same map? (main test)** | rank correlation 0.41 (0.18-0.60) at 77 stations | **0.01 %** | under 5 % | **yes** |
| Does snow hide the ground? 30 cm or more against bare ground | 24 % lower, at 257 of 257 stations | far under 0.01 % | under 1 % | yes |
| Does rain bring radiation down? 10 mm or more against the dry day before | the highest hour rises 7 %, at 175 of 176 stations | far under 0.01 % | under 1 % | yes |
| Is it changing, 2010-2026? | -0.6 % in ten years | 22 % | under 1 % | no change to see |

**None of this is a new discovery.** That snow shields the ground and rain brings down the decay products of radon is well known. Here it can be seen in open files that anyone can fetch.

## The main test, and its weak side
Near stations resemble each other, and that makes plain shuffling too kind. When the values were shuffled only among near neighbours, chance did as well **6.7 %** of the time. So the volunteers do see the broad map, from the quiet north to the bright south-east. Whether they can tell one town from the next is open.

Seven of the 77 stations stand in Helsinki, and some share the same readings. That makes the test look a little stronger than it is.

**The south-east is brightest in both.** Kouvola, Kotka, Hamina and Loviisa stand on rapakivi granite, a rock with more natural radioactivity than most. We did not test the link to bedrock.

## Snow, by depth
| Snow | none | under 10 cm | 10-20 | 20-30 | 30-40 | 40-50 | 50-60 | 60-80 | over 80 |
|---|---|---|---|---|---|---|---|---|---|
| Percent of bare ground | 99 | 96 | 91 | 87 | 82 | 79 | 76 | 73 | 69 |

What is left under deep snow comes largely from the sky, and some from the instrument itself. November to April, each station against its own bare-ground value.

## Rain, by amount
| Rain in a day | none | under 1 mm | 1-3 | 3-10 | 10-20 | 20-40 | over 40 |
|---|---|---|---|---|---|---|---|
| Rise of the highest hour, microsieverts an hour | 0.000 | 0.001 | 0.002 | 0.005 | 0.009 | 0.014 | 0.021 |

Snow-free days after a dry day, against that dry day. The stations share the same rains, so they are not 176 separate proofs, but the steps all go one way.

## Limits
- **Snow and rain were measured elsewhere:** at the nearest weather station, up to 50 km away for snow and 20 km for rain.
- **The plan did not give the distance for rain.** 20 km was chosen when the test was written, before any result.
- **The caesium of Chernobyl** halves in 30 years, so a slow fall could be expected. Seventeen summers and changed instruments are too rough to show it.

**Run it again:** `fetch.py`, `test.py`, `tables.py`, then `radiation/draw.py`. All numbers: [result.json](result.json).
