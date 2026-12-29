# Democratic Republic of the Congo: what does lightning prefer?
In Venezuela, Lake Maracaibo gets four times the lightning of the land around it (countries/VE/test.md). The Congo has a row of great lakes along its eastern border. Do they do the same? The data is a number per month and 9 km cell, 2010-2025, so masts cannot be tested here. Water can, and here a second network can test it again.

**Method:** add up the strokes on the 0.1 degree cells whose centre is on a lake, per km². Do the same for the land cells whose centre is within 100 km of that lake. The ratio is "times the land around": 1.00 means no different. A lake is taken whole, with the land around it, also the parts in neighbouring countries. The ranges (95 %) come from resampling the 16 years 2,000 times. `test.py` does it. The numbers per km² are far too low (quality.md); the ratios do not depend on that.

| Water | Cells | Strokes per km² a year | Land cells | Strokes per km² a year | Times the land around | Range |
|---|---|---|---|---|---|---|
| **Lake Tanganyika** | 267 | 1.59 | 1312 | 0.73 | **2.18** | 2.07-2.30 |
| Lake Albert | 44 | 0.81 | 436 | 0.45 | 1.81 | 1.60-2.02 |
| Lake Mweru | 39 | 1.18 | 464 | 0.90 | 1.31 | 1.23-1.40 |
| Lake Kivu | 23 | 2.45 | 418 | 1.88 | 1.30 | 1.15-1.44 |
| Lake Edward | 18 | 0.64 | 368 | 0.82 | 0.78 | 0.67-0.86 |
| Lake Mai-Ndombe | 18 | 2.47 | 471 | 2.20 | 1.12 | 1.05-1.20 |
| Lake Tumba | 6 | 2.58 | 297 | 2.27 | 1.13 | 1.04-1.22 |
| Lake Upemba | 4 | 0.76 | 299 | 0.97 | 0.78 | 0.65-0.92 |
| Lake Tanganyika, north of 6 S | 121 | 1.66 | 743 | 0.78 | 2.13 | 2.05-2.24 |
| Lake Tanganyika, south of 6 S | 146 | 1.53 | 799 | 0.71 | 2.15 | 2.00-2.30 |
| Land within 15 km of Lake Tanganyika, against land 50 to 100 km away | 121 | 0.96 | 689 | 0.72 | 1.35 | 1.30-1.40 |
| Land west of Lake Tanganyika (Congo side), against land east of it | 791 | 0.80 | 768 | 0.66 | 1.21 | 1.16-1.25 |

**Compared with chance.** Added in review (`chance.py`): the outline of each of the two brightest lakes was moved to every place in the country where it lies wholly on land, and each place was compared with the land around it in the same way.

| Lake | Times the land around | Places tried | Middle | 95 % between | Highest | As high as the lake |
|---|---|---|---|---|---|---|
| **Lake Tanganyika** | 2.18 | 9,764 | 1.00 | 0.84-1.21 | 1.74 | none |
| Lake Albert | 1.81 | 14,287 | 0.99 | 0.79-1.21 | 1.65 | none |

So nowhere else in the country does a patch of that shape stand out as these lakes do. Places near each other overlap, so they are not thousands of separate trials.

**The same test with a second network.** FLASHMAP counts ground strokes with another network, on quarter-degree cells, 2019-2025. Both data sets were put on those cells and years (`check.py`). Only the four largest lakes have enough cells:

| Lake | Cells | Land cells | FLASHMAP: times the land around | Range | This data, same cells and years | Range |
|---|---|---|---|---|---|---|
| **Lake Tanganyika** | 42 | 189 | **1.68** | 1.61-1.77 | 2.19 | 2.11-2.28 |
| Lake Albert | 7 | 63 | 1.19 | 1.08-1.29 | 1.43 | 1.21-1.63 |
| Lake Mweru | 8 | 76 | 0.94 | 0.87-1.02 | 1.15 | 1.06-1.23 |
| Lake Kivu | 4 | 50 | 0.83 | 0.80-0.86 | 1.24 | 1.11-1.42 |

**Reading:** Lake Tanganyika, the largest and deepest, gets clearly more lightning than the land around it: about twice in this data and 1.7 times in the second network, along its whole length. Lake Albert gets a little more in both. For the rest the two networks disagree: this data says Mweru and Kivu get more than their surroundings, the second network says the same or less. So the honest result is: **one great lake stands out for certain, one probably, and for the small lakes this data cannot be trusted.** None comes near Lake Maracaibo's fourfold.

The second finding is about the data. On all four lakes this data gives the water a fifth to a half more than the second network does. That is what a network that hears strokes over water more easily would do. It means the small excesses in the first table (Mai-Ndombe, Tumba, Mweru, Kivu: 1.1 to 1.3) are within the size of that bias, and it casts the same doubt on the Guri reservoir's 1.2 in Venezuela.

**What could mislead:**
- **The two networks count different things.** FLASHMAP has ground strokes only; this data has whatever the network heard, cloud and ground. If lightning over water has a different mix, the two would differ for a real reason. That was not tested.
- **Lake Kivu lies beside the busiest place in the country.** The land within 100 km includes the hot spot to the west, which pulls the lake's ratio down in both networks.
- **Quarter-degree cells are coarse for lakes 20 to 70 km wide.** A cell counted as lake holds shore as well. That blurs the second table toward 1, less so for Tanganyika.
- **The land around the lakes is mountain** in many places, and the mountains are dark on the map. A lake in a rift may look bright because its rim is dark.
- Nothing was tested about masts, towers or the ground itself; the cells are far too coarse.

Lake outlines: Natural Earth, public domain. FLASHMAP: https://doi.org/10.5281/zenodo.17376946 .
