# Ghana: does lightning prefer the wet south-west forest over the northern savanna, the eastern highlands, or Lake Volta?

Map source, regional totals: The GAPS clue says EUMETSAT's MTG Lightning Imager satellite covers Africa, its Data Store needs an account and the licence has to be checked, and a national ground network, if there is one, is better. Checked on 2026-12-31 in English (lightning, lightning detection network, open data, Ghana Meteorological Agency data archive, lightning by region) and with Twi anyinam (lightning) and aprannaa (thunder), Ewe dzikedzo (lightning) and dzidegbe (thunder), and Ga nyonmokplemo (lightning) and nyonmoshimo (thunder) terms tried as well, for the Ghana Meteorological Agency (GMet, meteo.gov.gh): Ghana had no ground-based lightning observing instrumentation when the EW4Energy project (University of Leeds, KNUST, University of Cape Coast, GMet and UK Centre for Ecology and Hydrology) began in 2025 to deploy the country's first ground-based lightning sensors, and no open stroke archive, download or licence from GMet was found; GMet data are request-based and charged for, and asking would need an email. The published Ghana lightning climatology (Kyei-Manuh and others, PLOS Climate 2025) uses TRMM satellite lightning and thunderstorm days from four GMet stations (Accra, Axim, Kumasi, Bole, 1988-2006, by request), not a national stroke archive. Regional-totals check before choosing the map source (lightning by region, annual totals by region, even one year): no GMet lightning totals by region, for any year, were found, so there are no national regional totals to judge the two world grids against, unlike France and Portugal. The MTG fallback needs an account and terms, so the map comes from a world grid: FLASHMAP (GLD360 ground strokes, daily, 0.25 degrees, 2019-2025, lat/lon read as south-west cell corners), kept as the map source rather than WGLC although WGLC's cells are finer and its record longer - not for the sparse-desert reason that redrew Egypt and Libya, since Ghana is dense everywhere and no land cell is empty, but because WGLC counts only 0.19 times FLASHMAP's ground strokes alone although it counts cloud and ground together, and neighbours Burkina Faso, Nigeria and Benin are all FLASHMAP-primary from the same file, so the shared northern border is drawn from one network. WGLC's share here is even (0.20 south, 0.19 centre and north, 0.20 west, 0.19 east), and it repeats the test in a second network on the same cells and years, and on its longer 2010-2025 record (second.py). If a GMet or EW4Energy archive is ever published openly, this should be rebuilt from its own strokes.

**In short:** settled first. The busy ground moves with the season, in both networks, and that is the
headline. Land south of 6.5 N gets 6.97 times the rest in December-February (range 6.25-7.97, years resampled;
WGLC 7.79) and only 0.13 times the rest in the July-August break (0.05-0.17; WGLC 0.07), when the south rests
between its two rainy seasons; the north at least 8.5 N does the reverse, 0.05 in December-February (WGLC 0.05)
and 4.14 in July-August (3.23-7.03; WGLC 4.27). Over the whole year the north is the busy end: at least 8.5 N
gets 1.13 times the rest (1.07-1.20; WGLC 1.07 on the same cells and years, 1.12 on its longer 2010-2025 record;
above 1 in 7 of 7 years, mean of yearly ratios 1.14), the centre 6.5-8.5 N is quiet at 0.86 (0.83-0.90; WGLC
0.87, longer 0.92), and the east at least 0.0 E gets 1.17 (1.11-1.21), the eastern Volta basin 1.22 (WGLC 1.13,
longer 1.17; 7 of 7 years). High ground is quiet, not busy: at least 300 m gets 0.89 times the lower land
(0.86-0.93; WGLC 0.89, longer 0.90; 0 of 7 years above 1), and the bands against under 100 m do not rise
(100-200 m 1.11, 200-300 m 0.95, at least 300 m 0.93), so no height lead is hiding in a tall subset. The Accra
plains country is the quietest named ground (0.54; WGLC 0.61; moved to 264 other places, none as low) and Kumasi
country leans quiet (0.74; WGLC 0.83; but 18 of the 232 places its outline can be moved to are as quiet, 8 %), while the busiest cell is in the south-west, centre 5.375 N, 2.125 W,
11.077 strokes per km2 a year, with WGLC's busiest cell next door west at the same latitude. May holds 19.2 % of
the year's strokes, June 15.0 %, April 14.3 %, October 11.0 % and March 10.5 %, with the July-August dip at
6.9 % and 4.7 % - the south's bimodal rains and the north's single season added together.

The rest is not settled, and the geography qualifier matters. There is no settled annual south lead: south of
6.5 N against the rest is 1.02 here with the range spanning 1 (0.93-1.11; above 1 in 3 of 7 years), 1.08 in WGLC
on the same years and 0.95 on WGLC's longer record, and the split flips by longitude - 1.26 in the west, 0.85 in
the east - because the busy south is the south-west coast, not the whole south, and the Accra plains pull the
south-east down. South against north over the year is 0.94 here (range spanning 1) and 1.02 in WGLC on the same
years, 0.90 on the longer record, so the annual north-south balance is not settled between the networks; the
seasonal reversal above is. Lake Volta country has no settled lead: 0.97 against the rest (0.91-1.02; WGLC 0.92,
longer 0.97; 3 of 7 years), holding 696,748 counted strokes against about 717,597 at parity and about 968,756 at
Benin's lagoon ratio of 1.35, and against the rest of the centre it is 1.09 here but 1.02 in WGLC with the range
spanning 1, so whether the lake country adds anything beyond the quiet centre is not settled - and at 28 km
cells this tests the lake country, not open water. The eastern highlands at the fixed 300 m threshold are a
single cell (1.19 against the lower land; WGLC 1.13, longer 1.06, ranges spanning 1 in WGLC; 5 of 7 years), so
they lean with the busy east and settle nothing on their own; the Kwahu-Atiwa country is quiet (0.74; WGLC 0.71)
but only 4 cells. The coast border strip is quiet against the rest of the south in both networks (0.76; WGLC
0.87, longer 0.89) but against the whole interior it is 0.83 here and 0.96 in WGLC on the same years with the
range spanning 1 (longer 0.89), so that form is not settled in the second network. West against east is 0.84
here and 0.91 in WGLC on the same years with the range spanning 1 (longer 0.86), so the east's lead over the
west leans rather than settles on the same years. The south-west forest is level here (1.00) and 1.17 in WGLC on
the same years but 1.01 on the longer record, so no forest lead is claimed. Gambaga country (1.06, range spanning
1; WGLC 0.96), Akosombo country (1.09, spanning 1; WGLC 1.14), Tamale country (0.96) and Takoradi country (0.86,
3 cells) settle nothing.

