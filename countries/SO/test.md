# Somalia: what does lightning prefer?
**Somalia here means Somalia inside this project's border, which leaves out Somaliland** (see `quality.md`). Somaliland's cells, found with a rough outline whose Gulf of Aden coast was typed in by hand (`somaliland.py`), are neither land nor sea in these tests: never the land around anything, never sea.

The data is a count per day in cells of about 28 km north-south and 27.2 to 27.8 km east-west, so it cannot see a mast. It can see things 30 km wide or more. So the test asks: is the coast darker than the inland? Is the sea off the coast darker still? Is the south (the Juba and Shabelle valleys) brighter than the rest? Do the biggest towns differ from the land around them? Every split was chosen before its result was seen (after the map had been looked at).

**Method:** for the coast, Somalia's land cells whose centre is within 50 km of a sea cell's centre, against its land 50 to 150 km from the sea, also south and north of 5 N. For the sea, the sea cells within 50 km of that coast, and those 50 to 150 km out, against the coast land. **The south** is Somalia's land south of 4.5 N, a box drawn by hand with a straight line of latitude (the same as in `quality.md`); it is compared with the rest of Somalia's land, and, without a control, with the land north of 8 N. For seven towns (Mogadishu, Kismayo, Baidoa, Beledweyne, Galkayo, Garowe, Bosaso), the cells whose centre is within 25 km against the land cells 50 to 150 km away; for the three on the coast also against only the coast land (within 50 km of the sea) 50 to 150 km away. 1.00 means no different. Land is any cell whose centre is inside a country's border in the project (so Ethiopia and Kenya count around border places); sea cells are never land. The range (95 %) comes from resampling the seven years 2,000 times. Everything is run in both networks: FLASHMAP (the map) and WGLC (WWLLN network). `test.py` does all of it, on strokes 2019-2025.

**FLASHMAP, ground strokes**

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times what is around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Coast: land within 50 km of the sea, against 50-150 km** | 105 | 0.51 | 250 | 0.97 | **0.52** | 0.46-0.58 | 0 of 7 |
| Coast, south of 5 N | 53 | 0.51 | 127 | 1.14 | 0.45 | 0.35-0.53 | 0 of 7 |
| Coast, north of 5 N | 52 | 0.50 | 123 | 0.79 | 0.64 | 0.57-0.71 | 0 of 7 |
| Made-up coast 50 km inland (50-100 km against 100-200 km) | 129 | 0.96 | 214 | 0.96 | 0.99 | 0.89-1.09 | 4 of 7 |
| Made-up coast 100 km inland (100-150 against 150-250) | 121 | 0.98 | 156 | 0.91 | 1.08 | 1.01-1.17 | 5 of 7 |
| Made-up coast 150 km inland (150-200 against 200-300) | 93 | 0.93 | 118 | 0.85 | 1.09 | 1.02-1.23 | 5 of 7 |
| Made-up coast 200 km inland (200-250 against 250-350) | 63 | 0.88 | 86 | 0.76 | 1.16 | 1.09-1.21 | 7 of 7 |
| Made-up coast 250 km inland (250-300 against 300-400) | 55 | 0.81 | 50 | 0.63 | 1.29 | 1.09-1.54 | 5 of 7 |
| **Sea within 50 km of the coast, against the coast land** | 110 | 0.24 | 105 | 0.51 | **0.47** | 0.37-0.55 | 0 of 7 |
| Sea 50-150 km out, against the same coast land | 365 | 0.27 | 105 | 0.51 | 0.53 | 0.41-0.64 | 0 of 7 |
| Sea within 50 km, south of 5 N | 54 | 0.19 | 53 | 0.51 | 0.37 | 0.30-0.43 | 0 of 7 |
| Sea within 50 km, north of 5 N | 56 | 0.29 | 52 | 0.50 | 0.57 | 0.41-0.74 | 1 of 7 |
| The south (south of 4.5 N), against the rest of Somalia's land | 333 | 0.96 | 283 | 0.69 | 1.38 | 1.14-1.70 | 6 of 7 |
| The south, against the land north of 8 N (no control) | 333 | 0.96 | 114 | 0.78 | 1.22 | 0.92-1.70 | 4 of 7 |
| Mogadishu | 1 | 0.21 | 42 | 0.83 | 0.26 | 0.14-0.43 | 0 of 7 |
| Kismayo | 1 | 0.16 | 41 | 1.07 | 0.15 | 0.11-0.20 | 0 of 7 |
| Baidoa | 1 | 1.08 | 84 | 0.98 | 1.10 | 0.77-1.47 | 3 of 7 |
| Beledweyne | 4 | 0.78 | 78 | 0.76 | 1.02 | 0.69-1.41 | 1 of 7 |
| Galkayo | 3 | 0.49 | 80 | 0.64 | 0.77 | 0.54-1.02 | 1 of 7 |
| Garowe | 2 | 0.41 | 52 | 0.69 | 0.60 | 0.41-0.86 | 1 of 7 |
| Bosaso | 1 | 0.32 | 27 | 1.22 | 0.26 | 0.16-0.41 | 0 of 7 |
| All seven towns together | 13 | 0.55 | 366 | 0.84 | 0.65 | 0.54-0.80 | 1 of 7 |
| Mogadishu, against coast land only | 1 | 0.21 | 11 | 0.51 | 0.42 | 0.24-0.69 | 1 of 7 |
| Kismayo, against coast land only | 1 | 0.16 | 11 | 0.47 | 0.34 | 0.27-0.42 | 0 of 7 |
| Bosaso, against coast land only | 1 | 0.32 | 5 | 1.15 | 0.28 | 0.16-0.47 | 0 of 7 |

