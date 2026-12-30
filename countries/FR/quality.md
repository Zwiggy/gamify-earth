# France: what is missing, and what could mislead

The map comes from FLASHMAP, a world grid of strokes to the ground from Vaisala's GLD360 network: every day of 2019-2025, in
cells of 0.25 degrees (about 28 km). It holds 3,665,021 strokes in 6,428 cells, 0.96 per km² a year. It is not a national
archive: France's own network, Météorage, sells its strokes (`source.json`). `check.py` gives the figures in this part, and
`regions.py` the table.

**Why this source.** The pull request drew the map from another world grid, WGLC, whose cells are finer and whose record is
longer. But Météorage publishes the number of flashes to the ground per region for 2025, and that shows which world grid has the
right shape. A flash is often several strokes, so a ratio above 1 is expected; what matters is that it is the same everywhere.

| Region, 2025 | Météorage flashes | FLASHMAP strokes per flash | WGLC strokes per flash |
|---|---|---|---|
| Occitanie | 57,195 | 2.14 | 0.83 |
| Auvergne-Rhône-Alpes | 48,281 | 2.14 | 0.66 |
| Nouvelle-Aquitaine | 42,264 | 2.04 | 0.43 |
| Provence-Alpes-Côte d'Azur | 28,557 | 2.24 | 0.99 |
| Bourgogne-Franche-Comté | 23,079 | 2.03 | 0.41 |
| Grand Est | 20,318 | 2.41 | 0.54 |
| Normandie | 11,221 | 2.54 | 0.45 |
| Corse | 8,584 | 2.50 | 1.36 |
| Centre-Val de Loire | 8,194 | 2.25 | 0.52 |
| Hauts-de-France | 6,594 | 2.00 | 0.31 |
| Île-de-France, Bretagne and Pays de la Loire | 13,215 | 2.48 | 0.61 |
| **All of metropolitan France** | 267,502 | 2.19 | 0.66 |

FLASHMAP stays between 2.0 and 2.5. WGLC runs from 0.31 in the north to 1.36 on Corsica, so its map made the Mediterranean side and
Corsica too bright and the north and west too dark. This is one year; the other years have not been checked region by region.

- **The overseas departments are in the map** (added 30 December 2026, see below). Every figure and test elsewhere on this page is for metropolitan France and Corsica.
- **Coarse.** Nothing smaller than about 28 km can be seen: no mast, no single hill.
- **Plenty of strokes.** The middle 0.25 degree cell has 3,113 strokes in seven years and the emptiest 290. The ten busiest days
  hold 12.5 % of all strokes. Maps from the odd and the even years agree fairly well (rank correlation 0.71).
- **The years differ:** 308,778 strokes in 2020 and 671,818 in 2023. No trend is claimed.
- **Season.** June has 28.0 % of the strokes, August 20.4 %, July 18.1 % and September 16.6 %.
- **Ground strokes only,** at UTC days. `sample.csv` is 1,000 of them drawn at random, each at the centre of its cell.
- **The German grid disagrees in the east.** On 119 quarter-degree cells east of 5 E and north of 46 N it ranks the places unlike
  both world grids (rank correlation -0.25 with FLASHMAP, -0.04 with WGLC). It was not used for the map.

## Overseas departments
FLASHMAP against WGLC, 2019-2025, from `overseas.py`. "Together" is the rank correlation of the 84 months: 1 means the same months are busy in both.

| | Strokes per km² a year, FLASHMAP | WGLC | Together | Busiest three months |
|---|---|---|---|---|
| Guadeloupe | 1.86 | 0.99 | 0.92 | August to October, 77 % |
| Martinique | 1.43 | 0.82 | 0.90 | August to October, 79 % |
| French Guiana | 1.46 | 0.35 | 0.88 | August to October, 47 % |
| Réunion | 0.92 | 0.10 | 0.78 | February to April, 68 % |
| Mayotte | 2.13 | 0.40 | 0.91 | February to April, 62 % |

- **Both networks see the same seasons,** but WGLC finds only a tenth of FLASHMAP's strokes on Réunion. Few stations are near, so neither count is a true total.
- **Do not compare them with the mainland:** how many strokes a network catches differs from place to place.
- **The islands are blocks.** Mayotte is 3 cells of this grid, Martinique 10, Guadeloupe 14 and Réunion 23, all from cells about 28 km wide. No difference inside an island can be read from them.
- No local network or station was used to check these figures.

![Overseas departments](overseas.png)

## The finer grid used in the test: WGLC

