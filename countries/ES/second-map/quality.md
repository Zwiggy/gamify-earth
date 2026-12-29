# Spain, a second map: how good is the data?
By amsalejandro27, from [pull request #15](https://github.com/esaruoho/gamify-earth/pull/15). The map on the site comes from [another grid](../quality.md), which fits Spain's own network better in Andalusia. This one is kept because it covers other years and another network.

Checked 2026-12-28.

- **It is a climatology grid, not strokes.** The WGLC file gives mean stroke
  density (strokes per km² per day) for each calendar month on 5 arc-minute
  cells, from WWLLN stroke counts corrected for detection efficiency. The
  map sums May to October, area-weighted onto 0.1 degree cells. October is
  included because Mediterranean autumn storms are a large share in Spain;
  May to October is about 81 % of this source's annual total inside Spain.
- **Counts are far too low, on purpose of the correction.** The correction
  is for *relative* detection efficiency across places and years, not the
  network's absolute efficiency. Inside Spain this source gives about
  102,000 strokes a year and a peak cell of about 1.3 strokes per km² in
  the May-October season. AEMET's own climatology counted 13,330,231
  cloud-to-ground discharges in the Peninsula, Balearics and nearby waters
  in 2003-2012 (about 1.33 million a year) with a peak density of
  6.1 per km² a year in the Maestrazgo. So read this map as a pattern, not
  as Spain's stroke count: it is roughly an order of magnitude under a
  national network. WWLLN also favours strong strokes, and cloud and
  ground strokes are not separated.
- **The pattern still looks like Spain.** Brightest in the north-east
  (Pyrenees and Girona), bright in the Maestrazgo and the east, the
  Balearics lit, the south-west and Galicia dark, and the Canaries almost
  black. No straight edges, empty stripes or sensor circles. That agrees
  in broad shape with AEMET's published density maps.
- **The season is shifted compared with AEMET.** In this source June is the
  biggest month inside Spain (about 20 % of the year) and September about
  15 %. AEMET's 2007-2016 climatology for the Peninsula and Balearics puts
  September first (23.9 %) and June at 11.7 %. Autumn Mediterranean strokes
  are probably weaker, or detected less efficiently by WWLLN, so the
  May-October window and the monthly weights should not be read as exact.
- **Positions are cell-sized.** WWLLN locations over Spain were measured at
  about 2-3 km accuracy against AEMET in 2012, with detection efficiency
  around 29-38 % depending on the subset, higher for high-energy strokes.
  The 5 arc-minute cells (about 9 km) and the 0.1 degree grid are coarser
  than that, so nothing smaller than a cell can be seen.
- **The file's dates disagree with its record.** The Zenodo record
  (v2026.0.0) says the data cover 2010-2025, the NetCDF title says
  "monthly climatology (2020-2022)", and its `climatology_bounds` run from
  2010 to 2021. This contribution trusts the bounds: 12 years, which is
  also the `years_in_grid` scaling. If the bounds are wrong, the density
  pattern is unchanged and only the total stroke scaling moves.
  **Answered in review:** the record is right. The same authors' monthly series
  for May to October 2010-2025 gives this map exactly (total ratio 1.000,
  correlation 1.0000); 2010-2021 gives 0.839 and 0.967, and 2020-2022 gives
  0.944 and 0.897. So the average is over 16 years. The density map is right as
  it stands. The counts in `grid.csv` were scaled by 12 years, so divide them by
  12, not 16, to get strokes a year.
- **Why not the national network?** AEMET OpenData lists only the latest
  standard-period lightning map image, behind a free API key, and AEMET's
  public lightning map keeps the last 24 hours. Meteocat's XDDE API covers
  Catalonia behind a token, and MeteoGalicia's open JSON covers Galicia for
  up to 7 days. No open national stroke archive was found on 2026-12-28.
  EUMETSAT's MTG Lightning Imager flashes are CC BY 4.0 point data over
  Europe and would be better, but the Data Store needs an account, which
  was not created for this contribution.
- **Not possible with this data:** individual storms, exact strike points,
  polarity, peak current, or a fair year-to-year comparison. It is a mean
  pattern over many seasons, with a detection bias toward strong strokes.