**WGLC, same cells and years**

| Place | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times what is around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|
| **Coast: land within 50 km of the sea, against 50-150 km** | 105 | 0.05 | 250 | 0.09 | **0.58** | 0.51-0.66 | 0 of 7 |
| Coast, south of 5 N | 53 | 0.06 | 127 | 0.10 | 0.58 | 0.47-0.68 | 0 of 7 |
| Coast, north of 5 N | 52 | 0.04 | 123 | 0.07 | 0.58 | 0.51-0.70 | 0 of 7 |
| Made-up coast 50 km inland | 129 | 0.08 | 214 | 0.09 | 0.86 | 0.79-0.92 | 1 of 7 |
| Made-up coast 100 km inland | 121 | 0.09 | 156 | 0.10 | 0.92 | 0.84-1.04 | 2 of 7 |
| Made-up coast 150 km inland | 93 | 0.10 | 118 | 0.10 | 1.02 | 0.91-1.21 | 4 of 7 |
| Made-up coast 200 km inland | 63 | 0.10 | 86 | 0.08 | 1.24 | 1.16-1.34 | 6 of 7 |
| Made-up coast 250 km inland | 55 | 0.09 | 50 | 0.06 | 1.50 | 1.23-2.13 | 7 of 7 |
| **Sea within 50 km of the coast, against the coast land** | 110 | 0.04 | 105 | 0.05 | **0.81** | 0.65-0.97 | 2 of 7 |
| Sea 50-150 km out, against the same coast land | 365 | 0.03 | 105 | 0.05 | 0.68 | 0.58-0.80 | 1 of 7 |
| Sea within 50 km, south of 5 N | 54 | 0.03 | 53 | 0.06 | 0.56 | 0.44-0.66 | 0 of 7 |
| Sea within 50 km, north of 5 N | 56 | 0.05 | 52 | 0.04 | 1.22 | 0.93-1.55 | 5 of 7 |
| The south (south of 4.5 N), against the rest of Somalia's land | 333 | 0.10 | 283 | 0.07 | 1.45 | 1.23-1.76 | 6 of 7 |
| The south, against the land north of 8 N (no control) | 333 | 0.10 | 114 | 0.06 | 1.69 | 1.33-2.43 | 7 of 7 |
| Mogadishu | 1 | 0.03 | 42 | 0.07 | 0.42 | 0.12-0.84 | 2 of 7 |
| Kismayo | 1 | 0.02 | 41 | 0.10 | 0.25 | 0.14-0.36 | 0 of 7 |
| Baidoa | 1 | 0.09 | 84 | 0.10 | 0.94 | 0.72-1.19 | 4 of 7 |
| Beledweyne | 4 | 0.10 | 78 | 0.08 | 1.22 | 0.91-1.63 | 5 of 7 |
| Galkayo | 3 | 0.06 | 80 | 0.07 | 0.85 | 0.51-1.06 | 3 of 7 |
| Garowe | 2 | 0.04 | 52 | 0.07 | 0.64 | 0.34-1.17 | 2 of 7 |
| Bosaso | 1 | 0.01 | 27 | 0.09 | 0.13 | 0.05-0.25 | 0 of 7 |
| All seven towns together | 13 | 0.07 | 366 | 0.08 | 0.78 | 0.62-0.97 | 1 of 7 |
| Mogadishu, against coast land only | 1 | 0.03 | 11 | 0.06 | 0.54 | 0.13-1.01 | 2 of 7 |
| Kismayo, against coast land only | 1 | 0.02 | 11 | 0.05 | 0.45 | 0.28-0.62 | 0 of 7 |
| Bosaso, against coast land only | 1 | 0.01 | 5 | 0.08 | 0.14 | 0.05-0.23 | 0 of 7 |

