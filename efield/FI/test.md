# Does the electric field in Lapland keep the clock of the whole Earth?

**Yes, in the dark of winter.** On 152 quiet days between 24 November and 18 January, the field at Sodankylä rose and fell almost exactly as it did for the research ship Carnegie on the open oceans in 1928-1929. The two curves match at 0.99, where 1 is perfect. Chance did as well in none of 10,000 tries. The rules were [written down and published](plan.md) before the curve was looked at.

![The field through the day, and a day of thunder](map.png)

**Why it matters:** the Sun hardly rises then, so a local day cannot make the rhythm. Thunderstorms and rain clouds all over the world charge the whole Earth, and a field mill in a Lapland forest feels it. This is not our discovery: ships found it a century ago, and [researchers have studied it at this station](https://doi.org/10.3389/feart.2020.614639). We repeated it from open files.

| Quiet days | Days | Match with the ships | How often chance does as well |
|---|---|---|---|
| **Dark of winter (main test)** | 152 | **0.99** (0.95-0.99) | **under 0.01 %** |
| The same, winter 2017-18 alone | 46 | 0.97 | under 0.1 % |
| The same, winter 2018-19 alone | 52 | 0.96 | under 0.1 % |
| The same, winter 2019-20 alone | 54 | 0.98 | under 0.1 % |
| The same, fair weather by the weather station | 14 | 0.76 | 1.3 % |
| December-February | 234 | 0.98 | under 0.1 % |
| March-May | 221 | 0.95 | under 0.1 % |
| **June-August** | 200 | **0.46** | **11 %: no match** |
| September-November | 177 | 0.93 | 0.1 % |

Only the first row was the test. In summer the local day wins: the Sun warms the ground and stirs the air.

The field is lowest around 2-3 UTC and highest from 14 to 19 UTC. Its swing in the dark of winter is 43 % of the average, and 37 % for the ships.

## More lightning in the world, stronger field the same day?
**Not settled.** On 925 days the field was a little stronger when the world had more lightning than usual for the month (rank correlation 0.14, chance under 0.01 %). By our own rule that would be a yes. **But the check that should have failed did not:** the lightning of the year before also seemed to match (0.09, chance 0.4 %). Something slow inside each month makes matches too easy.

So we added a harder check *after* seeing this. Lightning on the same dates of 11 other years matched between -0.08 and 0.09. The right year beats all 11, but the best of 12 comes up by luck 1 time in 12. With the slow drift taken out the right year still comes first, 0.10 against 0.09. That is a hint, not an answer.

## Does the field swing before lightning strikes nearby?
**Often, but not most of the time.** 20 times, lightning struck within 10 km after three quiet hours while the field was measured. In 8 of them the field had gone beyond 500 volts per metre in the half hour before. At the same clock time on ordinary days that happens 5 % of the time. Chance did as well in none of 10,000 tries.

- **12 of the 20 strikes came with no such swing before them.**
- **Most swings bring no lightning.** Of 173 summer swings, 13 were followed by a strike within 10 km in an hour. Rain showers swing the field too.
- **So the field cannot tell you when it is safe outside.**

## Not tested
Whether the field is changing over the years. Four years with gaps are too few.

**Run it again:** `fetch.py`, `weather.py`, `test-rhythm.py`, `test-world.py`, `test-world-check.py`, `test-storms.py`, `tables.py`. All numbers: [result.json](result.json).
