# United Kingdom: can the regional feeds see tall masts?

**Positive control did not pass. The test is inconclusive, not evidence that tall masts do not attract lightning.** Data from 1 May–30 September 2025; west of 5°W is ATDnet (unknown event class), east is DMI (ground only). The two feeds are not pooled in any site's test.

Select five documented tall broadcast structures (two in Northern Ireland, three in eastern Great Britain). The locations are factual public broadcast-site coordinates. Count observations within 1 km, with a 3 km sensitivity check for reported network location uncertainty. Use observations within 11 km regardless of national boundary, as long as from the same feed. Local coordinates account for latitude. Sites were selected by height and geography, before looking at proximity counts.

**Chance control:** 5,000 Monte Carlo trials, seed 20261228. For each site and UTC day, translate every nearby observation by the same random vector (uniform direction and distance 3–8 km); this preserves within-day clustering. Null predictive intervals, not confidence intervals on a physical effect. One-sided p-values for excess proximity; exploratory, not adjusted for multiple comparisons.

| Structure | Height | Within 11 km (dates) | Radius | Observed | Chance mean | 95% null interval | p |
|---|---:|---:|---:|---:|---:|---:|---:|
| Strabane | 305.5 m | 13 (4) | 1 km | 0 | 0.053 | 0–1 | 1.0000 |
| Strabane | 305.5 m | 13 (4) | 3 km | 1 | 0.520 | 0–3 | 0.3071 |
| Black Mountain | 228.6 m | 16 (3) | 1 km | 0 | 0.125 | 0–1 | 1.0000 |
| Black Mountain | 228.6 m | 16 (3) | 3 km | 1 | 1.130 | 0–5 | 0.4827 |
| Emley Moor | 319 m | 0 (0) | 1 km | 0 | 0.000 | 0–0 | 1.0000 |
| Emley Moor | 319 m | 0 (0) | 3 km | 0 | 0.000 | 0–0 | 1.0000 |
| Belmont | 351.7 m | 4 (1) | 1 km | 0 | 0.048 | 0–1 | 1.0000 |
| Belmont | 351.7 m | 4 (1) | 3 km | 0 | 0.369 | 0–2 | 1.0000 |
| Durris | 306.6 m mast | 9 (5) | 1 km | 0 | 0.074 | 0–1 | 1.0000 |
| Durris | 306.6 m mast | 9 (5) | 3 km | 0 | 0.525 | 0–2 | 1.0000 |

The archive is sparse; no site shows a reliably detectable excess over chance. Emley Moor has no nearby detections, so its p-value is not meaningful evidence of absence. The DMI data are strongly biased toward coastal regions and ATDnet is regional and ground-biased but not classified. Positional uncertainty also limits this experiment. **Do not proceed to infer effects of smaller ground features.** More seasons or nationwide high-quality observations are needed.

Reproduce with `python3 countries/GB/second-map/test_masts.py strokes.csv` (NumPy; full combined output from fetch.py; no downloads).

Sources (factual mast dimensions and coordinates): [Strabane](https://en.wikipedia.org/wiki/Strabane_transmitting_station), [Black Mountain](https://en.wikipedia.org/wiki/Black_Mountain_transmitting_station) and [Ofcom](https://www.ofcom.org.uk/siteassets/resources/documents/manage-your-licence/tv/mux/mux-northern-ireland/licence-ni-mux.pdf), [Emley Moor](https://en.wikipedia.org/wiki/Emley_Moor_transmitting_station), [Belmont height](https://slha.org.uk/catalogue_item/south-willingham-belmont-transmitting-station) and [coordinates](https://commons.wikimedia.org/wiki/Category:Belmont_transmitting_station), [Durris mast height](https://en.wikipedia.org/wiki/Durris_transmitting_station) and [coordinates](https://commons.wikimedia.org/wiki/File:Durris_TV_Transmitter_Mast_-_geograph.org.uk_-_44025.jpg).
