# Singapore: what does lightning prefer?
Singapore has many tall things in a small place. Does the ground near them get more strokes than chance?

**Method:** count ground strokes within a radius of each thing. Then move every stroke 3 to 8 km in a random direction and count again, 200 times. 1.00 means no different from chance. The ranges (95 %) come from resampling the 265 storm days 2,000 times. Only strokes within 40 km of the middle of Singapore are used (134,771), so that a moved stroke comes from where the network sees. Things within 300 m of each other count as one site. `test.py` does all of it, on 1 January to 27 December 2026.

| Near | Sites | Strokes | By chance | Times chance | Range |
|---|---|---|---|---|---|
| **Everything with a known height of 50 m or more, and the tall buildings, within 300 m** | 34 | 316 | 207.1 | **1.53** | 0.99-2.03 |
| The same, within 500 m | 34 | 566 | 482.0 | 1.17 | 0.85-1.51 |
| The same, within 1 km | 34 | 1,389 | 1,329.5 | 1.04 | 0.85-1.23 |
| Buildings of 150 m or 45 floors and more, within 300 m | 29 | 239 | 169.6 | 1.41 | 0.81-1.99 |
| The same, within 1 km | 29 | 974 | 925.8 | 1.05 | 0.79-1.28 |
| Masts, towers and chimneys of 100 m or more, within 300 m | 4 | 75 | 37.8 | 1.98 | 0.80-3.48 |
| The same, within 1 km | 4 | 367 | 355.7 | 1.03 | 0.71-1.36 |
| Masts and towers with no height given, within 300 m | 62 | 501 | 498.6 | 1.00 | 0.83-1.20 |
| The same, within 1 km | 62 | 4,433 | 4,579.0 | 0.97 | 0.88-1.06 |
| Chimneys with no height given, within 300 m | 27 | 287 | 275.9 | 1.04 | 0.81-1.27 |

**Reading: a hint, not shown.**
- The tall things together have one and a half times the strokes of chance within 300 m, and the effect fades with distance (1.17 at 500 m, 1.04 at 1 km), as around masts in Finland and Denmark. But the range reaches down to 0.99, so one year does not settle it.
- The four tallest masts and chimneys have twice chance, on 75 strokes; the range is very wide.
- Masts and towers with no height given show nothing at all (1.00). Most of them are probably low.

**What could mislead:**
- **One year, 265 storm days.** A few storms over the city centre, where the tall buildings stand close together, could make the whole result.
- **The tall buildings are in one place.** 29 sites, most in the centre and by the harbour: if that area had more lightning this year for any reason, a stroke moved 3 to 8 km away would land where there was less.
- **The position error is not given.** If it is several hundred metres, an effect within 300 m is smeared out and looks weaker than it is.
- **Heights come from OpenStreetMap** and are missing for most masts.
- A second year is being fetched; adding it would narrow the ranges.

Tall things: OpenStreetMap contributors, ODbL, https://www.openstreetmap.org/copyright , fetched 2026-12-28. Strokes: NEA Lightning Observation, data.gov.sg, Singapore Open Data Licence version 1.0.