**Method:** five questions, all picked from the geography before any Ghana group figures were looked
at, boxes and thresholds fixed in advance and stated in `test.py`: (1) south against north and west against east,
(2) the border strip against the interior, with the coast border strip separate, (3) elevation bands separate and
pooled, the eastern (Togo-Atakora) highlands, the Kwahu-Atiwa country and the Gambaga scarp country, (4) Lake
Volta, Akosombo and the eastern Volta basin, (5) Accra, Kumasi, Tamale and Takoradi country. The data is FLASHMAP
ground strokes per day on 0.25 degree cells (about 28 km each way), 2019-2025, lat/lon read as south-west cell
corners, and the test runs on those native quarter-degree cells (312 land cells, 9,695,257 counted ground
strokes), not on the finer 0.1 degree `grid.csv` (1,957 cells, 9,755,556 strokes), whose blocks only share the
same counts out. Nothing here can see a mast, a peak, a town or a lake shore; the minimum feature these cells can
show is a region tens of kilometres wide. A cell counts as Ghana if its centre is inside the repo border outline,
taken exactly as drawn: one ring of 213 points running 4.76 to 11.17 N and 3.24 W to 1.19 E, no cell added by
hand. Its height is the mean of the 0.1 degree cells of `elevation.csv` whose centres lie in it, and 309 of the
312 land cells have a height that way. Groups: coast south of 6.0 N (45 cells), south south of 6.5 N (78), centre
6.5-8.5 N (111), north at least 8.5 N (123), far north at least 10.0 N (48), west west of 1.5 W (132), east at
least 0.0 E (42), south-west forest (south of 7.0 N, west of 2.0 W, 34), border strip (70) and interior (242),
coast border strip south of 6.5 N (24), at least 300 m (24 cells), eastern highlands (6.5-8.5 N, 0.0-1.25 E, at
least 300 m, 1 cell), Kwahu-Atiwa (6.0-7.5 N, 1.25 W to 0.0, at least 300 m, 4 cells), Gambaga (at least 9.5 N,
at least 0.5 W, 17), Lake Volta (within 45 km of three points along the lake, 23), Akosombo (within 40 km, 6),
eastern Volta basin (at least 0.0 E, 6.5-9.0 N, 22), City country within 40 km (Accra 4
cells, Kumasi 7, Tamale 7, Takoradi 3). Groups overlap (21 of the 23 Lake Volta cells are centre cells, all 24
coast-border cells are south cells, 10 of the 24 high cells are north cells); no two elevation bands overlap, so
no stroke is counted twice there. Each comparison is pooled and as a mean of yearly ratios, because grouping can
flip a result, with the years above 1 counted. Ranges (95 %) come from resampling whole storm days (2,557 days;
strokes arrive in storms, so single strokes are not independent), and separately whole years and whole months,
2,000 times each. Season splits, period halves (2019-2022 against 2023-2025) and regional splits are shown.
Chance: the Lake Volta, eastern highlands, south, north, coast and city outlines are moved to every other place
they fit inside the country, with the 95 % range and the maximum reported separately; fake high grounds are drawn
from the lower land, fake eastern-highlands, Lake Volta and coast sets are matched band by band on elevation from
all the land, and fake south and north sets are matched on broad elevation bands from the rest of the land.
`test.py` does all of it on FLASHMAP; `second.py` repeats every comparison in WGLC on the same cells and years and
on WGLC's longer 2010-2025 record. The two networks rank the 312 cells alike (rank correlation 0.92) and put their
busiest cells side by side in the south-west (centre 5.375 N, 2.125 W here, 11.077 strokes per km2 a year; WGLC
5.375 N, 2.375 W, 2.383). Neighbours from the same file agree in kind: Burkina Faso, lit to the north, has 7.143
per km2 a year south of 11.0 N against Ghana's 6.209 at least 10.0 N, and its latitude bands continue Ghana's
north (10-11 N: Burkina Faso 7.251, Ghana 6.217; 9-10 N: 6.511 against 6.173); Togo, lit to the east, has 6.577 per km2 a year and Cote d'Ivoire, still dark, reads 5.052 from the same file, Togo's bands running with Ghana's
busy east (8-9 N: Togo 6.387, Ghana east 8.383; 9-10 N: 7.861 against 7.345). Elevation is Copernicus DEM GLO-90
(ESA); its highest sampled point in the grid cells is 853 m, near Afadjato's 885 m.

## The table (FLASHMAP, `test.py`)

