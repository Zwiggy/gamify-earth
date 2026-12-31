# Ghana: what is missing, and what could mislead

Checked 2026-12-31. The map covers the whole country, from the coast to the northern savanna, from a world grid:
ground strokes per day and 0.25 degree cell (FLASHMAP, from Vaisala's GLD360 network), 2019-2025. No open Ghanaian
lightning data could be found to judge it against (see `source.json`): Ghana had no ground-based lightning
observing instrumentation when EW4Energy began in 2025 to deploy its first sensors, GMet data are request-based,
and no GMet lightning totals by region, for any year, were found, so - unlike France and Portugal - there are no
national regional totals to compare the two world grids with before choosing. The map source is therefore
FLASHMAP rather than WGLC, not for the sparse-desert reason that redrew Egypt and Libya, since Ghana is dense
everywhere, but because WGLC counts 0.19 times FLASHMAP's ground strokes alone although it counts cloud and ground
together and is scaled up by its authors for the strokes WWLLN misses, and neighbours Burkina Faso, Nigeria and
Benin are all FLASHMAP-primary from the same file. WGLC's share is even here - 0.20 in the south, 0.19 in the
centre and north, 0.20 in the west, 0.19 in the east - so unlike Burkina Faso it does not draw the north-south
step steeper for network reasons; where the two disagree is named in `test.md`. `test.py` and `second.py` do the
checking below.

- **Nothing is missing from the file.** All 2,557 days from 2019-01-01 to 2025-12-31 are there. The counts are
  whole numbers, none is negative, the largest cell-day in the box is 4,615 strokes, and no land cell is empty
  over the seven years - the quietest cell, on the Accra plains at centre 5.625 N, 0.125 W, still has 2.273
  strokes per km2 a year. There is no sign of a cap or truncation: no cell-month in WGLC is at 65,535 or above
  (largest 303, largest density 0.1197), and FLASHMAP's daily counts show no ceiling either. Three non-empty days
  in the Ghana cells repeat an earlier day exactly, the busiest holding 3,382 strokes: that is FLASHMAP's one
  copied day, 2 October 2022 repeating 1 October worldwide (noted in AGENTS.md; at most 0.24 % of any country's
  strokes, and here 3,382 strokes, about 0.035 % of the seven years, identical in Ghana's cells), plus dry-season
  coincidences. It is not a repeated download of ours, and one copied October day cannot move a seven-year
  regional pattern.
- **Quiet days are the seasons, not holes.** On 317 of 2,557 days there was no ground stroke anywhere in Ghana.
  December to February together hold only about 4.4 % of the strokes and July-August 11.6 %, while May alone holds
  19.2 %. The busiest day had 76,617 strokes (7 May 2019) and the ten busiest days hold 5.1 % of the seven years,
  so no single storm makes the map. Days are UTC days, which are Ghana's clock days (it keeps UTC all year).
- **The amount:** 9,695,257 counted ground strokes in seven years on 312 quarter-degree land cells (238,705 km2),
  5.802 per km2 a year. The middle cell has 30,329 strokes in seven years. The busiest cell (centre 5.375 N,
  2.125 W, the south-west forest and coast country inland from Axim, mean elevation 70 m) has 11.077 per km2 a
  year; the quietest (5.625 N, 0.125 W, Accra plains) 2.273. By latitude band the density is 6.023 at 5-6 N,
  5.173 at 6-7 N, 5.316 at 7-8 N, 6.241 at 8-9 N, 6.173 at 9-10 N and 6.217 at 10-11 N - a busy coast and north
  with a quieter centre, not a simple south-to-north step. By longitude 25.0 % of strokes fall from 3.0 to 2.0 W,
  29.4 % from 2.0 to 1.0 W, 29.4 % from 1.0 W to 0.0 and 15.1 % east of 0.0.
- **Years differ, and the networks disagree about which are busy.** Strokes by year: 1,911,663 in 2019, 1,214,496
  in 2020, 1,604,875, 1,160,982, 1,449,941, 1,160,002 and 1,193,298 in 2025. WGLC's share of FLASHMAP by year is
  0.12, 0.20, 0.19, 0.28, 0.21, 0.16, 0.23 - lowest in 2019, FLASHMAP's busiest year, and highest in 2022. Which
  network has the year-to-year swing right cannot be told from here; the north, centre, east and high-ground
  readings hold in both period halves (2019-2022 and 2023-2025), and the annual south balance is level in both
  halves (1.02 and 1.01), so no reading rests on one year.
- **The second world grid sees the same map, at about a fifth of the scale.** WGLC has 1.119 strokes per km2 a
  year against 5.802 here on the same cells and years, and 0.982 on its longer 2010-2025 record. The two rank the
  312 cells alike (rank correlation 0.92) and put their busiest cells side by side in the south-west. Every
  settled comparison in `test.md` has the same sign in WGLC on the same years and on the longer record; the
  annual south lead, the south-west forest, the coast border strip against the interior and west against east are
  the named disagreements, marked not settled there. By calendar month WGLC's share is lowest at the May-July peak
  (0.14-0.18) and higher in the dry months (0.30-0.40 in December-February), where both grids have few strokes.
  Both grids are busiest in May (19.2 % of the year here, 18.4 % in WGLC) and dip in July-August.
- **The end of 2025 shows nothing here.** The source appears to be short of strokes over Africa from about
  21 October 2025. Ghana's second rains run September-November (October 11.0 % of the year, November 3.8 %) and
  December is 1.4 %, so a late-2025 shortfall could touch the second-rains tail; 2025 as a whole (1,193,298
  strokes) sits inside the other years' range and WGLC's 2025 share (0.23) is unremarkable, so no shortfall can be
  seen in these cells, and the seasonal reversal rests on December-February against July-August, not on late 2025.
- **Coarse, and the relief is modest.** A source cell is about 28 km each way. Shared out on this project's grid
  the map shows blocks of two or three cells; `grid.py` keeps the 0.1 degree cells whose centre is in the country
  (1,957 cells, 9,755,556 strokes, a little different from the 9,695,257 on whole quarter-degree cells, because
  coastal and border quarter-degree cells share strokes into tenth-degree cells inside Ghana). Nothing can be
  said about single towns, hills, masts or lake shores - Lake Volta is long and narrow against a 28 km cell, so
  the lake test is about its country. Elevation (Copernicus DEM GLO-90, ESA) covers all 1,957 grid cells; 309 of
  the 312 quarter-degree cells have a mean height from at least three tenth-degree cells. The highest sampled
  point is 853 m, near Afadjato's 885 m; the mean cell elevation is 178 m and only 24 cells average at least
  300 m, so the eastern highlands at that threshold are a single cell and are marked not settled in `test.md`.
- **The border as drawn.** One ring of 213 points, 4.76 to 11.17 N, 3.24 W to 1.19 E, taken exactly as drawn, no
  cell added by hand, and no cell is shared with a neighbour's outline in the same file. Burkina Faso to the north
  is lit from the same FLASHMAP file and its southern bands continue Ghana's north (see `test.md`); Cote d'Ivoire
  to the west and Togo to the east are still dark on main, so those edges cannot be checked against a lit
  neighbour yet, though both read in kind from the same file (5.052 and 6.577 per km2 a year). The straight edges
  of the map in the north-east and east are Ghana's real straight borders.
- **Seven years.** One day can hold 76,617 strokes, but no cell is empty and the odd-years against even-years
  rank correlation over the 312 cells is 0.80 - the pattern repeats, cell by cell as well as region by region.
- **No positions, no times of day, no currents** are used. The file also holds mean peak currents per cell, not
  used here. `sample.csv` holds 1,000 strokes drawn at random from 2019-2025 among cells whose centre is inside
  Ghana, each at its cell centre at the start of its UTC day. `fetch.py` was rerun for 2025-05-01 to 2025-05-08 and wrote 78,138 rows for its box, which is a rectangle around Ghana holding neighbours and sea as well.

**Not checked:** how many strokes either network misses, which network has the year-to-year swing right, and the
grid against any Ghanaian data. No open Ghanaian lightning data was found (see `source.json`). If a GMet or
EW4Energy archive is ever published openly, this should be rebuilt from its own strokes.

FLASHMAP: Vrije Universiteit Amsterdam and University of East Anglia, CC BY 4.0 in the record and file, CC BY-SA
badge in its README, stricter share-alike reading followed, https://zenodo.org/records/18925362 . WGLC: Kaplan
and Lau, CC BY-SA 4.0 followed, https://zenodo.org/records/20277101 . Elevation: Copernicus DEM GLO-90, ESA.
Borders: Natural Earth, public domain.
