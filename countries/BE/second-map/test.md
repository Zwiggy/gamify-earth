# Belgium — tall-structure positive control

**One nominally interesting result, but no robust positive control after accounting for six tests.** Egem, Sint-Pieters-Leeuw and the surviving Wavre FM/TV mast were selected by documented height and location before inspecting proximity counts. Do not use the former Wavre medium-wave mast. All three controls are north of the DMI data cutoff at 50°N.

Use ground-classified regional observations (including neighbouring areas) during two full May–September seasons, 2024 and 2025. For each location select observations within 11 km and count those within 1 and 3 km. Compare with 5,000 chance simulations per site (seed 20261228), shifting each UTC day's nearby observations together with a random direction and uniform distance 3–8 km, preserving within-day clustering. Local distances use latitude-adjusted longitude. A point farther than 11 km cannot enter the 3 km circle after a shift of at most 8 km. Upper-tail Monte Carlo p-values use plus-one correction. Intervals are 95% null predictive intervals, not confidence intervals on an estimated effect.

| Site | Height | Ground observations within 11 km (UTC days) | Radius | Observed | Null mean | 95% null interval | p |
|---|---:|---:|---:|---:|---:|---:|---:|
| Egem | 305 m | 56 (14) | 1 km | 0 | 0.516 | 0–2 | 1.0000 |
| Egem | 305 m | 56 (14) | 3 km | 3 | 4.253 | 1–8 | 0.8446 |
| Sint-Pieters-Leeuw | 300 m | 73 (19) | 1 km | 2 | 0.638 | 0–2 | 0.1326 |
| Sint-Pieters-Leeuw | 300 m | 73 (19) | 3 km | 12 | 5.902 | 2–11 | 0.0182 |
| Wavre FM/TV mast | 232 m | 41 (16) | 1 km | 0 | 0.348 | 0–2 | 1.0000 |
| Wavre FM/TV mast | 232 m | 41 (16) | 3 km | 4 | 3.330 | 0–7 | 0.4323 |

The 3 km Sint-Pieters-Leeuw result is approximately twice its chance mean and nominally significant. However, Bonferroni correction for six exploratory site/radius comparisons yields approximately 0.1092, and no result passes corrected 0.05. A 3 km radius also cannot establish an individual tower strike. Regional network positioning, local weather gradients, urban/land-cover effects and uncertain detection completeness constrain the interpretation. The test is inconclusive as a positive control; it is not evidence of absence or proof of attraction. Do not infer effects of smaller features without a robust, independently confirmed control.

Sources (coordinates and heights): [Egem](https://en.wikipedia.org/wiki/VRT_Zendstation_Egem), [Pittem municipal brochure, p. 11](https://www.pittem.be/upload/documents/verbiestroute-brochure-2023.pdf), [Sint-Pieters-Leeuw](https://en.wikipedia.org/wiki/List_of_tallest_structures_in_Belgium) and [Wavre transmitter](https://en.wikipedia.org/wiki/Wavre_transmitter). Egem has differing published height estimates; municipal 305 m used, and no height appears in the distance test.

Reproduce with the regional CSVs from quality.md:

```sh
{ cat /tmp/be2024.csv; tail -n +2 /tmp/be2025.csv; } > /tmp/be-regional.csv
python3 countries/BE/second-map/test_masts.py /tmp/be-regional.csv
```