| Cells | Cells | Strokes per km2 a year | Other cells | Strokes per km2 a year | Times the other cells | Range, storm days resampled | Range, years resampled | Range, months resampled |
|---|---|---|---|---|---|---|---|---|
| **South of 6.5 N, against the rest** | 78 | 5.876 | 234 | 5.777 | 1.02 | 0.93-1.11 | 0.93-1.11 | 0.85-1.22 |
| Coast, south of 6.0 N, against the rest | 45 | 5.966 | 267 | 5.774 | 1.03 | 0.94-1.14 | 0.93-1.13 | 0.87-1.22 |
| Coast, against the south inland 6.0 to 7.5 N | 45 | 5.966 | 92 | 5.228 | 1.14 | 1.05-1.24 | 1.07-1.23 | 1.04-1.26 |
| Centre, 6.5 to 8.5 N, against the rest | 111 | 5.272 | 201 | 6.096 | 0.86 | 0.81-0.92 | 0.83-0.90 | 0.80-0.93 |
| **North, at least 8.5 N, against the rest** | 123 | 6.236 | 189 | 5.522 | 1.13 | 1.03-1.22 | 1.07-1.20 | 0.94-1.33 |
| Far north, at least 10.0 N, against the rest | 48 | 6.209 | 264 | 5.729 | 1.08 | 0.98-1.20 | 1.02-1.16 | 0.90-1.28 |
| South against north | 78 | 5.876 | 123 | 6.236 | 0.94 | 0.85-1.05 | 0.85-1.03 | 0.76-1.18 |
| Centre against north | 111 | 5.272 | 123 | 6.236 | 0.85 | 0.78-0.92 | 0.81-0.87 | 0.75-0.97 |
| South against centre | 78 | 5.876 | 111 | 5.272 | 1.11 | 1.03-1.21 | 1.02-1.21 | 0.97-1.26 |
| West, west of 1.5 W, against the rest | 132 | 5.599 | 180 | 5.951 | 0.94 | 0.90-0.99 | 0.88-1.00 | 0.88-1.01 |
| Middle longitude, 1.5 W to 0.0, against the rest | 138 | 5.742 | 174 | 5.850 | 0.98 | 0.94-1.02 | 0.93-1.05 | 0.93-1.04 |
| East, at least 0.0 E, against the rest | 42 | 6.638 | 270 | 5.672 | 1.17 | 1.11-1.23 | 1.11-1.21 | 1.11-1.23 |
| West against east | 132 | 5.599 | 42 | 6.638 | 0.84 | 0.79-0.90 | 0.80-0.90 | 0.79-0.91 |
| South-west forest, against the rest | 34 | 5.809 | 278 | 5.801 | 1.00 | 0.93-1.09 | 0.91-1.11 | 0.86-1.16 |
| South-west forest, against the rest of the south | 34 | 5.809 | 54 | 5.528 | 1.05 | 0.98-1.12 | 1.00-1.11 | 0.97-1.13 |
| **Border strip, against the interior** | 70 | 5.734 | 242 | 5.822 | 0.98 | 0.95-1.02 | 0.94-1.03 | 0.94-1.03 |
| Coast border strip, against the interior | 24 | 4.846 | 242 | 5.822 | 0.83 | 0.76-0.92 | 0.74-0.92 | 0.71-0.97 |
| Coast border strip, against the rest of the south | 24 | 4.846 | 54 | 6.335 | 0.76 | 0.71-0.83 | 0.69-0.82 | 0.69-0.84 |
| North border strip, against the interior | 22 | 6.274 | 242 | 5.822 | 1.08 | 0.98-1.18 | 1.01-1.16 | 0.91-1.24 |
| South against rest, December to February | 78 | 0.708 | 234 | 0.102 | 6.97 | 5.48-9.04 | 6.25-7.97 | 5.84-9.04 |
| North against rest, December to February | 123 | 0.020 | 189 | 0.405 | 0.05 | 0.03-0.08 | 0.02-0.08 | 0.02-0.08 |
| Coast border against interior, December to February | 24 | 0.611 | 242 | 0.247 | 2.48 | 2.08-2.94 | 2.15-2.87 | 2.06-3.06 |
| South against rest, March to May | 78 | 3.108 | 234 | 2.369 | 1.31 | 1.14-1.51 | 1.19-1.43 | 1.09-1.60 |
| North against rest, March to May | 123 | 2.287 | 189 | 2.728 | 0.84 | 0.71-0.98 | 0.77-0.93 | 0.63-1.07 |
| Coast border against interior, March to May | 24 | 2.532 | 242 | 2.569 | 0.99 | 0.85-1.14 | 0.83-1.11 | 0.84-1.14 |
| South against rest, June to August | 78 | 0.715 | 234 | 1.813 | 0.39 | 0.31-0.50 | 0.30-0.51 | 0.24-0.54 |
| North against rest, June to August | 123 | 2.359 | 189 | 1.005 | 2.35 | 2.00-2.76 | 2.17-2.53 | 1.93-3.09 |
| Coast border against interior, June to August | 24 | 0.663 | 242 | 1.522 | 0.44 | 0.32-0.56 | 0.29-0.61 | 0.24-0.65 |
| South against rest, September to November | 78 | 1.346 | 234 | 1.494 | 0.90 | 0.78-1.04 | 0.74-1.04 | 0.63-1.33 |
| North against rest, September to November | 123 | 1.570 | 189 | 1.384 | 1.13 | 0.99-1.29 | 0.98-1.30 | 0.82-1.47 |
| Coast border against interior, September to November | 24 | 1.039 | 242 | 1.484 | 0.70 | 0.60-0.82 | 0.61-0.79 | 0.50-0.99 |
| South against rest, first rains March to June | 78 | 3.714 | 234 | 3.325 | 1.12 | 0.98-1.26 | 1.04-1.19 | 0.92-1.35 |
| North against rest, first rains March to June | 123 | 3.406 | 189 | 3.433 | 0.99 | 0.87-1.12 | 0.92-1.08 | 0.81-1.21 |
| Coast border against interior, first rains March to June | 24 | 3.124 | 242 | 3.429 | 0.91 | 0.79-1.04 | 0.81-1.00 | 0.78-1.05 |
| South against rest, July to August break | 78 | 0.109 | 234 | 0.857 | 0.13 | 0.09-0.18 | 0.05-0.17 | 0.06-0.18 |
| North against rest, July to August break | 123 | 1.241 | 189 | 0.300 | 4.14 | 3.36-5.15 | 3.23-7.03 | 3.35-6.00 |
| Coast border against interior, July to August break | 24 | 0.071 | 242 | 0.662 | 0.11 | 0.06-0.17 | 0.04-0.15 | 0.05-0.15 |
| South against rest, second rains September to November | 78 | 1.346 | 234 | 1.494 | 0.90 | 0.79-1.04 | 0.74-1.04 | 0.61-1.33 |
| North against rest, second rains September to November | 123 | 1.570 | 189 | 1.384 | 1.13 | 0.99-1.30 | 0.98-1.30 | 0.84-1.49 |
| Coast border against interior, second rains September to November | 24 | 1.039 | 242 | 1.484 | 0.70 | 0.61-0.81 | 0.61-0.79 | 0.50-0.97 |
| South against rest, monsoon June to September | 78 | 0.922 | 234 | 2.543 | 0.36 | 0.30-0.44 | 0.29-0.45 | 0.24-0.48 |
| North against rest, monsoon June to September | 123 | 3.244 | 189 | 1.420 | 2.28 | 2.02-2.59 | 2.04-2.47 | 1.95-2.80 |
| Coast border against interior, monsoon June to September | 24 | 0.800 | 242 | 2.133 | 0.38 | 0.30-0.48 | 0.28-0.50 | 0.22-0.54 |
| South against rest, shoulder May and October | 78 | 1.721 | 234 | 1.766 | 0.97 | 0.84-1.12 | 0.81-1.17 | 0.81-1.15 |
| North against rest, shoulder May and October | 123 | 1.867 | 189 | 1.683 | 1.11 | 0.95-1.28 | 0.90-1.29 | 0.93-1.32 |
| Coast border against interior, shoulder May and October | 24 | 1.410 | 242 | 1.760 | 0.80 | 0.67-0.95 | 0.65-0.92 | 0.64-0.95 |
| South against rest, dry November to April | 78 | 3.233 | 234 | 1.468 | 2.20 | 1.93-2.51 | 1.92-2.44 | 1.82-2.92 |
| North against rest, dry November to April | 123 | 1.126 | 189 | 2.419 | 0.47 | 0.38-0.55 | 0.41-0.55 | 0.31-0.62 |
| Coast border against interior, dry November to April | 24 | 2.636 | 242 | 1.929 | 1.37 | 1.19-1.55 | 1.21-1.52 | 1.17-1.65 |
| At least 300 m, against under 100 m | 24 | 5.238 | 42 | 5.615 | 0.93 | 0.85-1.02 | 0.88-0.99 | 0.83-1.05 |
| 200 to 300 m, against under 100 m | 85 | 5.317 | 42 | 5.615 | 0.95 | 0.87-1.04 | 0.89-1.01 | 0.83-1.07 |
| 100 to 200 m, against under 100 m | 158 | 6.225 | 42 | 5.615 | 1.11 | 1.03-1.20 | 1.03-1.20 | 0.99-1.24 |
| **At least 300 m, pooled, against under 300 m** | 24 | 5.238 | 285 | 5.865 | 0.89 | 0.85-0.94 | 0.86-0.93 | 0.85-0.94 |
| Eastern highlands, against the lower land | 1 | 6.983 | 285 | 5.865 | 1.19 | 1.04-1.35 | 1.05-1.35 | 1.03-1.35 |
| Eastern highlands, against the rest of the centre | 1 | 6.983 | 110 | 5.257 | 1.33 | 1.15-1.51 | 1.18-1.49 | 1.16-1.52 |
| Kwahu-Atiwa country, against the lower land | 4 | 4.312 | 285 | 5.865 | 0.74 | 0.66-0.82 | 0.70-0.77 | 0.63-0.86 |
| Gambaga scarp country, against the rest | 17 | 6.145 | 295 | 5.783 | 1.06 | 0.96-1.18 | 0.92-1.25 | 0.89-1.26 |
| Gambaga, against the rest of the north | 17 | 6.145 | 106 | 6.251 | 0.98 | 0.88-1.08 | 0.84-1.15 | 0.85-1.12 |
| At least 300 m against lower, December to February | 24 | 0.181 | 285 | 0.261 | 0.69 | 0.55-0.84 | 0.55-0.81 | 0.55-0.82 |
| Eastern highlands against lower land, December to February | 1 | 0.032 | 285 | 0.261 | 0.12 | 0.04-0.25 | 0.03-0.25 | 0.02-0.29 |
| At least 300 m against lower, March to May | 24 | 2.330 | 285 | 2.582 | 0.90 | 0.83-0.98 | 0.85-0.95 | 0.84-0.97 |
| Eastern highlands against lower land, March to May | 1 | 3.211 | 285 | 2.582 | 1.24 | 0.99-1.51 | 1.00-1.62 | 1.01-1.55 |
| At least 300 m against lower, June to August | 24 | 1.575 | 285 | 1.534 | 1.03 | 0.94-1.11 | 0.98-1.08 | 0.97-1.09 |
| Eastern highlands against lower land, June to August | 1 | 2.098 | 285 | 1.534 | 1.37 | 1.03-1.72 | 1.02-1.72 | 1.05-1.68 |
| At least 300 m against lower, September to November | 24 | 1.153 | 285 | 1.488 | 0.77 | 0.71-0.84 | 0.74-0.81 | 0.69-0.86 |
| Eastern highlands against lower land, September to November | 1 | 1.642 | 285 | 1.488 | 1.10 | 0.86-1.38 | 0.92-1.25 | 0.87-1.29 |
| At least 300 m against lower, first rains March to June | 24 | 3.227 | 285 | 3.447 | 0.94 | 0.87-1.01 | 0.91-0.97 | 0.88-0.99 |
| Eastern highlands against lower land, first rains March to June | 1 | 4.565 | 285 | 3.447 | 1.32 | 1.11-1.55 | 1.14-1.56 | 1.13-1.57 |
| At least 300 m against lower, July to August break | 24 | 0.679 | 285 | 0.669 | 1.01 | 0.90-1.15 | 0.90-1.20 | 0.92-1.15 |
| Eastern highlands against lower land, July to August break | 1 | 0.743 | 285 | 0.669 | 1.11 | 0.71-1.62 | 0.62-1.63 | 0.70-1.71 |
| At least 300 m against lower, second rains September to November | 24 | 1.153 | 285 | 1.488 | 0.77 | 0.71-0.85 | 0.74-0.81 | 0.69-0.86 |
| Eastern highlands against lower land, second rains September to November | 1 | 1.642 | 285 | 1.488 | 1.10 | 0.86-1.38 | 0.92-1.25 | 0.87-1.30 |
| At least 300 m against lower, monsoon June to September | 24 | 2.139 | 285 | 2.139 | 1.00 | 0.94-1.07 | 0.95-1.05 | 0.95-1.06 |
| Eastern highlands against lower land, monsoon June to September | 1 | 2.924 | 285 | 2.139 | 1.37 | 1.12-1.66 | 1.11-1.63 | 1.13-1.61 |
| At least 300 m against lower, shoulder May and October | 24 | 1.450 | 285 | 1.784 | 0.81 | 0.70-0.92 | 0.74-0.88 | 0.72-0.90 |
| Eastern highlands against lower land, shoulder May and October | 1 | 2.317 | 285 | 1.784 | 1.30 | 1.01-1.61 | 1.02-1.76 | 1.01-1.67 |
| At least 300 m against lower, dry November to April | 24 | 1.649 | 285 | 1.941 | 0.85 | 0.78-0.91 | 0.81-0.90 | 0.78-0.92 |
| Eastern highlands against lower land, dry November to April | 1 | 1.742 | 285 | 1.941 | 0.90 | 0.66-1.14 | 0.73-1.10 | 0.67-1.07 |
| **Lake Volta country, against the rest** | 23 | 5.646 | 289 | 5.815 | 0.97 | 0.91-1.04 | 0.91-1.02 | 0.90-1.04 |
| Lake Volta, against the rest of the centre | 23 | 5.646 | 90 | 5.173 | 1.09 | 1.02-1.16 | 1.03-1.13 | 1.02-1.16 |
| Akosombo country, against the rest | 6 | 6.302 | 306 | 5.792 | 1.09 | 0.98-1.21 | 0.92-1.23 | 0.95-1.23 |
| Eastern Volta basin, against the rest | 22 | 6.978 | 290 | 5.713 | 1.22 | 1.15-1.29 | 1.13-1.29 | 1.14-1.31 |
| Lake Volta against rest, December to February | 23 | 0.152 | 289 | 0.262 | 0.58 | 0.46-0.71 | 0.44-0.73 | 0.47-0.70 |
| Lake Volta against rest, March to May | 23 | 2.372 | 289 | 2.569 | 0.92 | 0.82-1.03 | 0.83-1.00 | 0.81-1.03 |
| Lake Volta against rest, June to August | 23 | 1.483 | 289 | 1.541 | 0.96 | 0.84-1.10 | 0.85-1.05 | 0.83-1.07 |
| Lake Volta against rest, September to November | 23 | 1.639 | 289 | 1.442 | 1.14 | 1.02-1.26 | 1.04-1.23 | 1.05-1.23 |
| Lake Volta against rest, first rains March to June | 23 | 3.292 | 289 | 3.433 | 0.96 | 0.87-1.06 | 0.89-1.03 | 0.86-1.05 |
| Lake Volta against rest, July to August break | 23 | 0.563 | 289 | 0.678 | 0.83 | 0.69-1.00 | 0.63-0.95 | 0.65-1.00 |
| Lake Volta against rest, second rains September to November | 23 | 1.639 | 289 | 1.442 | 1.14 | 1.02-1.26 | 1.04-1.23 | 1.04-1.22 |
| Lake Volta against rest, monsoon June to September | 23 | 2.148 | 289 | 2.135 | 1.01 | 0.89-1.12 | 0.92-1.07 | 0.90-1.10 |
| Lake Volta against rest, shoulder May and October | 23 | 1.781 | 289 | 1.753 | 1.02 | 0.91-1.13 | 0.93-1.11 | 0.90-1.13 |
| Lake Volta against rest, dry November to April | 23 | 1.716 | 289 | 1.927 | 0.89 | 0.78-1.00 | 0.73-1.01 | 0.75-1.02 |
| Accra country, against the rest | 4 | 3.129 | 308 | 5.837 | 0.54 | 0.46-0.62 | 0.46-0.61 | 0.45-0.63 |
| Kumasi country, against the rest | 7 | 4.305 | 305 | 5.837 | 0.74 | 0.67-0.81 | 0.69-0.78 | 0.64-0.84 |
| Tamale country, against the rest | 7 | 5.571 | 305 | 5.808 | 0.96 | 0.86-1.07 | 0.86-1.06 | 0.83-1.09 |
| Takoradi country, against the rest | 3 | 5.015 | 309 | 5.810 | 0.86 | 0.74-1.00 | 0.78-0.95 | 0.71-1.04 |

