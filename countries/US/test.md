# United States: what does lightning prefer?
Lower 48 states, 2003-2025, squares of 0.1 degree. The squares are too big for masts, so this tests things they can show: high ground, cities and rivers.

**New:** [does lightning come back to the same spot?](repeat/test.md) Single strikes around Kennedy Space Center.

## High ground, state by state
The highest quarter of each state's land against its lowest quarter; 1.00 means no different. Chance: the outline of the state takes its heights from up to 1,000 other places 100 to 400 km away, and the same sum is done (`test_high.py`). With 48 states, two or three would pass 0.05 by luck, so only values up to 0.001 count here.

| State | High land / low land | Low: under | High: over | Range | Years above 1 | Places tried | As far from 1 |
|---|---|---|---|---|---|---|---|
| Oregon | 4.00 | 666 m | 1464 m | 3.36-4.77 | 23 of 23 | 663 | 0.018 |
| California | 3.06 | 277 m | 1333 m | 2.68-3.43 | 23 of 23 | 514 | 0.117 |
| Washington | 2.73 | 357 m | 986 m | 2.20-3.41 | 22 of 23 | 595 | 0.000 |
| Arizona | 2.32 | 752 m | 1766 m | 2.09-2.58 | 23 of 23 | 918 | 0.000 |
| Utah | 2.27 | 1499 m | 2112 m | 2.10-2.44 | 23 of 23 | 1000 | 0.000 |
| Idaho | 1.81 | 1264 m | 1950 m | 1.64-2.00 | 22 of 23 | 901 | 0.000 |
| Nevada | 1.62 | 1461 m | 1940 m | 1.49-1.78 | 23 of 23 | 990 | 0.180 |
| Massachusetts | 1.34 | 39 m | 274 m | 1.14-1.57 | 14 of 23 | 472 | 0.322 |
| Connecticut | 1.19 | 77 m | 190 m | 1.05-1.36 | 16 of 23 | 498 | 0.727 |
| Rhode Island | 1.13 | 36 m | 132 m | 0.89-1.41 | 11 of 23 | 438 | 0.689 |
| New Mexico | 1.11 | 1383 m | 2088 m | 0.98-1.27 | 13 of 23 | 1000 | 0.763 |
| Maine | 1.07 | 107 m | 352 m | 0.91-1.22 | 12 of 23 | 450 | 0.691 |
| Ohio | 1.03 | 247 m | 318 m | 0.96-1.08 | 13 of 23 | 1000 | 0.841 |
| Delaware | 1.00 | 10 m | 18 m | 0.87-1.12 | 14 of 23 | 571 | 0.933 |
| Arkansas | 0.99 | 68 m | 229 m | 0.91-1.06 | 12 of 23 | 1000 | 0.908 |
| Pennsylvania | 0.97 | 288 m | 496 m | 0.90-1.07 | 9 of 23 | 825 | 0.936 |
| Missouri | 0.96 | 223 m | 306 m | 0.89-1.03 | 10 of 23 | 1000 | 0.838 |
| North Dakota | 0.92 | 455 m | 655 m | 0.84-1.03 | 10 of 23 | 901 | 0.099 |
| Vermont | 0.92 | 281 m | 506 m | 0.87-0.98 | 8 of 23 | 764 | 0.534 |
| Florida | 0.87 | 11 m | 36 m | 0.84-0.91 | 2 of 23 | 148 | 0.973 |
| Iowa | 0.86 | 276 m | 372 m | 0.78-0.97 | 8 of 23 | 1000 | 0.291 |
| South Dakota | 0.84 | 492 m | 802 m | 0.75-0.96 | 7 of 23 | 1000 | 0.168 |
| New York | 0.83 | 178 m | 488 m | 0.76-0.90 | 3 of 23 | 825 | 0.682 |
| Colorado | 0.82 | 1484 m | 2613 m | 0.68-0.99 | 6 of 23 | 1000 | 0.690 |
| Illinois | 0.81 | 165 m | 215 m | 0.72-0.90 | 2 of 23 | 1000 | 0.081 |
| New Jersey | 0.78 | 20 m | 105 m | 0.66-0.91 | 6 of 23 | 554 | 0.016 |
| Mississippi | 0.78 | 60 m | 123 m | 0.74-0.83 | 1 of 23 | 707 | 0.577 |
| Michigan | 0.74 | 220 m | 307 m | 0.68-0.81 | 2 of 23 | 1000 | 0.562 |
| Louisiana | 0.73 | 9 m | 59 m | 0.68-0.78 | 0 of 23 | 549 | 0.410 |
| Indiana | 0.73 | 201 m | 260 m | 0.65-0.82 | 2 of 23 | 1000 | 0.000 |
| Minnesota | 0.71 | 323 m | 413 m | 0.67-0.76 | 1 of 23 | 836 | 0.268 |
| Maryland | 0.69 | 16 m | 163 m | 0.61-0.78 | 1 of 23 | 642 | 0.103 |
| Kentucky | 0.67 | 182 m | 306 m | 0.62-0.73 | 0 of 23 | 1000 | 0.039 |
| Wisconsin | 0.64 | 272 m | 382 m | 0.57-0.70 | 1 of 23 | 1000 | 0.135 |
| Texas | 0.62 | 132 m | 830 m | 0.57-0.68 | 1 of 23 | 812 | 0.623 |
| New Hampshire | 0.61 | 210 m | 469 m | 0.48-0.76 | 4 of 23 | 632 | 0.161 |
| Oklahoma | 0.60 | 252 m | 471 m | 0.53-0.68 | 0 of 23 | 1000 | 0.385 |
| Alabama | 0.57 | 78 m | 202 m | 0.53-0.62 | 0 of 23 | 715 | 0.015 |
| Georgia | 0.57 | 65 m | 230 m | 0.51-0.63 | 0 of 23 | 592 | 0.188 |
| Tennessee | 0.57 | 158 m | 380 m | 0.52-0.61 | 0 of 23 | 1000 | 0.048 |
| Virginia | 0.56 | 85 m | 566 m | 0.50-0.61 | 0 of 23 | 686 | 0.050 |
| Wyoming | 0.55 | 1514 m | 2247 m | 0.49-0.63 | 0 of 23 | 1000 | 0.440 |
| North Carolina | 0.52 | 24 m | 275 m | 0.46-0.58 | 0 of 23 | 491 | 0.057 |
| West Virginia | 0.51 | 316 m | 680 m | 0.47-0.55 | 0 of 23 | 984 | 0.301 |
| Nebraska | 0.50 | 525 m | 1031 m | 0.44-0.58 | 0 of 23 | 1000 | 0.289 |
| Montana | 0.49 | 879 m | 1537 m | 0.44-0.55 | 0 of 23 | 901 | 0.567 |
| South Carolina | 0.42 | 26 m | 159 m | 0.38-0.47 | 0 of 23 | 631 | 0.138 |
| Kansas | 0.40 | 382 m | 776 m | 0.34-0.48 | 1 of 23 | 1000 | 0.286 |

