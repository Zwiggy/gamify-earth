# Netherlands — tall-structure positive control

**No statistically detectable excess; positive control did not pass.** This is an exploratory test using the two tallest Dutch broadcast towers (Gerbrandy and Smilde) and the Cabauw meteorological mast; they were chosen on physical height and public locations, before examining proximity counts. Source: 2024 and 2025 May–September DMI ground-classified observations.

For each tower, count observations within 1 km and 3 km, using all regional ground observations within 11 km. For 5,000 chance simulations per site (seed 20261228), displace each UTC day's local observations together by a random 3–8 km vector, with uniform direction and uniform distance, retaining within-day clustering. Local planar distances use latitude-adjusted longitude. The 11 km search includes every point that could enter the 3 km radius after an 8 km shift. Report upper-tail Monte Carlo p-values (plus-one correction) and 95% null predictive intervals, not confidence intervals about the effect itself. No multiple-testing adjustments; no result meets even the nominal 0.05 threshold.

| Site | Height | Ground observations within 11 km (UTC days) | Radius | Observed | Null mean | 95% null interval | p |
|---|---:|---:|---:|---:|---:|---:|---:|
| Gerbrandy | 366.8 m | 38 (16) | 1 km | 1 | 0.261 | 0–2 | 0.2332 |
| Gerbrandy | 366.8 m | 38 (16) | 3 km | 4 | 2.545 | 0–6 | 0.2384 |
| Smilde | 303.5 m | 60 (15) | 1 km | 2 | 0.453 | 0–2 | 0.0820 |
| Smilde | 303.5 m | 60 (15) | 3 km | 8 | 4.323 | 1–10 | 0.1028 |
| Cabauw | 213 m | 42 (16) | 1 km | 0 | 0.283 | 0–2 | 1.0000 |
| Cabauw | 213 m | 42 (16) | 3 km | 3 | 2.753 | 0–6 | 0.5173 |

Smilde has the strongest apparent excess but it remains compatible with chance. The random-shift null is local and preserves day-level clustering, but does not explicitly model weather gradients, terrain, land cover or detection efficiency. Sparse regional observations and uncertain positioning may limit power. The result cannot establish that mast attraction is absent. Do not use this source to infer effects of smaller structures, rivers or faults without a successful positive control and independent detection coverage assessment.