## The same comparisons in the second network (WGLC, `second.py`)

| Comparison | Cells | FLASHMAP 2019-2025 | Range, years | WGLC same cells and years | Range, years | WGLC 2010-2025 | Range, years |
|---|---|---|---|---|---|---|---|
| South of 6.5 N against rest | 78 | 1.02 | 0.93-1.11 | 1.08 | 1.02-1.15 | 0.95 | 0.86-1.05 |
| Coast south of 6.0 N against rest | 45 | 1.03 | 0.94-1.13 | 1.11 | 1.02-1.22 | 0.95 | 0.84-1.06 |
| Centre against rest | 111 | 0.86 | 0.83-0.90 | 0.87 | 0.82-0.92 | 0.92 | 0.88-0.97 |
| North at least 8.5 N against rest | 123 | 1.13 | 1.07-1.20 | 1.07 | 1.05-1.10 | 1.12 | 1.05-1.20 |
| Far north against rest | 48 | 1.08 | 1.02-1.16 | 1.00 | 0.96-1.04 | 0.99 | 0.95-1.04 |
| South against north | 78 | 0.94 | 0.86-1.04 | 1.02 | 0.97-1.07 | 0.90 | 0.80-1.00 |
| West against east | 132 | 0.84 | 0.79-0.91 | 0.91 | 0.80-1.02 | 0.86 | 0.80-0.92 |
| South-west forest against rest | 34 | 1.00 | 0.91-1.10 | 1.17 | 1.05-1.29 | 1.01 | 0.91-1.12 |
| Border strip against interior | 70 | 0.98 | 0.94-1.03 | 1.01 | 0.96-1.06 | 0.98 | 0.95-1.01 |
| Coast border strip against interior | 24 | 0.83 | 0.74-0.92 | 0.96 | 0.87-1.04 | 0.89 | 0.80-0.97 |
| Coast border strip against rest of south | 24 | 0.76 | 0.69-0.82 | 0.87 | 0.81-0.92 | 0.89 | 0.84-0.95 |
| At least 300 m against lower | 24 | 0.89 | 0.86-0.93 | 0.89 | 0.87-0.92 | 0.90 | 0.88-0.91 |
| Eastern highlands against lower land | 1 | 1.19 | 1.05-1.35 | 1.13 | 0.92-1.30 | 1.06 | 0.92-1.19 |
| Eastern highlands against rest of centre | 1 | 1.33 | 1.17-1.50 | 1.26 | 1.05-1.41 | 1.13 | 0.98-1.26 |
| Kwahu-Atiwa against lower land | 4 | 0.74 | 0.70-0.77 | 0.71 | 0.63-0.78 | 0.65 | 0.59-0.71 |
| Gambaga against rest | 17 | 1.06 | 0.91-1.25 | 0.96 | 0.84-1.07 | 0.96 | 0.88-1.02 |
| Lake Volta against rest | 23 | 0.97 | 0.91-1.02 | 0.92 | 0.82-1.02 | 0.97 | 0.90-1.03 |
| Lake Volta against rest of centre | 23 | 1.09 | 1.03-1.13 | 1.02 | 0.91-1.13 | 1.03 | 0.96-1.10 |
| Akosombo against rest | 6 | 1.09 | 0.92-1.24 | 1.14 | 0.94-1.37 | 1.10 | 0.96-1.26 |
| Eastern Volta basin against rest | 22 | 1.22 | 1.13-1.29 | 1.13 | 1.02-1.25 | 1.17 | 1.11-1.24 |
| Accra against rest | 4 | 0.54 | 0.47-0.61 | 0.61 | 0.51-0.70 | 0.57 | 0.50-0.64 |
| Kumasi against rest | 7 | 0.74 | 0.68-0.78 | 0.83 | 0.75-0.91 | 0.83 | 0.76-0.90 |
| Tamale against rest | 7 | 0.96 | 0.86-1.06 | 0.97 | 0.90-1.03 | 1.02 | 0.94-1.10 |
| Takoradi against rest | 3 | 0.86 | 0.77-0.95 | 0.94 | 0.82-1.03 | 0.81 | 0.70-0.92 |

