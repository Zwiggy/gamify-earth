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