This part is from the pull request and describes WGLC, not the map. "The grid" and "the map" below mean the grid that
`wglc_grid.py` makes, and `fetch.py` and `grid.py` for WGLC are now `wglc.py` and `wglc_grid.py`. Where it argues for WGLC as the
map's source, the table above has overtaken it.

The map is the WGLC world grid (WWLLN), monthly cells of 5 arc-minutes, all months
2010-2025, shared onto 0.1 degree cells by `grid.py`: 6,424 cells, 2,041,894 counted
strokes, every centre-inside cell holding strokes (the quietest holds 8, the
busiest 2,745). Metropolitan France and Corsica only, stated plainly below. It is
not a national stroke archive, though France has a national network. Checked on
2026-12-30 in English and French (lightning, open data, archive, éclair, foudre,
impacts de foudre, données ouvertes, réseau de détection de la foudre):
Météorage, a subsidiary of Météo France (65 %, Vaisala holding 35 %), has operated
the French lightning detection network since 1987, with about 20 sensors locating
ground impacts over metropolitan France, an average of about 459,000 ground
impacts a year in 2000-2024 by Météo-France's own account; but it is a commercial
operator, its data are sold as subscription alerting, statistics and attestation
services, and its general terms of sale keep the intellectual property in the raw
lightning data, warnings and statistics with Météorage, for the customer's own
internal use only and confidential, so those strokes cannot be shared here.
Météo-France has made its public data free since 1 January 2024 through its API
portal and meteo.data.gouv.fr, but no lightning stroke archive was found in that
open data, because the strokes are Météorage's commercial product, not
Météo-France public data. The volunteer Blitzortung network, the other source
French lightning maps draw on, is stricter still: its data are for private and
entertainment purposes, commercial use is prohibited, and use of its raw
lightning data is allowed only to project participants or those it has explicitly
allowed, so it cannot be used here either. EUMETSAT's MTG Lightning Imager, the
GAPS clue's fallback, sits in a Data Store that needs an account and a licence to
be accepted, so it was not used. FLASHMAP ground strokes (GLD360, daily, 0.25
degrees, 2019-2025) repeat the test in a second network (`second.py`), and the
DWD monthly lightning grid (Germany's weather service, LINET, 0.05 degrees, CC
BY 4.0, covering 5-15 E, 46-56 N) reaches France's east and north as a third
network: 753 of the 6,424 grid cells, holding 9.0 % of the counted strokes, have
centres east of 5 E and north of 46 N, and the west, the south and Corsica are
outside it. WGLC is kept as the map source rather than FLASHMAP for its longer
record, 2010-2025 against 2019-2025, and whole metropolitan and Corsican
coverage, as in Slovenia, Switzerland, Croatia, Hungary, Greece and Italy;
France is not sparse or desert country where WGLC hears almost nothing — it
counts 2.04 million strokes here and no cell is empty — so the FLASHMAP-primary
redraw used for Egypt and Libya does not apply. If Météo-France or Météorage
ever publishes an archive openly, this country should be rebuilt from its own
strokes, masts and all.

- **The numbers are too low, about three fold, and unevenly.** On the 1,034
  quarter-degree cells whose centre is inside a metropolitan ring, this data has
  0.29 times FLASHMAP's ground strokes alone in 2019-2025 (yearly 0.20 to 0.37),
  below Italy (0.48) and Slovenia (0.47). WGLC counts cloud and ground strokes
  together and FLASHMAP only ground strokes, so the true scale is lower still:
  FLASHMAP's density here is 0.96 ground strokes per km² a year, close to
  Météorage's own average of about 459,000 ground impacts a year over
  metropolitan France (about 0.83 per km² a year), while WGLC's is 0.27; the DWD
  LINET grid counts 3,461,504 strokes in the 119 eastern and northern
  quarter-degree cells in 2019-2025 against FLASHMAP's 382,469 ground strokes
  and WGLC's 110,822 there, which is the size of what both world grids miss.
  Trust the pattern, not the scale: the two world networks rank the cells alike
  (rank correlation 0.92) but put their busiest quarter-degree cell in different
  places (FLASHMAP at centre 43.875 N, 4.125 E, in the Cévennes hinterland of
  the Mediterranean coast; WGLC at 42.125 N, 9.375 E, on Corsica; the busiest
  0.1 degree cell is at 42.3 N, 9.2 E, mean elevation 808 m, and the quietest at
  48.4 N, 4.8 W, mean elevation 50 m, in Brittany). The disagreement is not even
  across the country, and that is this map's main weakness: WGLC/FLASHMAP is
  0.37 south of 44.0 N, 0.26 from 44.0 to 46.5 N, 0.25 from 46.5 to 49.0 N and
  0.27 north of 49.0 N, and 0.25 west of 3.0 E, 0.28 from 3.0 to 6.0 E, 0.38
  east of 6.0 E and 0.45 on Corsica, so WGLC under-hears the north and west
  most. That gradient is in the direction that could deepen the Atlantic-coast,
  northern-plain and north-against-south quietness and flatter Corsica, the
  Mediterranean coast and the southern high ground, which is why test.md gives
  the second network's figure beside every claim and only calls a figure settled
  where FLASHMAP settles it too: the high ground's, named ranges', Atlantic
  coast's, Mediterranean coast's, Corsica's, pooled plains' and north's
  directions survive that check, while the all-year pooled coast lead (FLASHMAP
  1.06 spanning 1) and the pooled lake lead (FLASHMAP 1.22 spanning 1 on 5
  cells) do not, and are marked not settled or leaning there. The third network
  disagrees more: in the east and north the DWD grid ranks the cells unlike
  WGLC (rank correlation -0.04) and unlike FLASHMAP (-0.25), where Italy's and
  Switzerland's DWD subsets rank alike at 0.79 and 0.63, and it puts that
  subset's high ground, French Alps, Jura and pooled lakes quiet where both
  world networks put them busy, while agreeing on the Vosges. Its subset is
  small (119 quarter-degree cells, 3 of them high) and its counting changed
  over the years (countries/DE/quality.md), so it marks those east-and-north
  figures not settled across all three networks rather than overturning the
  settled directions.