Season and band repeats in the second network:

```
season South against rest, December to February: FLASHMAP 6.97 (6.23-7.99) | WGLC 7.79 (6.88-9.29)
season South against rest, March to May: FLASHMAP 1.31 (1.20-1.43) | WGLC 1.16 (1.09-1.24)
season South against rest, June to August: FLASHMAP 0.39 (0.30-0.51) | WGLC 0.30 (0.23-0.39)
season South against rest, September to November: FLASHMAP 0.90 (0.73-1.04) | WGLC 0.92 (0.73-1.09)
season South against rest, first rains March to June: FLASHMAP 1.12 (1.04-1.19) | WGLC 1.02 (0.96-1.08)
season South against rest, July to August break: FLASHMAP 0.13 (0.05-0.17) | WGLC 0.07 (0.02-0.09)
season South against rest, second rains September to November: FLASHMAP 0.90 (0.74-1.04) | WGLC 0.92 (0.71-1.09)
season South against rest, monsoon June to September: FLASHMAP 0.36 (0.29-0.45) | WGLC 0.26 (0.22-0.30)
season South against rest, shoulder May and October: FLASHMAP 0.97 (0.81-1.16) | WGLC 0.84 (0.69-0.99)
season South against rest, dry November to April: FLASHMAP 2.20 (1.94-2.45) | WGLC 2.20 (1.98-2.45)
season North against rest, December to February: FLASHMAP 0.05 (0.02-0.08) | WGLC 0.05 (0.02-0.09)
season North against rest, March to May: FLASHMAP 0.84 (0.77-0.93) | WGLC 0.91 (0.85-1.00)
season North against rest, June to August: FLASHMAP 2.35 (2.17-2.53) | WGLC 2.51 (2.31-2.75)
season North against rest, September to November: FLASHMAP 1.13 (0.99-1.30) | WGLC 1.16 (0.97-1.39)
season North against rest, first rains March to June: FLASHMAP 0.99 (0.92-1.08) | WGLC 1.04 (0.96-1.13)
season North against rest, July to August break: FLASHMAP 4.14 (3.23-7.42) | WGLC 4.27 (3.14-7.81)
season North against rest, second rains September to November: FLASHMAP 1.13 (0.99-1.29) | WGLC 1.16 (0.98-1.40)
season North against rest, monsoon June to September: FLASHMAP 2.28 (2.04-2.47) | WGLC 2.52 (2.19-2.82)
season North against rest, shoulder May and October: FLASHMAP 1.11 (0.91-1.29) | WGLC 1.29 (1.09-1.53)
season North against rest, dry November to April: FLASHMAP 0.47 (0.41-0.55) | WGLC 0.47 (0.40-0.53)
season Coast border against interior, December to February: FLASHMAP 2.48 (2.16-2.87) | WGLC 2.71 (2.41-3.21)
season Coast border against interior, March to May: FLASHMAP 0.99 (0.83-1.11) | WGLC 0.97 (0.86-1.10)
season Coast border against interior, June to August: FLASHMAP 0.44 (0.29-0.61) | WGLC 0.42 (0.29-0.55)
season Coast border against interior, September to November: FLASHMAP 0.70 (0.61-0.79) | WGLC 0.84 (0.69-0.98)
season Coast border against interior, first rains March to June: FLASHMAP 0.91 (0.81-0.99) | WGLC 0.92 (0.82-1.02)
season Coast border against interior, July to August break: FLASHMAP 0.11 (0.04-0.15) | WGLC 0.07 (0.03-0.08)
season Coast border against interior, second rains September to November: FLASHMAP 0.70 (0.61-0.79) | WGLC 0.84 (0.69-0.98)
season Coast border against interior, monsoon June to September: FLASHMAP 0.38 (0.28-0.50) | WGLC 0.33 (0.26-0.40)
season Coast border against interior, shoulder May and October: FLASHMAP 0.80 (0.65-0.93) | WGLC 0.87 (0.71-1.04)
season Coast border against interior, dry November to April: FLASHMAP 1.37 (1.21-1.51) | WGLC 1.45 (1.36-1.54)
season At least 300 m against lower, December to February: FLASHMAP 0.69 (0.56-0.81) | WGLC 0.75 (0.64-0.84)
season At least 300 m against lower, March to May: FLASHMAP 0.90 (0.85-0.96) | WGLC 0.93 (0.89-0.97)
season At least 300 m against lower, June to August: FLASHMAP 1.03 (0.98-1.09) | WGLC 1.07 (1.01-1.14)
season At least 300 m against lower, September to November: FLASHMAP 0.77 (0.74-0.81) | WGLC 0.73 (0.68-0.77)
season At least 300 m against lower, first rains March to June: FLASHMAP 0.94 (0.91-0.97) | WGLC 0.96 (0.93-0.99)
season At least 300 m against lower, July to August break: FLASHMAP 1.01 (0.90-1.21) | WGLC 1.03 (0.91-1.25)
season At least 300 m against lower, second rains September to November: FLASHMAP 0.77 (0.74-0.80) | WGLC 0.73 (0.68-0.77)
season At least 300 m against lower, monsoon June to September: FLASHMAP 1.00 (0.95-1.05) | WGLC 1.03 (0.98-1.07)
season At least 300 m against lower, shoulder May and October: FLASHMAP 0.81 (0.74-0.88) | WGLC 0.82 (0.76-0.88)
season At least 300 m against lower, dry November to April: FLASHMAP 0.85 (0.81-0.90) | WGLC 0.86 (0.83-0.90)
season Eastern highlands against lower land, December to February: FLASHMAP 0.12 (0.03-0.24) | WGLC 0.18 (0.06-0.28)
season Eastern highlands against lower land, March to May: FLASHMAP 1.24 (1.00-1.64) | WGLC 1.36 (1.00-1.68)
season Eastern highlands against lower land, June to August: FLASHMAP 1.37 (1.04-1.71) | WGLC 1.08 (0.71-1.53)
season Eastern highlands against lower land, September to November: FLASHMAP 1.10 (0.92-1.26) | WGLC 1.04 (0.65-1.37)
season Eastern highlands against lower land, first rains March to June: FLASHMAP 1.32 (1.14-1.56) | WGLC 1.29 (1.01-1.56)
season Eastern highlands against lower land, July to August break: FLASHMAP 1.11 (0.60-1.62) | WGLC 1.15 (0.58-1.68)
season Eastern highlands against lower land, second rains September to November: FLASHMAP 1.10 (0.91-1.25) | WGLC 1.04 (0.64-1.38)
season Eastern highlands against lower land, monsoon June to September: FLASHMAP 1.37 (1.11-1.62) | WGLC 1.18 (0.77-1.65)
season Eastern highlands against lower land, shoulder May and October: FLASHMAP 1.30 (1.03-1.76) | WGLC 1.30 (0.89-1.84)
season Eastern highlands against lower land, dry November to April: FLASHMAP 0.90 (0.71-1.09) | WGLC 0.99 (0.78-1.25)
season Lake Volta against rest, December to February: FLASHMAP 0.58 (0.44-0.73) | WGLC 0.65 (0.53-0.74)
season Lake Volta against rest, March to May: FLASHMAP 0.92 (0.84-1.00) | WGLC 0.85 (0.73-0.95)
season Lake Volta against rest, June to August: FLASHMAP 0.96 (0.85-1.05) | WGLC 0.90 (0.81-0.99)
season Lake Volta against rest, September to November: FLASHMAP 1.14 (1.04-1.23) | WGLC 1.18 (0.99-1.36)
season Lake Volta against rest, first rains March to June: FLASHMAP 0.96 (0.89-1.03) | WGLC 0.87 (0.78-0.96)
season Lake Volta against rest, July to August break: FLASHMAP 0.83 (0.61-0.95) | WGLC 0.83 (0.65-0.97)
season Lake Volta against rest, second rains September to November: FLASHMAP 1.14 (1.04-1.23) | WGLC 1.18 (0.99-1.37)
season Lake Volta against rest, monsoon June to September: FLASHMAP 1.01 (0.92-1.07) | WGLC 1.00 (0.88-1.14)
season Lake Volta against rest, shoulder May and October: FLASHMAP 1.02 (0.93-1.11) | WGLC 0.91 (0.83-0.97)
season Lake Volta against rest, dry November to April: FLASHMAP 0.89 (0.73-1.01) | WGLC 0.87 (0.73-1.04)
band 100 to 200 m against under 100 m: FLASHMAP 1.11 (1.03-1.21) | WGLC 1.00 (0.94-1.07) | cells 158
band 200 to 300 m against under 100 m: FLASHMAP 0.95 (0.89-1.01) | WGLC 0.89 (0.82-0.96) | cells 85
band At least 300 m against under 100 m: FLASHMAP 0.93 (0.88-0.98) | WGLC 0.86 (0.82-0.91) | cells 24
```

