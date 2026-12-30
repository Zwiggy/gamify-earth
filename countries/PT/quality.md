# Portugal: what is missing, and what could mislead

Checked 2026-12-30. The map covers the outline as drawn - mainland, Madeira
and the Azores rings - from a world grid: ground strokes per day and 0.25
degree cell (FLASHMAP, from Vaisala's GLD360 network), 2019-2025, all
months. Portugal's own network (IPMA) publishes no open stroke archive, so
no national network can judge this grid cell by cell here; what can judge it
is Spain next door, where FLASHMAP fitted AEMET's ground flashes far better
than the other world grid, WGLC (countries/ES/quality.md), IPMA's published
annual totals for scale, and WGLC itself as a second network on the same
cells (`second.py`).

- **IPMA has the strokes and does not publish them.** Its network has run
  since June 2002 and now has 5 mainland detectors (Braganca, Braga, Castelo
  Branco, Santa Cruz, Olhao), 3 in Madeira and 3 in the Azores, exchanging
  data with AEMET sensors near the border, by its 2025 annual lightning
  bulletin. What is public is a map of the last 24 hours only, marked for
  information and not for official use, and annual bulletins of totals,
  densities and thunderstorm days. Searched in English and Portuguese
  (descargas eletricas atmosfericas, deteccao de DEA, rede de detetores de
  trovoadas, raios, dados abertos) on ipma.pt, in its open-data API and
  through dados.gov.pt: no archive or download of located strokes was
  found, and asking would need an email. MeteoGalicia's service, which
  reaches northern Portugal, states no licence and was not used, as in
  Spain. Blitzortung's raw data are for participants or those explicitly
  allowed, private and entertainment use, commercial use prohibited.
  EUMETSAT's MTG Lightning Imager needs a Data Store account and a licence
  accepted. If IPMA ever publishes its archive openly, this should be
  rebuilt from its own strokes, Madeira and the Azores included at real
  resolution.
- **Why FLASHMAP is the map and WGLC is the check, although Portugal is not
  desert.** WGLC's record is longer (2010-2025) and its cells finer, and in
  much of Europe it is the map source. Here it counts only 0.21 times
  FLASHMAP's ground strokes on the 148 mainland cells although it counts
  cloud and ground together (0.091 against 0.424 strokes per km2 a year),
  and its share swings with the calendar month from 0.08 in June to 0.63 in
  December and with latitude from 0.18 north of 40.5 N to 0.26 south of
  38.5 N, so it hears the summer interior worst - the same failure Spain
  measured against AEMET, where WGLC correlated 0.60 with the national
  flashes over cells against FLASHMAP's 0.83 and held a quarter of
  FLASHMAP's strokes. The two rank Portugal's cells alike at 0.73 and put
  their busiest cell in different places (FLASHMAP the Estrela foothills,
  0.913 per km2 a year; WGLC the eastern Algarve, 0.264). Every claim in
  test.md is therefore marked settled, leaning or not settled against WGLC,
  and the all-year coast, north and high-ground sizes, where the networks
  disagree, are not settled. The DWD monthly grid used as a third network
  in France and Switzerland covers 5-15 E, 46-56 N and does not reach
  Portugal, so there is no third network to break the tie.
- **The scale cannot be pinned down, and IPMA's totals bound it.** IPMA's
  2025 bulletin counts 22,294 cloud-to-ground discharges on the mainland in
  2025, a density of 0.25 per km2, with 5 November the busiest day at 6,122;
  FLASHMAP counts 45,159 ground strokes in the mainland cells in 2025 and
  18,307 on 5 November, its busiest day of the seven years, and 0.424 per
  km2 a year over 2019-2025. The same busiest day in both is a real check
  on the pattern; the factor of two in the year and three on the day is
  strokes against discharges and a worldwide network against a national
  one, and neither count is called the truth here. WGLC's 0.091 per km2 a
  year, cloud and ground together, sits well under IPMA's ground-only
  density, which is part of why it is not the map.
- **September, June and November dominate, and the networks split them
  differently.** FLASHMAP puts 25.8 % of mainland strokes in September,
  20.6 % in June and 14.3 % in November, with February at 0.3 %; WGLC puts
  19.1 % in September, 23.6 % in November and only 7.3 % in June. All months
  are in the grid, and seasonal claims are made only where both networks
  agree on the direction.
- **The years cannot be compared.** Counted mainland strokes by year:
  29,584 in 2019, 22,596 in 2020, 60,910 in 2021, 20,695 in 2022, 38,778 in
  2023, 43,430 in 2024 and 45,159 in 2025. Part of that is weather and part
  is a worldwide network finding more, as Spain found; the ten busiest days
  hold 31.6 % of the seven years and 1,929 of 2,557 days have no stroke in
  the mainland cells at all. Single bright blocks may be single storms, and
  test.md resamples whole storm days, years and months rather than treating
  strokes as independent.
- **The islands are in the grid and barely in the test.** The outline as
  drawn is 9 rings: mainland, Madeira and seven Azores rings, with no ring
  for Porto Santo, Graciosa or Corvo. At tenth-degree size Madeira has 6
  grid cells and the Azores 24, holding 1,459 and 3,559 counted strokes
  shared out from quarter-degree cells that are mostly sea; no
  quarter-degree cell centre falls inside any island ring, so the test's
  148 cells are mainland only and island densities (0.79 and 0.52 of the
  mainland grid density) are descriptive, not settled ratios. On the map
  the islands are the small bright specks in the Atlantic; the mainland
  detail is at the right-hand edge because the frame holds the whole
  outline as drawn, as Spain's holds the Canaries.
- **Coarse, and heights are cell means.** A source cell is about 28 by 21 to
  22 km; shared out on the 0.1 degree grid the map shows blocks of two or
  three cells, and the black patch in the south-western Alentejo is below
  the map's colour scale, not empty - no mainland quarter-degree cell is
  empty, the quietest holding 0.152 strokes per km2 a year. Mean cell
  height tops out in the 600-1000 m band (the Estrela cells average 708 m
  under a 1,993 m summit), 145 of 148 test cells have a height, and the
  pre-picked Lousa/Acor, Sao Mamede and Monchique boxes hold no cell at
  their thresholds. Nothing here can see a mast, a peak or a town, and the
  AGENTS.md mast check cannot be run on cells this coarse.
- **Forensics: no truncation, no copied-looking day, UTC days.** All 2,557
  days of 2019-2025 are present; counts are whole and non-negative, the
  largest cell-day in the box is 2,107 strokes, nowhere near a 65,535-style
  cap, and the 21 duplicated non-empty days in the mainland cells carry at
  most 4 strokes each, which is what quiet winter days look like, not a
  copied file. Odd years against even years rank the cells alike at only
  0.28, so single-cell brightness is mostly storm luck and only the wide
  pattern repeats. Days are UTC days; no time-of-day claim is made, and a
  storm crossing midnight UTC is split between two days in the storm-day
  resampling. WGLC's side is clean too: 192 months, no negative densities,
  no cell-month anywhere near a cap.
- **The border is simplified, taken as drawn.** Cells are kept whose centre
  is inside a PT ring; no cell was added by hand, and the Spain, Morocco and
  Algeria outlines are used exactly as drawn for the sea test, so no inland
  sliver between simplified rings is counted as sea (all 3,669 cells inside
  no outline are connected to the box edge). Edge cells along the Spanish
  border and the coast hold some strokes from outside, because a cell is
  about 28 km across; the eastern-interior and coast groups are read with
  that in mind. If the border file changes, `grid.py` will pick the cells
  up by itself.
- **The counts are whole ground strokes, shared out.** `grid.py` shares each
  quarter-degree count among the 0.1 degree cells it overlaps and rounds at
  the end, which is why grid.csv holds 266,292 strokes in 956 cells against
  261,152 in the 148 mainland quarter-degree cells - the difference is the
  island cells and border cells shared with sea and neighbours, not
  invented strokes. The sample is 1,000 of the 261,152 counted mainland
  strokes drawn at random, at cell centres, timed at the start of their UTC
  day, kind ground; it shows the shape of the data, it is not 1,000 located
  strokes. WGLC's counts are scaled-up densities turned back into counted
  strokes in `second.py`, cloud and ground together, never mixed into the
  map. Elevation is averaged over the sampled DEM points above 0 m in each
  0.1 degree cell; no grid cell has land share 0, 12 have land share under
  0.5 and 107 under 0.99, on the coast and island edges, and the highest
  sampled DEM point in the grid is 2,240 m, on Madeira.
- **Ground only, in the map.** `count_label` says "strokes to the ground"
  and every sample row is kind ground, because FLASHMAP holds ground
  strokes only. Cloud strokes are missing from the map entirely; WGLC
  counts cloud and ground together and still hears far fewer, which is the
  scale warning above.

Reproducibility: the FLASHMAP file holds all 2,557 days of 2019-2025;
`fetch.py` for 2025 alone writes 589,897 rows in the box, neighbours and
sea included. `grid.py` rebuilds grid.csv from the same file (956 cells,
266,292 strokes), `sample.py` the sample (1,000 of 261,152), `test.py` every
FLASHMAP figure in test.md and `second.py` every WGLC figure and the
comparison table. FLASHMAP's lat and lon are the south-west corners of its
cells; `fetch.py` reads them that way, and reading them as centres would
move the map half a cell.

- **Regional-totals check.** (2026-12-30, Portuguese: numero de descargas eletricas por distrito, boletim DEA): IPMA does publish totals by district, so both world grids were compared with them before keeping the map source, as France was checked against Meteorage. IPMA's 2022 bulletin lists the ten districts with most cloud-to-ground discharges (75 % of the mainland total of 19,102). Assigning each mainland quarter-degree cell to its nearest district capital (an approximation, stated as such; districts are not circles) and counting 2022 strokes in those cells: FLASHMAP holds 0.73 to 1.72 strokes per IPMA discharge across the ten districts (Braganca 0.73, Beja 0.86, Guarda 0.97, Vila Real 0.97, Evora 1.10, Viseu 1.11, Santarem 1.30, Castelo Branco 1.41, Faro 1.55, Portalegre 1.72), while WGLC, cloud and ground together, holds only 0.12 to 0.50 (Guarda 0.12, Braganca 0.14, Beja 0.15, Vila Real 0.20, Viseu 0.23, Faro 0.28, Evora 0.34, Castelo Branco and Santarem 0.37, Portalegre 0.50). FLASHMAP is nearer level and more even across districts; WGLC hears the north and interior worst. The map source therefore stays FLASHMAP, now judged against IPMA's own district totals as well as Spain's AEMET check, and WGLC stays the second network. Bulletin: https://www.ipma.pt/pt/media/noticias/documentos/2023/Boletim_anual_DEA_2022_julho2023.pdf (totals quoted for this check only).**

Licence: FLASHMAP CC BY 4.0 in the Zenodo record and the file, CC BY-SA
badge in its README; the stricter share-alike reading is followed for
anything made from this data, as in Spain, Egypt, Libya, Tunisia, Algeria
and Morocco. WGLC CC BY-SA 4.0 followed (record field CC BY, text and
README CC BY-SA). Elevation: Copernicus DEM GLO-90, European Space Agency,
free to use with attribution. Borders: Natural Earth, public domain. IPMA
bulletin totals are quoted for the scale check only.