- **Summer is under-weighted.** The WGLC/FLASHMAP ratio by calendar month is
  0.23 to 0.26 in June to September but 0.37 to 0.58 in October to May. The
  grid's strokes are 23.1 % in June, 20.7 % in July, 16.7 % in August, 13.2 %
  in May and 11.9 % in September, with 0.4-0.7 % in each winter month;
  FLASHMAP puts 28.0 % in June, 20.4 % in August, 18.1 % in July and 16.6 % in
  September. France is a late-spring and summer lightning country inland and an
  autumn and winter one on the Mediterranean coast and Corsica in both
  networks, but the summer figures are the least exact, and the winter ratios
  in test.md rest on far fewer strokes than the summer ones.
- **The years cannot be compared.** Counted strokes in the grid run from 29,192
  in 2011 and 39,386 in 2010 to 243,847 in 2023 and 178,030 in 2025, with a step
  up in 2014 (231,645, after 61,556 in 2013) and 2019 standing out low
  (93,870) between its neighbours. That is the WWLLN network growing and
  changing, not the weather. Ratios within the same years are used throughout;
  no year-on-year claim is made. The period halves in test.md show the southern
  leads shrinking across the network's growth — the high ground from 2.76 to
  2.04, the Pyrenees from 4.07 to 2.34, the pooled ranges from 2.07 to 1.63,
  north against south from 0.26 to 0.38 — while the Jura (1.20 to 1.76) and
  Vosges (1.13 to 1.80) leads grow, and the coast (1.25 and 1.21), Corsica
  (4.38 and 4.32), pooled lakes (1.48 and 1.38) and pooled plains (0.77 and
  0.77) hold in both halves. Where a pooled figure and the mean of yearly
  ratios differ, both are shown, because the busy years carry the pooled
  figure; here none of them flips.