## Pooled against mean of yearly ratios, sensitivity, chance and fakes

```
sensitivity south against rest 2019-2022: pooled 1.02
sensitivity south against rest 2023-2025: pooled 1.01
sensitivity coast against rest 2019-2022: pooled 1.03
sensitivity coast against rest 2023-2025: pooled 1.04
sensitivity north against rest 2019-2022: pooled 1.13
sensitivity north against rest 2023-2025: pooled 1.13
sensitivity south against north 2019-2022: pooled 0.94
sensitivity south against north 2023-2025: pooled 0.94
sensitivity border against interior 2019-2022: pooled 0.98
sensitivity border against interior 2023-2025: pooled 0.99
sensitivity coast border against interior 2019-2022: pooled 0.81
sensitivity coast border against interior 2023-2025: pooled 0.87
sensitivity high against lower 2019-2022: pooled 0.89
sensitivity high against lower 2023-2025: pooled 0.90
sensitivity eastern highlands against lower 2019-2022: pooled 1.27
sensitivity eastern highlands against lower 2023-2025: pooled 1.07
sensitivity eastern highlands against rest of centre 2019-2022: pooled 1.42
sensitivity eastern highlands against rest of centre 2023-2025: pooled 1.19
sensitivity Kwahu-Atiwa against lower 2019-2022: pooled 0.72
sensitivity Kwahu-Atiwa against lower 2023-2025: pooled 0.76
sensitivity Gambaga against rest 2019-2022: pooled 1.10
sensitivity Gambaga against rest 2023-2025: pooled 1.01
sensitivity SW forest against rest 2019-2022: pooled 0.99
sensitivity SW forest against rest 2023-2025: pooled 1.02
sensitivity Lake Volta against rest 2019-2022: pooled 0.98
sensitivity Lake Volta against rest 2023-2025: pooled 0.95
sensitivity Volta basin against rest 2019-2022: pooled 1.24
sensitivity Volta basin against rest 2023-2025: pooled 1.19
sensitivity west against east 2019-2022: pooled 0.83
sensitivity west against east 2023-2025: pooled 0.86
sensitivity Accra against rest 2019-2022: pooled 0.53
sensitivity Accra against rest 2023-2025: pooled 0.54
sensitivity Kumasi against rest 2019-2022: pooled 0.76
sensitivity Kumasi against rest 2023-2025: pooled 0.70
sensitivity Tamale against rest 2019-2022: pooled 0.97
sensitivity Tamale against rest 2023-2025: pooled 0.94
sensitivity Takoradi against rest 2019-2022: pooled 0.87
sensitivity Takoradi against rest 2023-2025: pooled 0.85
sensitivity south against rest west, centre under 1.5 W: pooled 1.26 | cells 37 against 95
sensitivity south against rest east, centre at least 1.5 W: pooled 0.85 | cells 41 against 139
sensitivity coast against rest south, centre under 6.5 N: pooled 1.04 | cells 45 against 33
sensitivity coast against rest west, centre under 1.5 W: pooled 1.40 | cells 24 against 108
sensitivity coast against rest east, centre at least 1.5 W: pooled 0.72 | cells 21 against 159
sensitivity north against rest west, centre under 1.5 W: pooled 1.17 | cells 50 against 82
sensitivity north against rest east, centre at least 1.5 W: pooled 1.10 | cells 73 against 107
sensitivity south against north west, centre under 1.5 W: pooled 1.07 | cells 37 against 50
sensitivity south against north east, centre at least 1.5 W: pooled 0.83 | cells 41 against 73
sensitivity border against interior south, centre under 6.5 N: pooled 0.76 | cells 24 against 54
sensitivity border against interior centre, 6.5 to 8.5 N: pooled 1.04 | cells 16 against 95
sensitivity border against interior north, centre at least 8.5 N: pooled 1.08 | cells 30 against 93
sensitivity border against interior west, centre under 1.5 W: pooled 1.03 | cells 33 against 99
sensitivity border against interior east, centre at least 1.5 W: pooled 0.96 | cells 37 against 143
sensitivity coast border against interior south, centre under 6.5 N: pooled 0.76 | cells 24 against 54
sensitivity coast border against interior west, centre under 1.5 W: pooled 1.09 | cells 11 against 99
sensitivity coast border against interior east, centre at least 1.5 W: pooled 0.64 | cells 13 against 143
sensitivity high against lower south, centre under 6.5 N: pooled 0.88 | cells 2 against 75
sensitivity high against lower centre, 6.5 to 8.5 N: pooled 0.82 | cells 12 against 98
sensitivity high against lower north, centre at least 8.5 N: pooled 1.00 | cells 10 against 112
sensitivity high against lower west, centre under 1.5 W: pooled 0.95 | cells 16 against 114
sensitivity high against lower east, centre at least 1.5 W: pooled 0.83 | cells 8 against 171
sensitivity eastern highlands against lower centre, 6.5 to 8.5 N: pooled 1.29 | cells 1 against 98
sensitivity eastern highlands against lower east, centre at least 1.5 W: pooled 1.16 | cells 1 against 171
sensitivity eastern highlands against rest of centre centre, 6.5 to 8.5 N: pooled 1.33 | cells 1 against 110
sensitivity eastern highlands against rest of centre east, centre at least 1.5 W: pooled 1.17 | cells 1 against 65
sensitivity Kwahu-Atiwa against lower south, centre under 6.5 N: pooled 0.88 | cells 2 against 75
sensitivity Kwahu-Atiwa against lower centre, 6.5 to 8.5 N: pooled 0.63 | cells 2 against 98
sensitivity Kwahu-Atiwa against lower east, centre at least 1.5 W: pooled 0.72 | cells 4 against 171
sensitivity Gambaga against rest north, centre at least 8.5 N: pooled 0.98 | cells 17 against 106
sensitivity Gambaga against rest east, centre at least 1.5 W: pooled 1.04 | cells 17 against 163
sensitivity SW forest against rest south, centre under 6.5 N: pooled 1.20 | cells 24 against 54
sensitivity SW forest against rest centre, 6.5 to 8.5 N: pooled 0.69 | cells 10 against 101
sensitivity SW forest against rest west, centre under 1.5 W: pooled 1.05 | cells 34 against 98
south against rest cells 78 | pooled 1.02 | mean of yearly ratios 1.02 | years above 1: 3 of 7 | yearly ratios 1.10 0.99 0.98 0.99 0.81 1.04 1.26
coast against rest cells 45 | pooled 1.03 | mean of yearly ratios 1.04 | years above 1: 5 of 7 | yearly ratios 1.09 1.08 0.93 1.04 0.82 1.08 1.28
north against rest cells 123 | pooled 1.13 | mean of yearly ratios 1.14 | years above 1: 7 of 7 | yearly ratios 1.04 1.24 1.11 1.19 1.24 1.12 1.00
south against north cells 78 | pooled 0.94 | mean of yearly ratios 0.95 | years above 1: 2 of 7 | yearly ratios 1.04 0.87 0.92 0.90 0.75 0.96 1.18
border against interior cells 70 | pooled 0.98 | mean of yearly ratios 0.99 | years above 1: 5 of 7 | yearly ratios 1.01 1.01 0.90 1.01 0.92 1.01 1.07
coast border against interior cells 24 | pooled 0.83 | mean of yearly ratios 0.84 | years above 1: 1 of 7 | yearly ratios 0.92 0.79 0.64 0.87 0.72 0.89 1.03
high against lower cells 24 | pooled 0.89 | mean of yearly ratios 0.90 | years above 1: 0 of 7 | yearly ratios 0.89 0.85 0.89 0.91 0.83 1.00 0.90
eastern highlands against lower cells 1 | pooled 1.19 | mean of yearly ratios 1.19 | years above 1: 5 of 7 | yearly ratios 1.07 1.10 1.43 1.55 1.25 1.00 0.92
eastern highlands against rest of centre cells 1 | pooled 1.33 | mean of yearly ratios 1.33 | years above 1: 7 of 7 | yearly ratios 1.17 1.30 1.55 1.78 1.33 1.12 1.07
Kwahu-Atiwa against lower cells 4 | pooled 0.74 | mean of yearly ratios 0.73 | years above 1: 0 of 7 | yearly ratios 0.76 0.64 0.75 0.71 0.70 0.79 0.79
Gambaga against rest cells 17 | pooled 1.06 | mean of yearly ratios 1.08 | years above 1: 4 of 7 | yearly ratios 0.80 1.16 1.12 1.50 1.24 0.80 0.94
SW forest against rest cells 34 | pooled 1.00 | mean of yearly ratios 1.01 | years above 1: 4 of 7 | yearly ratios 1.04 1.06 0.90 0.95 0.81 1.05 1.28
Lake Volta against rest cells 23 | pooled 0.97 | mean of yearly ratios 0.96 | years above 1: 3 of 7 | yearly ratios 1.04 0.92 1.03 0.89 1.04 0.84 0.95
Volta basin against rest cells 22 | pooled 1.22 | mean of yearly ratios 1.21 | years above 1: 7 of 7 | yearly ratios 1.26 1.18 1.35 1.12 1.32 1.00 1.21
west against east cells 132 | pooled 0.84 | mean of yearly ratios 0.86 | years above 1: 1 of 7 | yearly ratios 0.82 0.86 0.79 0.87 0.74 1.02 0.88
Accra against rest cells 4 | pooled 0.54 | mean of yearly ratios 0.54 | years above 1: 0 of 7 | yearly ratios 0.55 0.55 0.37 0.72 0.53 0.47 0.61
Kumasi against rest cells 7 | pooled 0.74 | mean of yearly ratios 0.74 | years above 1: 0 of 7 | yearly ratios 0.76 0.70 0.78 0.81 0.60 0.78 0.75
Tamale against rest cells 7 | pooled 0.96 | mean of yearly ratios 0.95 | years above 1: 3 of 7 | yearly ratios 0.92 0.90 1.05 1.05 1.19 0.77 0.79
Takoradi against rest cells 3 | pooled 0.86 | mean of yearly ratios 0.86 | years above 1: 1 of 7 | yearly ratios 1.02 0.70 0.81 0.89 0.73 0.86 0.98
chance Lake Volta outline against the rest: real 0.97 | 144 other places: middle 0.96, 95 % range 0.73 to 1.25, maximum 1.30 | as high as the real one: 69 | as low: 75
chance eastern highlands outline against the rest: real 1.20 | 311 other places: middle 0.98, 95 % range 0.56 to 1.59, maximum 1.91 | as high as the real one: 63 | as low: 248
chance south outline against the rest: real 1.02 | outline fits nowhere else inside Ghana
chance north outline against the rest: real 1.13 | 1 other places: middle 0.91, 95 % range 0.91 to 0.91, maximum 0.91 | as high as the real one: 0 | as low: 1
chance coast outline against the rest: real 1.03 | 1 other places: middle 1.12, 95 % range 1.12 to 1.12, maximum 1.12 | as high as the real one: 1 | as low: 0
chance Accra outline against the rest: real 0.54 | 264 other places: middle 0.97, 95 % range 0.63 to 1.52, maximum 1.68 | as high as the real one: 264 | as low: 0
chance Kumasi outline against the rest: real 0.74 | 232 other places: middle 0.99, 95 % range 0.65 to 1.45, maximum 1.63 | as high as the real one: 214 | as low: 18
chance Tamale outline against the rest: real 0.96 | 232 other places: middle 0.98, 95 % range 0.65 to 1.46, maximum 1.59 | as high as the real one: 126 | as low: 106
chance Takoradi outline against the rest: real 0.86 | 270 other places: middle 0.98, 95 % range 0.59 to 1.49, maximum 1.72 | as high as the real one: 190 | as low: 80
fake high grounds, from the cells under 300 m: real 0.90 | 2000 sets: middle 1.01, 95 % range 0.91 to 1.12, maximum 1.21 | as high as the real one: 1969 | as low: 31
fake eastern highlands sets, elevation matched, from all the land: real 1.20 | 2000 sets: middle 0.96, 95 % range 0.58 to 1.33, maximum 1.33 | as high as the real one: 161 | as low: 1913
fake Lake Volta sets, elevation matched, from all the land: real 0.97 | 2000 sets: middle 1.02, 95 % range 0.91 to 1.14, maximum 1.22 | as high as the real one: 1597 | as low: 403
fake coast sets, elevation matched, from all the land: real 1.03 | 2000 sets: middle 1.02, 95 % range 0.94 to 1.10, maximum 1.17 | as high as the real one: 679 | as low: 1321
fake south sets, broad elevation matched, from the rest of the land: real 1.02 | 2000 sets: middle 1.05, 95 % range 1.00 to 1.10, maximum 1.14 | as high as the real one: 1812 | as low: 188
fake north sets, broad elevation matched, from the rest of the land: real 1.13 | 2000 sets: middle 0.89, 95 % range 0.85 to 0.94, maximum 0.96 | as high as the real one: 0 | as low: 2000
```

