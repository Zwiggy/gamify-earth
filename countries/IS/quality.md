# Iceland: what is missing, and what could mislead

The map is a world grid, not single strokes: FLASHMAP ground strokes per day
on 0.25 degree cells, all months 2019-2025, lat/lon read as south-west cell
corners, shared among the 0.1 degree cells they overlap (`grid.py`). Grid:
1,009 tenth-degree cells with strokes and 2,662 counted strokes, of 1,944
centre-inside cells; the test runs on the native quarter-degree cells, 312
land cells holding 2,817 counted strokes, 92 of them empty and 208 holding
under 10 strokes in seven years. This is sparse, high-latitude lightning
country, and the map should be read that way: a handful of storm days carry
it, and most cells are quiet because almost nothing was counted there, not
because lightning is known to avoid them.

Checked on 2026-12-30 in English and Icelandic (lightning, lightning
archive, open data, eldingar, eldingamaelingar, thrumuvedur, gagnasafn,
opin gogn, nidurhal): the national service, IMO (Vedurstofa Islands), does
not publish an open archive of located strokes. IMO has had continuous
access to the UK Met Office ATDnet locations since 1998 through cooperation
over the ATDnet outstation at Keflavik airport, installed in July 2002, and
WWLLN has had a station at IMO in Reykjavik since 2013, but what IMO
publishes is information on measured lightning for the past days as hourly
map pictures of the last 7 days, with no stroke download and no licence
stated for redistributing the ATDnet locations, which are the UK Met
Office's data; its api.vedur.is catalogue (cap, dispersion, gis, epos,
glaciers, quakes, weather, volcanoes) holds no lightning group, and asking
would need an email. The Met Eireann ATDnet export used for Ireland and the
west of the United Kingdom covers about 51-56 N and 11-5 W and does not
reach Iceland at 63-67 N, and the DWD monthly lightning grid used further
east covers 5-15 E, 46-56 N and does not reach Iceland either, so there is
no third network here. The volunteer Blitzortung network is stricter: its
data are for private and entertainment purposes, commercial use is
prohibited, and use of its raw lightning data is allowed only to project
participants or those it has explicitly allowed. EUMETSAT's MTG Lightning
Imager, the GAPS clue's fallback, does cover Iceland at the edge of its
field of view - its four cameras cover about 84 % of the Earth disc to
about 80 N, and a 2026 performance assessment reports its parallax
correction working poorly over Iceland, where a geostationary view at
63-67 N and 13-25 W is very oblique - but it sits in a Data Store that
needs an account and a licence to be accepted, so it was not used. WGLC
(WWLLN, monthly, 5 arc-minutes) repeats the test in a second network on the
same cells and years and on its longer 2010-2025 record (`second.py`). If
IMO or ATDnet strokes for Iceland are ever published openly, this should be
rebuilt from them: ATDnet has the longer, finer record and the volcano
lightning.

- **Sparse is the main fact.** 2,817 counted strokes in 312 land cells in
  seven years is 0.004 strokes per km2 a year. 2,419 of 2,557 days hold no
  counted stroke in the land cells at all; the ten busiest days hold
  61.4 % of the seven years (30 July 2019, 360; 16 July 2025, 351, the
  north-west thunderstorm IMO reported that day; 2 August 2025, 214;
  10 July 2023, 194; 30 March 2025, 141; 5 February 2025, 140). Counted
  strokes by year run from 82 in 2022 and 88 in 2020 to 1,289 in 2025.
  That is storm luck, not a trend, and it is why every ratio in test.md
  carries storm-day, year and month resampled ranges, pooled and
  mean-of-yearly figures side by side, and a power framing: several pooled
  figures (south against north 4.83 pooled, 21.49 mean of yearly ratios,
  with two years undefined because the north counted nothing) say the
  direction is settled and the size is not. April holds 0.0 % of the
  counted strokes and October 0.3 %; ratios in those seasons can be 0 or
  undefined and are printed as such, not smoothed.
- **The scale cannot be pinned down, and is probably low.** WGLC counts
  0.47 times FLASHMAP's ground strokes on these cells in 2019-2025
  although it counts cloud and ground together and is scaled up by its
  authors for the strokes WWLLN misses, by year 0.35 to 0.88, by calendar
  month 0.00 in April and October to 0.79 in February, and by place 0.26
  of FLASHMAP in the east against 0.55 in the west, so a WGLC-primary map
  would have been the sparser one and its east and summer figures run
  small. The two rank the 312 cells alike at 0.79 and put their busiest
  cell in the same place (65.375 N, 21.625 W; 83 counted strokes here, 47
  in WGLC), so the pattern is corroborated and the scale is not. Against a
  national count: on 5 February 2025 IMO's ATDnet access measured 921
  lightning in an afternoon, 683 of them inside the Iceland frame
  (63-67 N, 13-25 W), the third-largest thunderstorm in Iceland since 1998
  outside the 2011 Grimsvotn eruption and by far the largest winter one;
  FLASHMAP counts 140 ground strokes in the land cells that day. Ground
  strokes against all lightning, a worldwide network against ATDnet with a
  Keflavik station, and a land mask against a frame explain a factor of
  several. Trust a pattern where the second network backs it, not the
  counted total.
