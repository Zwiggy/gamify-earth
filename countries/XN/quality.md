# Northern Cyprus: how good is the data?
Checked 2026-12-29. The source is a finished product for the whole world: one number per month and 9 km cell, from a radio network (WWLLN) that hears only the stronger strokes, scaled up by the authors for what it misses (WGLC). The method and the scripts are those Zwiggy made for the rest of the island ([countries/CY](../CY/quality.md)), and what is said there about the source holds here too.

- **Why it has its own entry.** `XN` is this project's own code, because ISO has none (`data/build_borders.py`). The border file, Natural Earth, draws it on its own. Having an entry here says nothing about who should govern a place. Cyprus's border in the file leaves the area out, so before this it was dark although the data covered it.
- **Small.** 33 cells of 0.1 degrees, made from 49 source cells of about 9 km. One storm can move a cell.
- **The numbers are too low.** On the four quarter-degree cells whose centre is inside, this data has 0.58 times the ground strokes of a second world network (FLASHMAP, from Vaisala's GLD360) in 2019-2025: 0.83 against 1.43 per km² a year. The rest of the island has the same 0.58. **Trust the pattern, not the scale.**
- **The two networks agree on the months** (correlation 0.78 over 84 months). Both have the Karpas peninsula brightest and the middle darkest. Four cells are too few to say more about the pattern.
- **Winter lightning.** October to March hold 81 % of the strokes, June to August 1.5 %. FLASHMAP has 77 % and 6 %, so this network hears too little in summer.
- **Years cannot be compared.** From 380 strokes in 2010 to 5,224 in 2023. Some of that is weather, but the network gained stations over the years, and 51 of 192 months have no stroke at all, 19 of them in 2010-2013.
- **Not cut short.** The file's size and MD5 match the ones Zenodo lists, and all 192 months are there.
- **The sample is synthetic.** `sample.csv` is 1,000 rows taken evenly through the counted strokes, each at its cell centre and the start of its month (`sample.py`). It shows the shape of the data; they are not real single strokes.

**Not checked:** against the Turkish network, whose archive is not open.

FLASHMAP: CC BY 4.0, https://zenodo.org/records/18925362 . WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 . Borders: Natural Earth, public domain.