Moved outlines, read plainly: the Lake Volta outline moved to its 144 other places inside Ghana reaches a 95 %
range of 0.73 to 1.25 with a maximum of 1.30, with 69 places as high as the real 0.97 and 75 as low - an ordinary
patch of country, which is the no-lead reading. The eastern-highlands outline is one cell: its 311 other places
reach 0.56 to 1.59, maximum 1.91, with 63 as high as the real 1.20, so a single busy cell settles nothing. The
south outline fits nowhere else inside Ghana and the north and coast outlines fit in only one other place each
(north real 1.13 against 0.91 there; coast real 1.03 against 1.12), stated rather than a range invented. The
Accra outline's 264 other places reach 0.63 to 1.52, maximum 1.68, none as low as the real 0.54; Kumasi's reach
0.65 to 1.45, maximum 1.63, with 18 as low as the real 0.74. Fake high grounds drawn from the lower land reach
0.91 to 1.12, maximum 1.21, with only 31 of 2,000 sets as low as the real 0.90, so the high ground's quiet is
not a lower-land artefact; fake north sets matched on broad elevation bands reach at most 0.96, none as high as
the real 1.13, and fake south sets reach 1.00 to 1.10, maximum 1.14, around the real 1.02 - level, as claimed.
Elevation-matched fake Lake Volta sets reach 0.91 to 1.14, maximum 1.22, with 1,597 of 2,000 as high as the real
0.97.