**Somalia's land, and the sea off it, by distance from the sea** (strokes per km² a year):

| Distance | Cells | FLASHMAP | WGLC |
|---|---|---|---|
| Sea 50-150 km out | 365 | 0.271 | 0.0339 |
| Sea within 50 km | 110 | 0.240 | 0.0406 |
| Land 0-50 km | 105 | 0.506 | 0.0498 |
| Land 50-100 km | 129 | 0.955 | 0.0815 |
| Land 100-150 km | 121 | 0.985 | 0.0915 |
| Land 150-200 km | 93 | 0.931 | 0.0987 |
| Land 200-250 km | 63 | 0.885 | 0.1011 |
| Land 250-300 km | 55 | 0.813 | 0.0909 |
| Land 300-350 km | 31 | 0.671 | 0.0651 |
| Land 350-500 km | 19 | 0.567 | 0.0533 |

South of 5 N the first two land bands have 0.51 and 1.07 in this grid; north of 5 N 0.50 and 0.87.

**The controls, and they decide the reading.** The ranges above only cover the difference between years. A place can differ from what is around it with nothing special there.
- For the coast, **made-up coasts**: the same test moved inland, 50 to 250 km (in the tables). Here they give 0.99 to 1.29, in WGLC 0.86 to 1.50; none is below 0.86.
- For the sea, how much the land changes from one 50 km band to the next, from 50 km inland on: here at most 1.21 times either way, in WGLC at most 1.40. The sea is one step out from the coast.
- For the towns, the same test on 1,000 random places in Somalia (points drawn evenly over it). The middle one is at 0.99 here and 0.97 in WGLC. One in twenty is at 1.49 or more (WGLC 1.54), one in twenty at 0.46 or less (WGLC 0.45). For the three coast towns against coast land only, 1,000 random places on Somalia's land within 50 km of the sea: the middle one is at 1.08 (WGLC 0.95), one in twenty at 0.26 or less (WGLC 0.30), one in twenty at 2.37 or more (WGLC 2.21). That control is wide because a coast place has only a few coast cells around it.
- For the south, 1,000 random round patches of Somalia as large as the south (radius 286 km), each against the rest of Somalia. One in twenty is at 1.45 or more here (WGLC 1.55). **This control is weak:** the south is more than half the country (333 of 616 cells), so a patch that size always takes in much of the south or much of the north.

| Place | FLASHMAP | Random as far, same side | WGLC | Random as far, same side |
|---|---|---|---|---|
| The south, against the rest | 1.38 | 161 of 1000 | 1.45 | 152 of 1000 |
| Mogadishu | 0.26 | 18 of 1000 | 0.42 | 46 of 1000 |
| Kismayo | 0.15 | 9 of 1000 | 0.25 | 13 of 1000 |
| Baidoa | 1.10 | 339 of 1000 | 0.94 | 458 of 1000 |
| Beledweyne | 1.02 | 459 of 1000 | 1.22 | 214 of 1000 |
| Galkayo | 0.77 | 181 of 1000 | 0.85 | 345 of 1000 |
| Garowe | 0.60 | 95 of 1000 | 0.64 | 153 of 1000 |
| Bosaso | 0.26 | 19 of 1000 | 0.13 | 5 of 1000 |
| All seven towns together | 0.65 | 114 of 1000 | 0.78 | 261 of 1000 |
| Mogadishu, against coast land only | 0.42 | 73 of 1000 | 0.54 | 121 of 1000 |
| Kismayo, against coast land only | 0.34 | 69 of 1000 | 0.45 | 90 of 1000 |
| Bosaso, against coast land only | 0.28 | 55 of 1000 | 0.14 | 17 of 1000 |