- **Eruption lightning is in the longer record, not in the map years.**
  None of Eyjafjallajokull, Katla, Hekla or Grimsvotn erupted in
  2019-2025, so their boxes in test.md test ordinary geography; Reykjanes
  erupted repeatedly in 2021-2025 and its box shows no counted excess
  beyond the south-west's ordinary figure at this cell size, which says
  only that those basaltic fissure eruptions added no counted ground
  strokes here, not that they made no lightning. WGLC's longer 2010-2025
  record contains the May 2011 Grimsvotn eruption: its busiest year-month
  in the land, volcano and glacier cells alike is May 2011, with 458 of
  its counted strokes in the Grimsvotn box, and ATDnet counted over
  16,000 strokes during that eruption. That one month reverses the longer
  record's high-ground, highlands and glacier figures, so they are shown
  with their busiest year-months and never averaged into a climate claim.
  The 2010 Eyjafjallajokull eruption, by contrast, barely registers in
  WGLC's 2010 total of 16 counted strokes in these cells: the early WWLLN
  record here is very thin, and 2012 holds 14, so the longer record's
  early years cannot be compared with its later ones either.
- **The border is taken as drawn, and it is one ring.** The repo outline is
  1 ring of 453 points spanning 24.48 to 13.56 W and 63.41 to 66.53 N.
  Small offshore islands inside no ring as drawn hold no cell, and no cell
  was added by hand. Of the 1,945 centre-inside tenth-degree cells in
  `elevation.csv`, 330 have a land share under 0.99 and 23 under 0.5,
  nearly all on the coast, and 1 has land share 0; a quarter-degree cell
  is about 28 by 12 km, so coast cells hold the shore's and the near sea's
  strokes together and the paired land-sea swap in test.md is the control
  that does not depend on the outline. Two cells inside no country outline
  are not connected to the edge of the box - slivers between simplified
  rings; `test.py` and `second.py` count as sea only cells inside no
  outline (Iceland, Greenland, Faroe Islands) that connect to the edge of
  the box, so those slivers do not make inland cells coast cells.
  Elevation covers all centre-inside tenth-degree cells, not only the
  1,009 grid cells with strokes, because in a country this sparse height
  taken only from busy cells would bias every height group; 308 of the
  312 quarter-degree land cells have a height from at least three such
  cells. Across the water, Ireland is lit from ATDnet strokes (winter coast
  and high ground busy, 2.40 times FLASHMAP's ground count), the United
  Kingdom from FLASHMAP with little lightning in its north, Norway from
  single strokes with masts standing out, and Portugal and France show the
  Atlantic seasonal reversal - winter coast, summer interior - that
  Iceland's coast figure follows, with Iceland's winter lightning sitting
  in the south instead of on a whole coast.
- **Resolution honesty.** A 0.25 degree cell cannot see a mast, a crater, a
  town or a single glacier tongue; the minimum feature it can show is a
  coast, a highland or an ice cap tens of kilometres wide. The volcano
  boxes hold 3 to 6 cells each and the glacier boxes 7 to 19, so their
  figures are about those places at that size, with cell-mean heights
  (the highest quarter-degree mean is about 1,761 m in the northern
  Vatnajokull cells; the highest sampled DEM point is 1,997 m and
  Hvannadalshnukur at 2,110 m falls between samples). There is no mast
  test, and no claim about one.
- **Forensics are clean but thin.** No negative or non-integer daily
  counts, largest cell-day in the box 369, 9 duplicated non-empty days in
  the land cells with at most 2 strokes on any of them, and no sign of a
  truncation cap; WGLC has 192 months, no negative densities and no
  cell-month anywhere near a cap. Odd years against even years rank the
  cells alike only at 0.31, which in a country where two storm days hold a
  quarter of the record is what sparse means, not a fault found. Quiet
  weeks are mostly really quiet - thunderstorms are rare in Iceland and a
  large one is about a hundred lightning by the University of Iceland's
  account, against ten thousand on a continent - but detection efficiency
  at 63-67 N in either worldwide network cannot be verified from these
  grids alone, and the east, furthest from every sensor either network
  has nearby, is where WGLC hears least of FLASHMAP.

Reproducibility: `fetch.py` for 2025-01-01 to 2026-01-01 writes 3,159 rows
in the box around Iceland from the FLASHMAP file it keeps; `grid.py` writes
grid.csv (1,009 cells, 2,662 strokes) and `sample.py` a 1,000-row sample of
the 2,817 counted land strokes; `test.py` prints every figure in test.md
and `second.py` every figure from the second network and its longer record.
FLASHMAP's lat and lon are the south-west corners of its cells; both scripts
read them that way.

- **Regional-totals check.** (2026-12-30, Icelandic and English: fjoldi eldinga eftir svaedum, arsskyrsla eldingar, IMO lightning strokes per region): IMO publishes no lightning totals by region for any recent year; what exists is old annual lightning reports (2002-2003), eruption lightning counts, and a national figure of roughly 250-600 strokes a year, mostly Snæfellsnes to Hornafjörður. With no regional totals to judge the two world grids, the map source stays FLASHMAP for the sparse, high-latitude reason above, and WGLC stays the second network.

Licence: FLASHMAP CC BY 4.0 in the record and file, CC BY-SA badge in its
README, stricter share-alike reading followed as in countries/ES, EG, LY,
TN, DZ, MA, EH and PT. WGLC CC BY-SA 4.0 followed (the Zenodo record's
licence field says CC BY 4.0, its text and README say CC BY-SA 4.0; the
stricter one is followed); nothing from it is in the map. Elevation:
Copernicus DEM GLO-90, European Space Agency, free to use with attribution.
Borders: Natural Earth, public domain. IMO and ATDnet figures are quoted
for the scale check only; nothing from IMO or ATDnet is in the map.
