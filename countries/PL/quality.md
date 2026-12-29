# Poland: how good is the data?
Checked 2026-12-29. The map is a world grid: ground strokes per day and cell of 0.25 degree (FLASHMAP, from Vaisala's GLD360 network), 2019-2025. Poland has a network of its own, PERUN, but its data is not used yet: we have asked its owner whether the results may be published (`source.json`). Until then the map is compared with itself, with a second world grid (WGLC, from the WWLLN network) and with Finland's network. `check.py` does all of it.

**Why not Finland's data?** Finland's open service locates single strokes over Poland, but it hears less with distance. For one ground stroke in FLASHMAP, May to September 2019-2025 (west and east of 19 E):

| Part of the country | Cells | WGLC | Finland (FMI) |
|---|---|---|---|
| 54-55 N, west | 31 | 0.31 | 0.52 |
| 54-55 N, east | 29 | 0.24 | 0.84 |
| 53-54 N, west | 75 | 0.26 | 0.29 |
| 53-54 N, east | 74 | 0.20 | 0.64 |
| 52-53 N, west | 72 | 0.24 | 0.18 |
| 52-53 N, east | 74 | 0.21 | 0.42 |
| 51-52 N, west | 66 | 0.26 | 0.11 |
| 51-52 N, east | 74 | 0.26 | 0.15 |
| 50-51 N, west | 44 | 0.32 | 0.02 |
| 50-51 N, east | 76 | 0.32 | 0.01 |
| 49-50 N, west | 3 | 0.31 | 0.00 |
| 49-50 N, east | 40 | 0.33 | 0.01 |

The second world network keeps between 0.20 and 0.33 everywhere. Finland's falls from 0.84 to nothing. A map from it would show the south dark, where the two others show it brightest.

- **Nothing is missing from the file.** 2,187,188,969 bytes, and the MD5 sum matches the one Zenodo lists. All 2,557 days are there. The counts are whole numbers, none negative, and no cell in the country is empty.
- **The amount:** 2,706,124 ground strokes in seven years on 658 quarter-degree cells, 1.24 per km² per year. One cell in twenty has under 0.58, one in twenty over 2.26.
- **The brightest part is the far south, by the mountains:** the south-east corner at 49.1 to 49.4 N, 22.4 to 22.6 E (3.3 to 3.4 per km² per year) and the border hills at 49.6 N 19.4 E (3.1).
- **Two networks agree on the pattern.** Over the cells FLASHMAP and WGLC correlate 0.95.
- **The season:** July holds 34 % of the strokes, June 30 %, August 22 %. October to March hold about 1 %.
- **Quiet days:** 338 of the 1,071 days from May to September have no stroke in the country. Nothing was done to check that the network was awake on each of them. The busiest day, 14 July 2021, had 77,026.
- **Years differ a lot.** Per km²: 1.62 in 2019, then 0.88, 1.53, 0.74, 1.19, 2.02 and 0.69 in 2025. In 2022 the second network has 0.42 strokes for each one here instead of the usual 0.21 to 0.34, so part of that low year is this network, not the weather. Belarus shows the same.
- **Seven years are few.** A single year's map correlates 0.39 to 0.80 with the seven-year map. Single bright cells may be single storms.
- **The scale is uncertain.** WGLC has 0.28 times as many strokes. Neither was checked against Polish data; PERUN would settle it.
- **Late 2025.** The source is short of strokes over Africa from about 21 October 2025 (countries/AO). Poland has almost no lightning then, so it does not matter here.
- **Coarse.** A source cell is about 28 by 17 km. On the map it shows as blocks. Nothing can be said about single towns, hills or rivers.
- `sample.csv` holds 1,000 strokes spread evenly through 2025, inside the country, each at its cell's centre and at the start of its UTC day.

FLASHMAP: https://zenodo.org/records/18925362 , CC BY 4.0. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://zenodo.org/records/20277101 . Finnish Meteorological Institute, CC BY 4.0, processed. Borders: Natural Earth, public domain.
