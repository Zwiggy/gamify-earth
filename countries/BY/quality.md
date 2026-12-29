# Belarus: how good is the data?
Checked 2026-12-29. The map is a world grid: ground strokes per day and cell of 0.25 degree (FLASHMAP, from Vaisala's GLD360 network), 2019-2025. No open Belarusian data was found to judge it against. It is compared with itself, with a second world grid (WGLC, from the WWLLN network) and with Finland's network. `check.py` does all of it.

**Why not Finland's data?** Finland's open service locates single strokes over Belarus and the first plan was to draw the map from it. But it hears less with distance. For one ground stroke in FLASHMAP, May to September 2019-2025:

| Part of the country | Cells | WGLC | Finland (FMI) |
|---|---|---|---|
| North-west | 62 | 0.27 | 0.91 |
| North-east | 92 | 0.33 | 0.62 |
| Middle west | 86 | 0.22 | 0.56 |
| Middle east | 81 | 0.27 | 0.28 |
| South-west | 70 | 0.22 | 0.31 |
| South-east | 65 | 0.25 | 0.12 |

The two world networks keep nearly the same proportion everywhere. Finland's falls to about an eighth from one corner to the other. A map from it would show the south-east dark, where the two others show it bright: over the cells it does not even agree with FLASHMAP on the pattern (correlation -0.19, against 0.81 for WGLC).

- **Nothing is missing from the file.** 2,187,188,969 bytes, and the MD5 sum matches the one Zenodo lists. All 2,557 days are there. The counts are whole numbers, none negative, and no cell in the country is empty.
- **The amount:** 1,737,502 ground strokes in seven years on 456 quarter-degree cells, 1.19 per km² per year. One cell in twenty has under 0.73, one in twenty over 1.91.
- **The brightest part is the far south,** the Pripyat lowland around 51.9 N, 27.9 to 28.6 E, at 2.5 to 2.7 per km² per year.
- **The season is short.** June, July and August hold 91 % of the strokes, October to March almost none.
- **Quiet days:** 419 of the 1,071 days from May to September have no stroke in the country. Nothing was done to check that the network was awake on each of them. The busiest day, 13 August 2019, had 38,989.
- **Years differ a lot.** Per km²: 1.71 in 2019, then 1.42, 1.03, 0.38, 1.06, 1.60 and 1.09 in 2025. In 2022 the second network has 0.57 strokes for each one here instead of the usual 0.16 to 0.34, so part of that low year is this network, not the weather.
- **Seven years are few.** A single year's map agrees only loosely with the seven-year map (correlation 0.32 to 0.72). Single bright cells may be single storms.
- **The scale is uncertain.** WGLC has about a quarter as many strokes. FLASHMAP is probably nearer the truth, but it was not checked against anything Belarusian.
- **Late 2025.** The source is short of strokes over Africa from about 21 October 2025 (countries/AO). Belarus has almost no lightning then, so it does not matter here.
- **Coarse.** A source cell is about 28 by 17 km. On the map it shows as blocks. Nothing can be said about single towns, hills or rivers.
- `sample.csv` holds 1,000 strokes spread evenly through 2025, inside the country, each at its cell's centre and at the start of its UTC day.

FLASHMAP: https://zenodo.org/records/18925362 , CC BY 4.0. WGLC: Kaplan and Lau, CC BY-SA 4.0, https://zenodo.org/records/20277101 . Finnish Meteorological Institute, CC BY 4.0, processed. Borders: Natural Earth, public domain.