**Reading:**
- **Washington, Arizona, Utah and Idaho: yes.** High land gets 1.8 to 2.7 times the lightning of low land, and none of the other places did as much. Oregon (4.0) and California (3.1) have larger ratios, but other places reach them more often.
- **Most of the east and the plains: not shown.** From Kansas to the Carolinas the high land gets *less*, but so it does when the heights are taken from elsewhere: it lies further from the Gulf of Mexico's warm, wet air. Height and moisture cannot be told apart this way.
- **Indiana** passes in the other direction (0.73). Its high land differs from its low land by only 60 m, so something else that varies the same way is the likelier reason.

## Cities
Land within 15 km of a city, against the land 30 to 80 km away. What height explains is taken out. Chance: the whole set of cities is slid 100 to 400 km (`test.py`).

| Group | Cells | Times the land around | Odd years | Even years | By chance (95 %) | Slid sets as high |
|---|---|---|---|---|---|---|
| 50 cities of 1 million or more | 317 | 1.02 | 1.02 | 1.00 | 0.95-1.03 | 9 % |
| 125 cities of 200,000 to 1 million | 845 | 1.04 | 1.04 | 1.04 | 0.97-1.02 | 0 of 962 |
| 265 towns under 50,000 | 1,860 | 1.00 | 1.00 | 1.00 | 0.99-1.02 | 87 % |

Each big city by itself, against every 15 km circle on land in its half of the country. "1M" counts the wider urban area, so some suburbs have their own row:

