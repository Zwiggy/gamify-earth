# Does lightning come back to the same spot?

**To tall towers, yes, clearly. To open ground, no spot that holds up.** Around Kennedy Space Center in Florida, 245,600 well-placed strikes on dry land, far from every listed obstacle, fell almost exactly as chance would put them.

The rules were [written down and published](plan.md) before any count.

| Strikes on different days within 100 metres of each other | Strikes | Real | Chance gives | How often chance does as well | |
|---|---|---|---|---|---|
| **Dry land, over 500 m from listed obstacles, 2017-2026 (main test)** | 245,600 | **0.993** | 0.979-0.993 | **3.1 %** (needed: under 5 %) | **a faint yes** |
| The same in the older network, 2010-2017 | 90,595 | 0.978 | 0.972-0.990 | 71 % (under 1 %) | no |
| New strikes beside old ones, across the two networks | 245,600 and 90,595 | 0.987 | 0.978-0.989 | 10 % (under 1 %) | no |
| Check: the open sea | 122,581 | 1.007 | 0.998-1.023 | 65 % | nothing, as it should be |
| Check: within 500 m of obstacles of 100 m or more | 3,789 | 1.846 | 0.935-1.079 | under 0.1 % | yes, as it should be |

1 means no more pairs close together than further apart. Shores and gaps in the land pull it a little below 1, in the moved copies as well.

**Why a faint yes is not settled:** the main test passes its limit, but by 0.7 % more pairs than chance. The older network does not show it, and neither does one network against the other. Something small may be there, such as poles and lone trees that no list knows. Or it is luck.

## The spots themselves are luck
We also asked which places were hit on the most days, compared with twelve circles of the same size around each ([cross.py](cross.py), added after the results above).
- **Land has 30 such spots. So does the open sea: 25, from half as many strikes.** Nothing stands still out there to draw lightning.
- **The older network does not know them.** It saw 71 days of lightning at the 30 land spots, and 70 would be expected from the ground around them.

The list is in [spots.csv](spots.csv).

## How much could still hide?
Made-up strikes were put on fixed spots, each hit 5 times, and blurred as much as the files say ([hidden.py](hidden.py)).

| Share of strikes on such spots | Found |
|---|---|
| 1 % | half the time |
| 2 % | 9 times out of 10 |
| 3 % or 5 % | always |

So on this land, at most about 2 or 3 strikes in 100 come back to spots like that.

## What this says about water veins
In 1933 the Finnish engineer P. O. Sulin wrote that lightning strikes again and again where underground water veins cross. **This is not a test of the veins:** nobody has mapped any here. It does narrow the question. If such spots exist in this flat, sandy, wet land, they take only a small share of the strikes. Finland's bedrock is very different, and it has not been tested this way.

## Checks and limits
- **Made-up data without repeated spots** was called a yes 2 times out of 40 (5 % expected).
- **A mistake, found and put right:** the first run would have said a clear yes, because the moved copies lost strikes along the shores. It was stopped after one number, and the [plan](plan.md) tells what changed.
- **How sharp:** the files place half of these strikes to within about 100 metres by their own estimate, rounded to one arc second (about 30 m). Spots closer together than that melt into one.
- **The older network is blunter.** Near the tall towers it shows only a weak excess on its own (1.04, chance 4.6 %), so its "no" counts for less.
- **Obstacles:** the aviation list names few things under 61 metres, and it is today's list.

**Data:** 19.2 million ground strikes, 1997-2026, from NASA's Kennedy Space Center weather archive, asked for by esaruoho. No error sizes before 2010, and no data between 6 April and 29 May 2017. NASA leaves it to the user to check the data, and has not endorsed this. Obstacles: FAA Digital Obstacle File. Water: US Census Bureau.

**Run it again:** `read.py` (tells where to get the files), `test.py`, `hidden.py`, `cross.py`. All numbers: [result.json](result.json).