- **The border is simplified, taken as drawn, and the overseas rings are not in the tests.**
  The repo outline for France is 10 rings of 61, 534, 8, 15, 15, 22, 13, 13, 9
  and 127 points, spanning 61.79 W to 55.84 E and 21.37 S to 51.10 N as drawn:
  Corsica, the mainland and Île d'Oléron, then the overseas departments —
  Mayotte, Réunion, Martinique, Guadeloupe in three rings and French Guiana.
  The test and `map.png` cover the three metropolitan rings only (61, 534 and
  8 points, spanning 4.76 W to 9.56 E and 41.38 to 51.10 N); the overseas rings
  were added to the grid later, as their own boxes, and are only compared between the two networks (above). Cells are kept whose
  centre is inside a metropolitan ring; no cell was added by hand, and none of
  the 6,424 centre-inside cells is empty, so no missing-cell border fault is
  hiding here. Edge cells along the Spanish, Italian, Swiss, German, Luxembourg
  and Belgian borders hold some strokes from outside, because a cell is about 8
  by 11 km and the outline is simplified; the Pyrenees, Alps and Jura range
  cells on those borders are the ones to watch, and the second network's range
  cells are border cells too, so a cross-border spill would appear in both.
  Nine cells inside no country outline at all are not connected to the edge of
  the box — slivers between simplified rings; `test.py` and `second.py` count
  as sea only cells inside no outline that connect to the edge of the box, so
  those slivers do not make inland cells coast cells. 302 cells have a land
  share under 0.99 in `elevation.csv` and 32 under 0.5, nearly all on the coast;
  the lake surfaces count as land, so land share says nothing about the lakes'
  water. Across the borders, Italy to the south-east is lit from this same world
  grid in the companion package (its high ground quiet at 0.76, its Western Alps
  0.42, its coast 1.29, its pooled lakes 0.98), Switzerland to the east likewise
  (high ground 0.96 and level, its Alps pooled quiet at 0.69, its Jura 0.88, its
  big lakes pooled 0.86), Germany to the north-east is lit from the DWD grid
  (high ground by itself shows nothing there, mast cells 1.05-1.06 times their
  neighbours), and Spain to the south-west is lit from FLASHMAP with a WGLC
  check (its Pyrenees peak Aneto 1.66 in FLASHMAP and 1.58 in WGLC, its six
  peaks pooled 1.31 and 1.26, Mallorca 0.98). France's busy Pyrenees continue
  Spain's, its busy Jura and lakes do not continue Switzerland's quiet ones, and
  whether its quiet Atlantic coast continues into Belgium and the United
  Kingdom, both lit from other networks, is untested from this side.
  Météorage's own climatologies put the highest ground-flash densities in the
  south-east and Corsica and the lowest in Brittany and the north-west, which
  is the shape both networks here draw at their coarser scale.
- **The counts are not whole strokes.** Every stroke the network heard counts as
  more than one after the authors' scaling-up. `fetch.py` rounds each cell and
  month to a whole number; `grid.py` shares source cells among the 0.1 degree
  cells they overlap and rounds at the end, which differs by 17 counted strokes
  against the unrounded total (2,041,877 in test.py against 2,041,894 in
  grid.csv). No cell-month in the box is anywhere near a truncation limit: the
  largest holds about 2,183 counted strokes, the 192 months from January 2010 to
  December 2025 are all present, and there are no duplicate rows in the sample.
  The sample is synthetic in the same way: 1,000 rows taken evenly through the
  2,042,235 counted strokes inside the metropolitan outline, at cell centres,
  timed at the start of their month, kind unknown, spread from April 2010 to
  December 2025. It shows the shape of the data; it is not 1,000 real strokes.
- **Position is a cell, not a strike.** Source cells are about 9 km and grid cells
  about 8 by 11 km. Nothing here can see a mast, a peak, a slope or a lake shore,
  and nothing was tested about masts, towers or the ground itself; Germany's and
  Poland's mast results show what single strokes could test here if France's were
  open, and Météorage locates ground impacts to a few hundred metres. The minimum
  feature these cells can show is a mountain range, a coastline, a large island, a
  large lake or a plain. The lake rectangles hold the foothills around the water
  (mean elevation 954 m), so a lake figure here is a lake-and-foothills figure.
  Elevation is a cell mean from sampled DEM points: the highest sampled point is
  4,748 m and the highest cell mean 2,982 m, while Mont Blanc is 4,808 m and
  falls between samples.
- **Cloud and ground are not separated.** `count_label` says "strokes in clouds
  and to the ground" and every sample row is kind unknown, because WWLLN does not
  separate them. FLASHMAP, the second network, is ground strokes only, and the DWD
  grid's LINET probably counts cloud strokes too, which is part of why its counts
  are so much larger. Météorage separates them, which is one more reason a rebuild
  from those strokes would be better if an archive is ever published openly.

Reproducibility: `fetch.py` for 2025 alone writes 648,398 rows in the box;
`grid.py` rebuilds grid.csv from the same file, `sample.py` the sample, `test.py`
every figure in test.md and `second.py` every figure from the second and third
networks. FLASHMAP's lat and lon are the south-west corners of its cells;
`second.py` reads them that way. The DWD part of `second.py` reads the monthly
LInumsum files for 2019-2025 from a folder given as its third argument and
compares them with WGLC on the same quarter-degree cells east of 5 E and north
of 46 N, the DWD grid's edge.

Licence: WGLC CC BY-SA 4.0 followed (the Zenodo record's licence field says CC BY
4.0, its text and README say CC BY-SA 4.0; the stricter one is followed, as in
countries/VE, CY, ME, GR, AM, GE, AZ, LB, IL, AL, BA, HR, RS, MK, BG, RO, HU, CH,
CZ, SK and SI). FLASHMAP CC BY 4.0 in its record and file, CC BY-SA in its README.
DWD CC BY 4.0. Elevation: Copernicus DEM GLO-90, European Space Agency, free to use
with attribution. Borders: Natural Earth, public domain.