| City | Times the land around | Odd years | Even years | Circles as high |
|---|---|---|---|---|
| New York | 1.29 | 1.11 | 1.45 | 24 of 4630 |
| Los Angeles | 1.02 | 1.14 | 0.79 | 2140 of 4345 |
| Chicago | 1.07 | 0.97 | 1.19 | 762 of 4630 |
| Miami | 1.18 | 1.19 | 1.17 | 120 of 4630 |
| Philadelphia | 1.13 | 1.21 | 1.04 | 275 of 4630 |
| Dallas | 1.01 | 1.05 | 0.95 | 2237 of 4630 |
| Atlanta | 1.31 | 1.31 | 1.32 | 17 of 4630 |
| Boston | 1.23 | 1.12 | 1.32 | 49 of 4630 |
| Houston | 1.47 | 1.55 | 1.39 | 0 of 4630 |
| Washington,  D.C. | 1.25 | 1.24 | 1.27 | 38 of 4630 |
| Detroit | 1.22 | 1.16 | 1.31 | 58 of 4630 |
| Phoenix | 0.77 | 0.82 | 0.74 | 4096 of 4345 |
| Seattle | 1.20 | 1.52 | 0.84 | 407 of 4345 |
| Irvine | 0.70 | 0.70 | 0.70 | 4202 of 4345 |
| San Diego | 0.37 | 0.42 | 0.30 | 4342 of 4345 |
| Minneapolis | 1.06 | 1.13 | 0.98 | 1015 of 4630 |
| Tampa | 1.35 | 1.32 | 1.40 | 10 of 4630 |
| Denver | 1.22 | 1.45 | 0.94 | 349 of 4345 |
| Baltimore | 1.29 | 1.28 | 1.31 | 23 of 4630 |
| St. Louis | 1.22 | 1.27 | 1.19 | 59 of 4630 |
| Fort Lauderdale | 1.08 | 1.13 | 1.04 | 605 of 4630 |
| Long Beach | 0.66 | 0.68 | 0.64 | 4252 of 4345 |
| Cleveland | 0.97 | 1.00 | 0.94 | 3120 of 4630 |
| Portland | 1.14 | 1.03 | 1.23 | 735 of 4345 |
| Pittsburgh | 1.12 | 1.16 | 1.09 | 296 of 4630 |
| Las Vegas | 0.79 | 0.84 | 0.74 | 4052 of 4345 |
| San Bernardino | 0.60 | 0.61 | 0.58 | 4290 of 4345 |
| San Jose | 0.78 | 0.61 | 0.94 | 4061 of 4345 |
| Cincinnati | 1.10 | 1.14 | 1.07 | 419 of 4630 |
| Sacramento | 1.02 | 1.04 | 0.91 | 2103 of 4345 |
| San Antonio | 1.05 | 1.07 | 1.04 | 1145 of 4630 |
| Kansas City | 1.12 | 1.10 | 1.14 | 321 of 4630 |
| Ft.  Worth | 1.01 | 1.02 | 1.00 | 2248 of 4630 |
| Indianapolis | 1.10 | 1.04 | 1.17 | 443 of 4630 |
| Milwaukee | 0.99 | 0.94 | 1.04 | 2641 of 4630 |
| Orlando | 1.33 | 1.35 | 1.31 | 14 of 4630 |
| Providence | 0.91 | 0.87 | 0.96 | 4143 of 4630 |
| Columbus | 1.06 | 1.03 | 1.09 | 1003 of 4630 |
| West Palm Beach | 1.00 | 1.05 | 0.95 | 2378 of 4630 |
| Raleigh | 1.05 | 1.09 | 1.01 | 1220 of 4630 |
| Austin | 1.02 | 0.98 | 1.08 | 1865 of 4630 |
| Birmingham | 1.18 | 1.14 | 1.24 | 111 of 4630 |
| Mesa | 0.71 | 0.66 | 0.77 | 4194 of 4345 |
| Memphis | 1.07 | 1.05 | 1.09 | 882 of 4630 |
| Norfolk | 1.28 | 1.35 | 1.22 | 25 of 4630 |
| Bridgeport | 0.88 | 0.86 | 0.91 | 4370 of 4630 |
| Buffalo | 0.99 | 1.04 | 0.92 | 2755 of 4630 |

**Reading:**
- **Houston stands out:** 1.47 times the land around it, 1.55 in odd years and 1.39 in even ones, and none of 4,630 circles in the east is as high. That holds even with 47 cities tried.
- **Tampa, Orlando, Atlanta, Baltimore, New York and Norfolk** are also high (1.28 to 1.35), each beaten by 10 to 25 of 4,630 circles. With 47 tries each of these alone is a hint, not proof.
- **Big cities as a group: not shown.** Many in the east are above 1, and several in the dry west and on the Pacific coast are well below.
- **Middle-sized cities: a small excess, 4 %.** It repeats in odd and even years.
- **Why is not answered.** City heat, smoke, sea breezes and bays all sit in the same places. Houston, Tampa and Norfolk are on bays.

## Rivers, and places where rivers meet
Natural Earth's rivers, 607 places where two named rivers meet. Height taken out.

| Squares | Cells | Times the land around | By chance (95 %) | Slid sets as high |
|---|---|---|---|---|
| With a river | 15,779 | 1.00 | 1.00-1.01 | 95 % |
| Where rivers meet | 410 | 1.00 | 0.99-1.02 | 61 % |

Against other river squares within 100 km, the meeting places have 1.00 and random river squares 0.98 to 1.01.

**Reading: no effect, neither for rivers nor for where they meet.** A square is about 10 km wide, so an effect of a few hundred metres would be diluted beyond sight. This says nothing about water under the ground, which these maps do not show.

## Run it
```
python3 fetch.py --all; python3 reduce.py; python3 heights.py
python3 fetch.py 2013-01-01 2027-01-01 strokes-ak.csv
python3 grid.py strokes-ak.csv FLASHMAP_FILE
python3 test.py; python3 test_high.py
```