Locations and heights: [Gerbrandy Tower](https://en.wikipedia.org/wiki/Gerbrandy_Tower), [Zendstation Smilde](https://en.wikipedia.org/wiki/Zendstation_Smilde), [Dutch tall structures list](https://en.wikipedia.org/wiki/List_of_tallest_structures_in_the_Netherlands) (coordinates and Cabauw).

Reproduce after the two downloads in quality.md:

```sh
{ cat /tmp/nl2024.csv; tail -n +2 /tmp/nl2025.csv; } > /tmp/nl-regional.csv
python3 countries/NL/test_masts.py /tmp/nl-regional.csv
```

## Added in review: do the cities or the IJsselmeer stand out?

The towers above need single strokes. Bigger things can be tested on two world grids with cells of about 28 by 17 km, all months of 2019-2025: FLASHMAP (Vaisala's GLD360 network) and WGLC (WWLLN). For each city, the land cells within 25 km are compared with the land 50 to 150 km away; 1.00 means no different. The six were picked for size before their figures were seen (`tools/around.py`, with the files in `world/`).

| Place | Network | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |
|---|---|---|---|---|---|---|---|---|
| Amsterdam | FLASHMAP | 2 | 0.542 | 70 | 0.535 | 1.01 | 0.74-1.30 | 3 of 7 |
| Amsterdam | WGLC | 2 | 0.224 | 70 | 0.2 | 1.12 | 0.76-1.48 | 4 of 7 |
| Rotterdam | FLASHMAP | 5 | 0.418 | 72 | 0.509 | 0.82 | 0.58-1.08 | 2 of 7 |
| Rotterdam | WGLC | 5 | 0.154 | 72 | 0.197 | 0.78 | 0.50-1.06 | 3 of 7 |
| The Hague | FLASHMAP | 3 | 0.431 | 64 | 0.494 | 0.87 | 0.67-1.06 | 3 of 7 |
| The Hague | WGLC | 3 | 0.144 | 64 | 0.194 | 0.74 | 0.51-1.00 | 2 of 7 |
| Utrecht | FLASHMAP | 4 | 0.466 | 86 | 0.577 | 0.81 | 0.55-1.13 | 2 of 7 |
| Utrecht | WGLC | 4 | 0.204 | 86 | 0.215 | 0.95 | 0.69-1.27 | 3 of 7 |
| Eindhoven | FLASHMAP | 5 | 0.552 | 110 | 0.591 | 0.93 | 0.70-1.24 | 3 of 7 |
| Eindhoven | WGLC | 5 | 0.219 | 110 | 0.221 | 0.99 | 0.74-1.23 | 4 of 7 |
| Groningen | FLASHMAP | 5 | 0.421 | 64 | 0.617 | 0.68 | 0.56-0.94 | 1 of 7 |
| Groningen | WGLC | 5 | 0.111 | 64 | 0.185 | 0.60 | 0.40-0.80 | 1 of 7 |

The control: the same circles round every land cell of the country and every corner between cells, which overlap (`tools/moved.py`). For the IJsselmeer, its cells against the land within 100 km, then its shape moved over land.

| Place | Network | Times the land around | Places tried | Middle | 95 % between | Lowest and highest | As far from 1, same side |
|---|---|---|---|---|---|---|---|
| Amsterdam | FLASHMAP | 1.014 | 140 | 0.89 | 0.51-1.22 | 0.470-1.31 | 35 |
| Amsterdam | WGLC | 1.118 | 140 | 0.95 | 0.49-1.35 | 0.454-1.47 | 23 |
| Rotterdam | FLASHMAP | 0.822 | 140 | 0.89 | 0.51-1.22 | 0.470-1.31 | 50 |
| Rotterdam | WGLC | 0.779 | 140 | 0.95 | 0.49-1.35 | 0.454-1.47 | 45 |
| The Hague | FLASHMAP | 0.873 | 140 | 0.89 | 0.51-1.22 | 0.470-1.31 | 67 |
| The Hague | WGLC | 0.740 | 140 | 0.95 | 0.49-1.35 | 0.454-1.47 | 42 |
| Utrecht | FLASHMAP | 0.809 | 140 | 0.89 | 0.51-1.22 | 0.470-1.31 | 47 |
| Utrecht | WGLC | 0.949 | 140 | 0.95 | 0.49-1.35 | 0.454-1.47 | 70 |
| Eindhoven | FLASHMAP | 0.934 | 140 | 0.89 | 0.51-1.22 | 0.470-1.31 | 83 |
| Eindhoven | WGLC | 0.991 | 140 | 0.95 | 0.49-1.35 | 0.454-1.47 | 80 |
| Groningen | FLASHMAP | 0.683 | 140 | 0.89 | 0.51-1.22 | 0.470-1.31 | 34 |
| Groningen | WGLC | 0.599 | 140 | 0.95 | 0.49-1.35 | 0.454-1.47 | 25 |
| IJsselmeer (8 cells) | FLASHMAP | 0.763 | 14 | 0.81 | 0.55-1.02 | 0.546-1.05 | 5 |
| IJsselmeer (8 cells) | WGLC | 0.806 | 14 | 0.75 | 0.53-1.06 | 0.519-1.08 | 8 |

| Group | Network | Mean of times the land around | Middle of 1,000 random groups | 95 % between | Random groups as far from 1, same side |
|---|---|---|---|---|---|
| All six cities together | FLASHMAP | 0.86 | 0.87 | 0.71-1.03 | 427 of 1000 |
| All six cities together | WGLC | 0.86 | 0.91 | 0.72-1.08 | 338 of 1000 |

**Reading: nothing stands out.**
- **Cities: not shown.** The six together have 0.86 times the strokes around them in both networks; random groups have 0.87 and 0.91.
- **Groningen is lowest** (0.68 and 0.60), but 34 and 25 of 140 places are as low.
- **The IJsselmeer: not shown.** 0.76 and 0.81, but its shape fits in only 14 places on land, and they give 0.81 and 0.75 in the middle.
- **The coast could not be tested.** The coast strip fits nowhere inland, and no place in the country is more than 150 km from the sea.

FLASHMAP: CC BY 4.0, https://zenodo.org/records/18925362 . WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .

## Added 2026-12-30: the masts again, with 14 structures and 20 years
All 14 places with something of 150 m or more in OpenStreetMap, against flashes placed by three or more sensors. Each day's flashes are moved together 3 to 8 km, 1,000 times. The test is local, so it does not matter that the network sees some regions better. `test_tall.py` does it.

**2022-2026, when positions near Denmark are good (94,297 flashes in the region):**

| Structures | Within | Flashes | By chance | Times chance | Range | Shifted counts as high |
|---|---|---|---|---|---|---|
| all 14 | 0.3 km | 3 | 3.5 | 0.86 | 0.00-2.01 | 673 of 1000 |
| all 14 | 0.5 km | 16 | 9.6 | 1.66 | 0.83-2.80 | 35 of 1000 |
| all 14 | 1 km | 38 | 39.1 | 0.97 | 0.59-1.43 | 578 of 1000 |
| all 14 | 2 km | 158 | 156.1 | 1.01 | 0.67-1.41 | 444 of 1000 |
| all 14 | 3 km | 335 | 351.2 | 0.95 | 0.61-1.34 | 752 of 1000 |
| 300 m and more | 0.3 km | 0 | 0.5 | 0.00 | 0.00-0.00 | 1000 of 1000 |
| 300 m and more | 0.5 km | 5 | 1.5 | 3.43 | 0.69-6.85 | 23 of 1000 |
| 300 m and more | 1 km | 8 | 6.0 | 1.32 | 0.50-2.32 | 269 of 1000 |
| 300 m and more | 2 km | 28 | 23.8 | 1.18 | 0.63-1.85 | 258 of 1000 |
| 300 m and more | 3 km | 50 | 53.7 | 0.93 | 0.47-1.49 | 673 of 1000 |
| 150 to 213 m | 0.3 km | 3 | 3.0 | 1.01 | 0.00-2.37 | 569 of 1000 |
| 150 to 213 m | 0.5 km | 11 | 8.2 | 1.34 | 0.49-2.32 | 201 of 1000 |
| 150 to 213 m | 1 km | 30 | 33.1 | 0.91 | 0.51-1.33 | 733 of 1000 |
| 150 to 213 m | 2 km | 130 | 132.4 | 0.98 | 0.63-1.41 | 565 of 1000 |
| 150 to 213 m | 3 km | 285 | 297.5 | 0.96 | 0.60-1.42 | 720 of 1000 |

**2007-2026 (295,614 flashes):**

| Structures | Within | Flashes | By chance | Times chance | Range | Shifted counts as high |
|---|---|---|---|---|---|---|
| all 14 | 0.3 km | 5 | 11.1 | 0.45 | 0.09-0.90 | 986 of 1000 |
| all 14 | 0.5 km | 31 | 31.2 | 0.99 | 0.61-1.38 | 543 of 1000 |
| all 14 | 1 km | 115 | 124.9 | 0.92 | 0.71-1.15 | 823 of 1000 |
| all 14 | 2 km | 506 | 497.5 | 1.02 | 0.81-1.23 | 364 of 1000 |
| all 14 | 3 km | 1138 | 1118.5 | 1.02 | 0.83-1.27 | 305 of 1000 |
| 300 m and more | 0.3 km | 0 | 2.3 | 0.00 | 0.00-0.00 | 1000 of 1000 |
| 300 m and more | 0.5 km | 7 | 6.4 | 1.10 | 0.31-2.04 | 439 of 1000 |
| 300 m and more | 1 km | 25 | 25.6 | 0.98 | 0.59-1.45 | 571 of 1000 |
| 300 m and more | 2 km | 107 | 100.6 | 1.06 | 0.72-1.47 | 268 of 1000 |
| 300 m and more | 3 km | 227 | 226.4 | 1.00 | 0.72-1.31 | 474 of 1000 |
| 150 to 213 m | 0.3 km | 5 | 8.9 | 0.56 | 0.11-1.13 | 942 of 1000 |
| 150 to 213 m | 0.5 km | 24 | 24.9 | 0.97 | 0.56-1.41 | 596 of 1000 |
| 150 to 213 m | 1 km | 90 | 99.3 | 0.91 | 0.67-1.17 | 845 of 1000 |
| 150 to 213 m | 2 km | 399 | 396.9 | 1.01 | 0.81-1.22 | 476 of 1000 |
| 150 to 213 m | 3 km | 911 | 892.2 | 1.02 | 0.83-1.24 | 295 of 1000 |

**Reading: still not shown.** In 2022-2026 there are more flashes than chance within 500 m (16 against 9.6; for the two tallest masts 5 against 1.5), but not within 300 m or 1 km, and with 15 rows a few low values are expected by luck. In Finland and Denmark tall masts give 8 to 9 times chance within 300 m. That the Netherlands does not is most likely because the sensors are far away and the positions rough. **So this data cannot say what lightning prefers there.**
