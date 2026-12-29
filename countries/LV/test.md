# Latvia: does lightning concentrate near tall structures?

Checked 2026-12-28. FMI ground-classified events in the Latvia fetch box, 2022–2026 (May–September), restricting reported major error ellipse to 0.5 km or less: 317,155 records on 398 event days. Data: FMI, CC BY 4.0, processed.

## Positive control

The sites were selected before testing their lightning counts, from published broadcast-site coordinates and heights. The tall group is nine reported structures at least 150 m high, and four 60–120 m sites form an exploratory comparison. These are a convenience sample, not a comprehensive national tower inventory.

For each site, count events within 300 m. Then randomly displace each nearby event 3–8 km in a uniform random direction and distance, retaining the same event pool; repeat 1,000 times with a fixed seed. Use records from the entire surrounding box rather than clipping to land or the national boundary, so the shift is not biased by discarding events that cross a border. A local kilometre projection is sufficient for distances at this scale. Compute a 95% interval for the observed/expected ratio by bootstrapping entire event days (all sites together, 2,000 replicates). The 500 m radius is a sensitivity check.

| Group | Radius | Observed | Mean chance | Times chance | Day-bootstrap 95% |
|---|---:|---:|---:|---:|---:|
| Nine ≥150 m sites | 300 m | 64 | 6.577 | **9.73** | 5.65–15.28 |
| Tall, excluding Riga | 300 m | 31 | 5.499 | **5.64** | 2.05–9.78 |
| Four 60–120 m sites | 300 m | 2 | 3.656 | 0.55 | 0.00–1.04 |
| Nine ≥150 m sites | 500 m | 79 | 18.189 | **4.34** | 2.79–6.48 |
| Tall, excluding Riga | 500 m | 43 | 15.132 | **2.84** | 1.60–4.30 |
| Four 60–120 m sites | 500 m | 7 | 10.364 | 0.68 | 0.14–1.01 |

At 300 m the tall-site null simulations had a 95% range of 2–12 events, below 64 observed; the result survives excluding the 368 m Riga tower. The small-site comparison has too few events and provides no convincing evidence of concentration. It does not prove that shorter towers are protective or unaffected.

The method detects the tall-structure positive control, but this observational comparison cannot isolate tower height from hilltop siting, coast/river effects, urban surroundings, storm paths or location/detection errors. Reported 0.5 km error is comparable to the test radius, so these are nearby *reported* events, not verified physical hits. Individual random shifts also break storm spatial clustering; the storm-day bootstrap addresses temporal clustering only. Do not treat the simulated p-values as a causal test. No claim about rivers, faults or geology is made.

Sites are public factual locations and reported heights from [Telekom Baltija's 2024 regulatory filing, p. 7](https://www.sprk.gov.lv/sites/default/files/2024-09/Telekom_Baltija_KD_radiofrekvencu_450Mhz_lietosanas_ties%C4%ABbu_pagarinasanas_iespejamibu_2024.pdf#page=7). Height is taken as reported; it may represent the antenna rather than total structural height. Riga's height was cross-checked with [LVRTC](https://www.lvrtc.lv/jaunumi/jaunumi/rigas-radio-un-televizijas-torni-tiks-ieviesta-automatizeta-konstrukciju-tehniska-monitoringa-sistema/) and its position with [the tower article](https://en.wikipedia.org/wiki/Riga_Radio_and_TV_Tower). Not all other site coordinates or operational dates were independently field-verified. The file `test.py` contains the explicit site selection and reproducible test. Run it with the same seasonal box CSVs.

## A longer run, another list of masts, and the ground around them
Added in review. The table above was rerun and came out the same. `seasons.py` then asks again with thirteen summers (2014-2026; 1,454,209 ground strokes in the box) and with every structure of 100 m or more that has a height in OpenStreetMap (`osm-sites.csv`). Things within 300 m of each other count as one site. Stated error 0.5 km or less unless the row says otherwise; storm days resampled.

| Near | Sites | Strokes | By chance | Times chance | Range |
|---|---:|---:|---:|---:|---:|
| **150 m or more, within 300 m** | 11 | 105 | 20.9 | **5.04** | 3.34-7.20 |
| The same without the Riga TV tower | 10 | 52 | 18.6 | 2.80 | 1.64-4.34 |
| The same, 2014-2021 only | 11 | 35 | 12.2 | 2.86 | 1.60-4.54 |
| The same, 2022-2026 only | 11 | 70 | 8.3 | 8.41 | 4.52-14.99 |
| The same, every stroke whatever its stated error | 11 | 128 | 35.6 | 3.59 | 2.50-5.07 |
| **150 m or more, ring 1 to 2 km away** | 11 | 532 | 583.3 | **0.91** | 0.76-1.05 |
| 100 to 150 m, within 300 m | 17 | 16 | 26.9 | 0.60 | 0.33-0.88 |
| The same, ring 1 to 2 km away | 17 | 833 | 856.9 | 0.97 | 0.86-1.08 |
| The same, within 300 m, every stroke | 17 | 57 | 62.3 | 0.92 | 0.63-1.20 |

- **The tall masts stand out again,** with other masts in the list and in the years the first test did not use. Lithuania and Estonia, with the same network, give 5.0 and 4.5.
- **It is the mast, not the place it stands on.** A hill, a town or a storm path would light up the ring 1 to 2 km away as well. The ring gets no more than chance.
- **The effect looks stronger in the later years.** Better positions would do that. So would a few busy storms over Riga; the ranges overlap, only just.
- **Structures of 100 to 150 m get fewer well-placed strokes than chance** (16 against 27), but no fewer when all strokes are counted. So it depends on which strokes are kept, and it is not evidence that they protect anything.

Structures: OpenStreetMap contributors, ODbL 1.0, https://www.openstreetmap.org/copyright , fetched 2026-12-29.

The result is evidence of a local association at the scale of the reported locations, not a determination of what each stroke actually hit.

The optional `close-up.png` shows the Riga tower's 8 km square (289 reported ground events with error ≤0.5 km, including 33 within 300 m). Regenerate `close-up.csv` with `analyse.py`, then run `python3 tools/draw_map.py LV --close-up 56.924185 24.137487 4 "Riga TV tower"` from the repository root.