## Power framing, recomputed

```
power south against rest: counted 2466731 | at parity 2425158 | at Burkina Faso's south 1.42: 3443725
power north against rest: counted 4089493 | at parity 3621262 | at parity 1.0: 3621262
power high ground against lower: counted 672594 | at parity 752996 | at Niger's Air mountains 1.5: 1129494
power eastern highlands against lower land: counted 37373 | at parity 31388 | at Niger's Air mountains 1.5: 47082
power Lake Volta against rest: counted 696748 | at parity 717597 | at Benin's lagoon country 1.35: 968756
power Lake Volta against rest, Air ratio: counted 696748 | at parity 717597 | at Niger's Air mountains 1.5: 1076396
power coast border against interior: counted 626155 | at parity 752283 | at parity 1.0: 752283
```

Lake Volta country holds 696,748 counted strokes, about 717,597 at parity with the rest and about 968,756 at
Benin's lagoon ratio (1.35) or 1,076,396 at Niger's Air ratio (1.50), so a lagoon-sized lead is not what is seen;
the count sits at parity. The high ground holds 672,594 against about 752,996 at parity and about 1,129,494 at
the Air ratio, so an Air-sized height lead is ruled out by the count, not merely unseen. The south holds
2,466,731 against about 2,425,158 at parity - level over the year, whatever the seasons do - and would hold about
3,443,725 at Burkina Faso's south ratio (1.42).

FLASHMAP's copied day (2 October 2022 repeating 1 October, noted in AGENTS.md) is in these cells at 3,382 strokes,
about 0.035 % of the seven years, identical in Ghana's cells on the two days, and cannot move the pattern.

FLASHMAP: Vrije Universiteit Amsterdam and University of East Anglia, CC BY 4.0 in the record and file, CC BY-SA
badge in its README, stricter share-alike reading followed, https://zenodo.org/records/18925362 . WGLC: Kaplan
and Lau, CC BY-SA 4.0 followed, https://zenodo.org/records/20277101 . Elevation: Copernicus DEM GLO-90, ESA.
Borders: Natural Earth, public domain.