**Reading:**
- **The coast is darker than the inland, in both networks.** Somalia's land within 50 km of the sea has 0.52 times the land 50 to 150 km in here and 0.58 in WGLC, north and south of 5 N, and in no year above 1. No made-up coast inland comes near (0.99 to 1.29 here, 0.86 to 1.50 in WGLC). By distance from the sea both networks are darkest on the coast, about level from 50 to 250 km in, and darker again far inland. Kenya found the same dark coast.
- **The sea off the coast is darker still in this grid** (0.47 times the coast land within 50 km, 0.53 for 50 to 150 km out), a bigger step than any between two land bands (at most 1.21). **In WGLC it is clear only south of 5 N** (0.56); north of 5 N the near sea has 1.22 times the coast land in WGLC and 0.57 here, so the networks disagree there. WGLC's own steps between land bands reach 1.40, and its sea within 50 km is 0.81 times the coast, so in WGLC the sea is not clearly set apart from the coast as a whole.
- **The south is brighter than the rest of the country, but the control does not show it.** 1.38 times the rest here and 1.45 in WGLC, six years of seven; but 161 and 152 random patches in 1,000 do as much, and the control is weak (see above). Against the land north of 8 N (no control) it is 1.22 here, whose range reaches below 1, and 1.69 in WGLC. Not shown.
- **Mogadishu, Kismayo and Bosaso are darker than the land around them** (0.26, 0.15 and 0.26 here; 0.42, 0.25 and 0.13 in WGLC), and few random places do as much (5 to 46 in 1,000). **But all three are on the coast, and the coast is dark.** Against only the coast land around them they are still at 0.42, 0.34 and 0.28 here, but 55 to 73 random coast places in 1,000 do as much (WGLC 17 to 121). So their darkness is mostly the coast's; a little more may be left, weak at most. Each is one cell.
- **The inland towns show nothing:** Baidoa 1.10, Beledweyne 1.02, Galkayo 0.77 and Garowe 0.60 here (WGLC 0.94, 1.22, 0.85, 0.64); 95 to 459 random places in 1,000 are as far from 1. All seven together are at 0.65 (WGLC 0.78), pulled down by the three coast towns; 114 and 261 random places in 1,000 do as much.

**What could mislead:**
- **The test cannot say why the coast is dark.** A sea breeze, the dry coastal belt, cells that hold some sea, or the networks locating strokes near the coast differently could all play a part. Both networks find it. A town is not shown to be the cause of anything here.
- **Few cells, few storms.** Most towns have one to four cells, and a fifth of all strokes fell on 26 days (see `quality.md`), so single cells swing a lot from year to year; the ranges show it.
- **The south, north of 8 N, and the 5 N split are lines drawn by hand,** and the coast bands are by distance from sea cell centres. Other lines would give somewhat different figures.
- **Somaliland is left out of the "land around".** For Bosaso and Garowe some of the land 50 to 150 km away would be in Somaliland; it is not used, so their "land around" is Somalia's side only. Somaliland's outline is rough, with a coast typed in by hand; a wrong cell there could only change which cells count as sea in the Gulf of Aden, far from most tests.
- **The far north-east is where the two networks disagree most** (see `quality.md`): this grid's brightest cells are there, WGLC's are not. Bosaso's coast land around takes in those bright cells.
- **The drift between the networks and the late-2025 question** (see `quality.md`) change both networks' totals, but each test compares places inside the same network and the same years, so they change little here.
- **Seven years,** and one network for the map.

Town centres: typed in by hand, to a hundredth of a degree. Somaliland's Gulf of Aden coast in `somaliland.py`: typed in by hand. Borders: the project's `data/borders.json`. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
