# Burkina Faso: does lightning prefer the wet south over the Sahel north, the Banfora high ground, or the Volta lakes?

Map source, regional totals: checked on 2026-12-30 in French and English (foudre, éclairs, impacts de foudre, détection de la foudre, données ouvertes; lightning, lightning detection network, open data), with Mooré saaga (rain/sky) and saa-wakat (rainy season) and Dioula/Manding sao-ta (lightning) terms tried as well, for the Agence Nationale de la Météorologie (ANAM, meteoburkina.bf). Burkina Faso does have lightning detection - the government said in March 2026 it has about ten lightning-detection stations (une dizaine de stations de détection de la foudre) among 260 automatic and over 140 conventional stations - but no open stroke archive, download or licence from ANAM was found, and no ANAM lightning totals by region or province, for any year, were found either (nombre d'éclairs par région, impacts de foudre par province, bilan foudre annuel). So there are no national regional totals to judge the two world grids against, unlike France. With no totals, the map source stays FLASHMAP for the sparse-Sahel reason in `source.json` - Egypt and Libya were redrawn from FLASHMAP in review for the desert, and neighbours Mali and Niger on main are both FLASHMAP-primary - and WGLC, which counts 0.17 times FLASHMAP's ground strokes alone here although it counts cloud and ground together (0.14 in the north, 0.19 in the south), stays the second network.

**In short:** settled first. The south is busy and the Sahel north is quiet, in both networks. Land south of 11.0 N gets 1.42 times the rest (range 1.30-1.56, years resampled; WGLC 1.73 on the same cells and years, 1.71 on its longer 2010-2025 record; above 1 in 7 of 7 years, mean of yearly ratios 1.43), the north at least 13.5 N gets 0.67 times the rest (0.58-0.75; WGLC 0.53, longer 0.53; 0 of 7 years above 1), and south against north is 1.90 here (1.62-2.26; WGLC 2.73) - so WGLC draws the same step steeper, because it hears the north worse (0.14 of FLASHMAP there against 0.19 in the south). The west is busier than the east at the same time: west of 2.0 W against at least 0.0 E is 1.50 (1.33-1.65; WGLC 1.78, longer 1.66; 7 of 7 years), which is why the brightest ground on the map is the south-west, not the whole south. The modest high ground is busy too: at least 400 m gets 1.62 times the lower land (1.40-1.82; WGLC 1.60, longer 1.50; 7 of 7 years), with the bands rising against under 250 m - 250-350 m 1.03, 350-450 m 1.54, at least 450 m 2.00 - so the pooled figure is not hiding one tall subset, and there is no tall subset to hide: Ténakourou, 749 m, is the highest point in the country. The Banfora escarpment country gets 1.61 against the lower land (1.45-1.76; WGLC 1.75) and still 1.22 against the rest of the south (WGLC 1.11), above 1 in 7 of 7 years both ways. The season is the monsoon: June holds 25.0 % of the year's strokes, July 20.2 %, May 15.8 %, August 14.5 % and September 13.8 %, and November to April together only about 6 %. In the dry and shoulder months the south's lead is large (dry November-April 4.34, WGLC 4.10; shoulder May and October 2.15, WGLC 2.48; north in the dry months 0.04, WGLC 0.03), and it vanishes at the monsoon peak, when the storms reach the north (peak July-August south 0.86, range spanning 1, WGLC 0.92; north 1.07, WGLC 0.99, both spanning 1). The south border strip against the interior is 1.26 (WGLC 1.42) all year, but that is the south speaking, not the border: against the rest of the south it is 0.94 here and 0.89 in WGLC.

The rest is not settled, or leans only. The Volta lakes country leans quiet, not busy: cells within 45 km of Kompienga and Bagré pooled get 0.88 times the rest here (0.80-0.97; WGLC 0.85, 0.76-0.94) but 0.93 on WGLC's longer record with the range spanning 1 (0.86-1.02), above 1 in only 1 of 7 years, and the period halves move (0.96 in 2019-2022, 0.78 in 2023-2025), so the quiet lean rests on the recent years in both networks and is not settled as a lasting lake effect - and at 28 km cells this tests the reservoirs' country, not their water, which is far smaller than a cell. Either way there is no lake lead like the big-lake countries: the lakes country holds 348,510 counted strokes, about 395,649 at parity and about 593,474 at Niger's Aïr ratio of 1.50. Kompienga alone is 0.84 (WGLC 0.87, longer 0.95, ranges spanning 1 in WGLC) and Bagré alone 0.92 (WGLC 0.84, longer 0.92) - neither settled alone. The Ténakourou high ground itself is only 2 cells: 1.35 here (WGLC 1.33) but above 1 in 5 of 7 years and level against the rest of the south in the regional split (1.01), so it leans with the Banfora country and settles nothing on its own. Elevation-matched fake Banfora sets reach the real figure in 882 of 2,000 sets (middle 1.62 against the real 1.62 against the rest): the matched sets must draw from the same few high cells, so height, not the named place beyond its height and its wet south-west, is what is shown. The centre (11.0-13.5 N) is level, 1.02 here and 0.98 in WGLC, and the eastern Volta country leans quiet (0.92; WGLC 0.86, longer 0.90). Ouagadougou country is quiet at this scale (0.87; WGLC 0.88) and Bobo-Dioulasso country busy (1.29; WGLC 1.41) - 7 cells each, a city check only, since a cell is wider than either city.

**Method:** five questions, all picked from the geography before any Burkina Faso group figures were looked at, boxes and thresholds fixed in advance and stated in `test.py`: (1) south against north and west against east, (2) the border strip against the interior (Burkina Faso is landlocked, so there is no coast test), (3) elevation bands separate and pooled, the Banfora escarpment country and the Ténakourou high ground, (4) the Volta reservoirs Kompienga and Bagré and the eastern Volta country, (5) Ouagadougou and Bobo-Dioulasso country. The data is FLASHMAP ground strokes per day on 0.25 degree cells (about 28 km north-south and 27 km east-west), 2019-2025, lat/lon read as south-west cell corners, and the test runs on those native quarter-degree cells (364 land cells, 10,206,186 counted ground strokes), not on the finer 0.1 degree `grid.csv` (2,269 cells, 10,205,152 strokes), whose blocks only share the same counts out. Nothing here can see a mast, a peak, a town or a reservoir shore; the minimum feature these cells can show is a region tens of kilometres wide. A cell counts as Burkina Faso if its centre is inside the repo border outline, taken exactly as drawn: one ring of 253 points running 9.42 to 15.08 N and 5.52 W to 2.39 E, no cell added by hand. Its height is the mean of the 0.1 degree cells of `elevation.csv` whose centres lie in it, and 360 of the 364 land cells have a height that way. Groups: south of 11.0 N (48 cells), deep south south of 10.5 N (27), centre 11.0-13.5 N (253), Sahel north at least 13.5 N (63), far north at least 14.5 N (12), west west of 2.0 W (166), east at least 0.0 E (77), border strip (84) and interior (280), south border strip south of 11.5 N (37), at least 400 m (10 cells), at least 450 m (5), Banfora (9.5-11.5 N, 5.5-3.5 W, at least 350 m, 16 cells), Ténakourou (10.0-11.0 N, 5.0-4.0 W, at least 400 m, 2 cells), south-west (south of 11.5 N, west of 3.5 W, 48), Kompienga country (within 45 km of 11.14 N, 0.63 E, 6 cells), Bagré country (within 45 km of 11.54 N, 0.69 W, 8), lakes pooled (14), eastern Volta (at least 0.0 E, south of 12.5 N, 45), Ouagadougou and Bobo-Dioulasso country (within 40 km, 7 cells each). Groups overlap (8 of the 16 Banfora cells are at least 400 m, 9 are south cells, 19 south-border cells are south cells); no two elevation bands overlap, so no stroke is counted twice there. Each comparison is pooled and as a mean of yearly ratios, because grouping can flip a result, with the years above 1 counted. Ranges (95 %) come from resampling whole storm days (2,557 days; strokes arrive in storms, so single strokes are not independent), and separately whole years and whole months, 2,000 times each. Monsoon splits (June-September, peak July-August, shoulder May and October, dry November-April), standard seasons, period halves (2019-2022 against 2023-2025) and regional splits are shown. Chance: the Banfora, lakes, south, north and city outlines are moved to every other place they fit inside the country, with the 95 % range and the maximum reported separately; fake high grounds are drawn from the lower land, fake Banfora and lakes sets are matched band by band on elevation from all the land, and fake south and north sets are matched on broad elevation bands from the rest of the land. `test.py` does all of it on FLASHMAP; `second.py` repeats every comparison in WGLC on the same cells and years and on WGLC's longer 2010-2025 record. The two networks rank the 364 cells alike (rank correlation 0.96) and put their busiest cell in the same place (centre 10.875 N, 5.375 W, in the Banfora country: 12.118 strokes per km² a year here, 2.159 in WGLC). Neighbours on main agree in kind: Mali's density falls from 9.852 per km² a year at 10-11 N to 4.374 at 14-15 N and Niger's from 4.294 at 12-13 N to 0.024 at 23-24 N, both FLASHMAP 2019-2025; Ghana, to the south, is still dark, so most of the south border strip has no lit neighbour to check against yet. Elevation is Copernicus DEM GLO-90 (ESA); its highest sampled point in the grid cells is 724 m, near Ténakourou's 749 m.

## The table (FLASHMAP, `test.py`)

| Cells | Cells | Strokes per km2 a year | Other cells | Strokes per km2 a year | Times the other cells | Range, storm days resampled | Range, years resampled | Range, months resampled |
|---|---|---|---|---|---|---|---|---|
| **South of 11.0 N, against the rest** | 48 | 7.143 | 316 | 5.024 | 1.42 | 1.29-1.56 | 1.30-1.56 | 1.24-1.65 |
| Deep south, south of 10.5 N, against the rest | 27 | 6.632 | 337 | 5.198 | 1.28 | 1.14-1.41 | 1.19-1.36 | 1.09-1.51 |
| Centre, 11.0 to 13.5 N, against the rest | 253 | 5.339 | 111 | 5.229 | 1.02 | 0.95-1.10 | 0.97-1.08 | 0.94-1.11 |
| **Sahel north, at least 13.5 N, against the rest** | 63 | 3.750 | 301 | 5.628 | 0.67 | 0.59-0.74 | 0.58-0.75 | 0.55-0.78 |
| Far north, at least 14.5 N, against the rest | 12 | 3.379 | 352 | 5.370 | 0.63 | 0.53-0.74 | 0.51-0.76 | 0.49-0.79 |
| South against north | 48 | 7.143 | 63 | 3.750 | 1.90 | 1.65-2.22 | 1.62-2.26 | 1.50-2.45 |
| Centre against north | 253 | 5.339 | 63 | 3.750 | 1.42 | 1.28-1.60 | 1.27-1.61 | 1.23-1.70 |
| South against centre | 48 | 7.143 | 253 | 5.339 | 1.34 | 1.22-1.47 | 1.23-1.45 | 1.17-1.53 |
| West, west of 2.0 W, against the rest | 166 | 6.525 | 198 | 4.279 | 1.52 | 1.41-1.65 | 1.36-1.67 | 1.37-1.72 |
| Middle longitude, 2.0 W to 0.0, against the rest | 121 | 4.238 | 243 | 5.835 | 0.73 | 0.67-0.78 | 0.68-0.79 | 0.65-0.80 |
| East, at least 0.0 E, against the rest | 77 | 4.343 | 287 | 5.563 | 0.78 | 0.71-0.85 | 0.72-0.85 | 0.72-0.85 |
| West against east | 166 | 6.525 | 77 | 4.343 | 1.50 | 1.36-1.66 | 1.33-1.65 | 1.33-1.69 |
| **Border strip, against the interior** | 84 | 5.603 | 280 | 5.216 | 1.07 | 1.03-1.12 | 1.03-1.12 | 1.02-1.14 |
| South border strip, against the interior | 37 | 6.578 | 280 | 5.216 | 1.26 | 1.18-1.35 | 1.19-1.33 | 1.12-1.43 |
| South border strip, against the rest of the south | 37 | 6.578 | 29 | 7.030 | 0.94 | 0.87-1.01 | 0.89-1.01 | 0.87-1.00 |
| North border strip, against the interior | 19 | 3.659 | 280 | 5.216 | 0.70 | 0.62-0.79 | 0.63-0.78 | 0.57-0.84 |
| South against rest, December to February | 48 | 0.025 | 316 | 0.001 | 24.59 | 5.62-122.00 | 10.74-40.30 | 6.65-62.03 |
| North against rest, December to February | 63 | 0.000 | 301 | 0.005 | 0.00 | 0.00-0.01 | 0.00-0.01 | 0.00-0.01 |
| South border against interior, December to February | 37 | 0.019 | 280 | 0.003 | 6.89 | 2.01-12.83 | 4.56-8.65 | 2.73-9.45 |
| South against rest, March to May | 48 | 2.321 | 316 | 0.961 | 2.42 | 1.99-2.90 | 1.88-3.03 | 1.90-3.15 |
| North against rest, March to May | 63 | 0.214 | 301 | 1.334 | 0.16 | 0.10-0.23 | 0.13-0.20 | 0.10-0.21 |
| South border against interior, March to May | 37 | 2.180 | 280 | 1.078 | 2.02 | 1.76-2.33 | 1.69-2.31 | 1.68-2.46 |
| South against rest, June to August | 48 | 3.121 | 316 | 3.176 | 0.98 | 0.85-1.13 | 0.87-1.10 | 0.84-1.12 |
| North against rest, June to August | 63 | 2.796 | 301 | 3.246 | 0.86 | 0.75-0.99 | 0.78-0.95 | 0.74-1.01 |
| South border against interior, June to August | 37 | 3.014 | 280 | 3.163 | 0.95 | 0.86-1.05 | 0.89-1.03 | 0.85-1.06 |
| South against rest, September to November | 48 | 1.675 | 316 | 0.886 | 1.89 | 1.60-2.22 | 1.61-2.21 | 1.57-2.43 |
| North against rest, September to November | 63 | 0.740 | 301 | 1.043 | 0.71 | 0.58-0.85 | 0.59-0.85 | 0.53-0.86 |
| South border against interior, September to November | 37 | 1.365 | 280 | 0.973 | 1.40 | 1.25-1.57 | 1.20-1.62 | 1.19-1.70 |
| South against rest, monsoon June to September | 48 | 4.165 | 316 | 3.861 | 1.08 | 0.96-1.20 | 0.96-1.19 | 0.94-1.21 |
| North against rest, monsoon June to September | 63 | 3.438 | 301 | 3.998 | 0.86 | 0.77-0.96 | 0.78-0.95 | 0.75-0.98 |
| South border against interior, monsoon June to September | 37 | 3.914 | 280 | 3.890 | 1.01 | 0.92-1.09 | 0.92-1.08 | 0.90-1.11 |
| South against rest, peak July to August | 48 | 1.609 | 316 | 1.879 | 0.86 | 0.71-1.01 | 0.66-1.07 | 0.70-1.03 |
| North against rest, peak July to August | 63 | 1.950 | 301 | 1.821 | 1.07 | 0.90-1.26 | 0.94-1.21 | 0.93-1.21 |
| South border against interior, peak July to August | 37 | 1.621 | 280 | 1.839 | 0.88 | 0.78-0.99 | 0.75-1.02 | 0.77-0.99 |
| South against rest, shoulder May and October | 48 | 2.029 | 316 | 0.944 | 2.15 | 1.75-2.57 | 1.83-2.61 | 1.70-2.74 |
| North against rest, shoulder May and October | 63 | 0.296 | 301 | 1.253 | 0.24 | 0.17-0.31 | 0.19-0.29 | 0.19-0.31 |
| South border against interior, shoulder May and October | 37 | 1.809 | 280 | 1.048 | 1.73 | 1.50-1.98 | 1.47-1.96 | 1.44-2.01 |
| South against rest, dry November to April | 48 | 0.949 | 316 | 0.219 | 4.34 | 3.29-5.81 | 3.56-5.03 | 3.60-5.49 |
| North against rest, dry November to April | 63 | 0.016 | 301 | 0.378 | 0.04 | 0.02-0.07 | 0.02-0.06 | 0.02-0.06 |
| South border against interior, dry November to April | 37 | 0.855 | 280 | 0.277 | 3.08 | 2.51-3.85 | 2.75-3.43 | 2.76-3.62 |
| At least 450 m, against under 250 m | 5 | 9.905 | 25 | 4.945 | 2.00 | 1.68-2.37 | 1.67-2.35 | 1.67-2.40 |
| 350 to 450 m, against under 250 m | 19 | 7.639 | 25 | 4.945 | 1.54 | 1.33-1.78 | 1.37-1.73 | 1.38-1.74 |
| 250 to 350 m, against under 250 m | 311 | 5.117 | 25 | 4.945 | 1.03 | 0.92-1.16 | 0.98-1.10 | 0.94-1.14 |
| **At least 400 m, pooled, against under 400 m** | 10 | 8.433 | 350 | 5.216 | 1.62 | 1.46-1.78 | 1.40-1.82 | 1.43-1.82 |
| At least 450 m, pooled, against under 450 m | 5 | 9.905 | 355 | 5.241 | 1.89 | 1.67-2.11 | 1.63-2.14 | 1.62-2.20 |
| Banfora escarpment country, against the lower land | 16 | 8.372 | 350 | 5.216 | 1.61 | 1.46-1.74 | 1.45-1.76 | 1.41-1.84 |
| Banfora, against the rest of the south | 16 | 8.372 | 39 | 6.882 | 1.22 | 1.11-1.33 | 1.15-1.28 | 1.11-1.32 |
| Tenakourou high ground, against the lower land | 2 | 7.050 | 350 | 5.216 | 1.35 | 1.17-1.54 | 1.09-1.60 | 1.15-1.57 |
| South-west, against the rest | 48 | 7.174 | 316 | 5.020 | 1.43 | 1.31-1.56 | 1.28-1.57 | 1.26-1.62 |
| South-west, against the rest of the south | 48 | 7.174 | 14 | 7.563 | 0.95 | 0.87-1.05 | 0.87-1.02 | 0.87-1.04 |
| At least 400 m against lower, December to February | 10 | 0.020 | 350 | 0.004 | 5.43 | 1.74-16.89 | 2.69-17.03 | 2.05-21.51 |
| Banfora against lower land, December to February | 16 | 0.022 | 350 | 0.004 | 5.84 | 2.80-13.62 | 3.58-15.29 | 2.97-16.81 |
| At least 400 m against lower, March to May | 10 | 2.236 | 350 | 1.105 | 2.02 | 1.63-2.44 | 1.42-2.56 | 1.51-2.54 |
| Banfora against lower land, March to May | 16 | 2.572 | 350 | 1.105 | 2.33 | 2.00-2.72 | 1.77-2.85 | 1.84-2.86 |
| At least 400 m against lower, June to August | 10 | 4.426 | 350 | 3.137 | 1.41 | 1.22-1.62 | 1.18-1.68 | 1.21-1.61 |
| Banfora against lower land, June to August | 16 | 3.932 | 350 | 3.137 | 1.25 | 1.09-1.41 | 1.06-1.48 | 1.09-1.43 |
| At least 400 m against lower, September to November | 10 | 1.752 | 350 | 0.971 | 1.80 | 1.52-2.11 | 1.47-2.18 | 1.43-2.30 |
| Banfora against lower land, September to November | 16 | 1.846 | 350 | 0.971 | 1.90 | 1.62-2.23 | 1.57-2.27 | 1.54-2.37 |
| At least 400 m against lower, monsoon June to September | 10 | 5.532 | 350 | 3.861 | 1.43 | 1.26-1.62 | 1.27-1.61 | 1.26-1.64 |
| Banfora against lower land, monsoon June to September | 16 | 5.090 | 350 | 3.861 | 1.32 | 1.18-1.47 | 1.17-1.47 | 1.16-1.49 |
| At least 400 m against lower, peak July to August | 10 | 2.256 | 350 | 1.833 | 1.23 | 1.03-1.45 | 1.09-1.41 | 1.07-1.41 |
| Banfora against lower land, peak July to August | 16 | 1.984 | 350 | 1.833 | 1.08 | 0.92-1.26 | 0.95-1.22 | 0.95-1.21 |
| At least 400 m against lower, shoulder May and October | 10 | 2.177 | 350 | 1.056 | 2.06 | 1.73-2.46 | 1.61-2.50 | 1.57-2.55 |
| Banfora against lower land, shoulder May and October | 16 | 2.403 | 350 | 1.056 | 2.28 | 1.95-2.61 | 1.97-2.65 | 1.81-2.76 |
| At least 400 m against lower, dry November to April | 10 | 0.725 | 350 | 0.299 | 2.42 | 1.66-3.48 | 1.56-3.27 | 1.52-3.58 |
| Banfora against lower land, dry November to April | 16 | 0.879 | 350 | 0.299 | 2.94 | 2.26-3.83 | 2.22-3.68 | 2.25-3.93 |
| Kompienga country, against the rest | 6 | 4.460 | 358 | 5.320 | 0.84 | 0.71-1.00 | 0.70-0.97 | 0.71-0.98 |
| Bagre country, against the rest | 8 | 4.872 | 356 | 5.315 | 0.92 | 0.79-1.06 | 0.84-1.00 | 0.79-1.05 |
| **Volta lakes pooled, against the rest** | 14 | 4.695 | 350 | 5.330 | 0.88 | 0.78-0.99 | 0.80-0.97 | 0.78-0.99 |
| Volta lakes pooled, against the rest of the centre | 14 | 4.695 | 239 | 5.377 | 0.87 | 0.77-0.98 | 0.78-0.97 | 0.77-0.99 |
| Eastern Volta country, against the rest | 45 | 4.945 | 319 | 5.356 | 0.92 | 0.83-1.03 | 0.85-1.01 | 0.85-1.01 |
| Volta lakes against rest, December to February | 14 | 0.000 | 350 | 0.004 | 0.00 | 0.00-0.00 | 0.00-0.00 | 0.00-0.00 |
| Volta lakes against rest, March to May | 14 | 1.363 | 350 | 1.133 | 1.20 | 0.90-1.58 | 0.91-1.61 | 0.92-1.52 |
| Volta lakes against rest, June to August | 14 | 2.622 | 350 | 3.190 | 0.82 | 0.70-0.96 | 0.72-0.92 | 0.70-0.95 |
| Volta lakes against rest, September to November | 14 | 0.710 | 350 | 1.002 | 0.71 | 0.56-0.87 | 0.64-0.79 | 0.63-0.81 |
| Volta lakes against rest, monsoon June to September | 14 | 3.118 | 350 | 3.933 | 0.79 | 0.69-0.90 | 0.72-0.86 | 0.69-0.90 |
| Volta lakes against rest, peak July to August | 14 | 1.569 | 350 | 1.854 | 0.85 | 0.70-1.00 | 0.75-0.95 | 0.72-0.99 |
| Volta lakes against rest, shoulder May and October | 14 | 1.211 | 350 | 1.083 | 1.12 | 0.81-1.45 | 0.91-1.41 | 0.88-1.39 |
| Volta lakes against rest, dry November to April | 14 | 0.366 | 350 | 0.314 | 1.17 | 0.66-1.81 | 0.66-1.85 | 0.54-1.77 |
| Ouagadougou country, against the rest | 7 | 4.613 | 357 | 5.319 | 0.87 | 0.76-0.98 | 0.78-0.95 | 0.76-0.97 |
| Bobo-Dioulasso country, against the rest | 7 | 6.828 | 357 | 5.275 | 1.29 | 1.16-1.45 | 1.13-1.49 | 1.14-1.47 |

## The same comparisons in the second network (WGLC, `second.py`)

| Comparison | Cells | FLASHMAP 2019-2025 | Range, years | WGLC same cells and years | Range, years | WGLC 2010-2025 | Range, years |
|---|---|---|---|---|---|---|---|
| South of 11.0 N against rest | 48 | 1.42 | 1.30-1.55 | 1.73 | 1.57-1.90 | 1.71 | 1.60-1.81 |
| Deep south against rest | 27 | 1.28 | 1.19-1.36 | 1.61 | 1.43-1.80 | 1.64 | 1.52-1.76 |
| Centre against rest | 253 | 1.02 | 0.97-1.08 | 0.98 | 0.92-1.05 | 0.99 | 0.95-1.05 |
| Sahel north against rest | 63 | 0.67 | 0.59-0.75 | 0.53 | 0.46-0.61 | 0.53 | 0.47-0.58 |
| Far north against rest | 12 | 0.63 | 0.51-0.77 | 0.50 | 0.40-0.59 | 0.44 | 0.37-0.51 |
| South against north | 48 | 1.90 | 1.62-2.25 | 2.73 | 2.28-3.22 | 2.72 | 2.39-3.08 |
| West against east | 166 | 1.50 | 1.33-1.66 | 1.78 | 1.49-2.08 | 1.66 | 1.50-1.83 |
| Border strip against interior | 84 | 1.07 | 1.03-1.12 | 1.11 | 1.06-1.17 | 1.11 | 1.08-1.15 |
| South border strip against interior | 37 | 1.26 | 1.19-1.33 | 1.42 | 1.33-1.49 | 1.45 | 1.38-1.53 |
| South border strip against rest of south | 37 | 0.94 | 0.89-1.01 | 0.89 | 0.83-0.96 | 0.92 | 0.88-0.98 |
| At least 400 m against lower | 10 | 1.62 | 1.40-1.81 | 1.60 | 1.47-1.76 | 1.50 | 1.41-1.60 |
| At least 450 m against under 450 m | 5 | 1.89 | 1.63-2.13 | 1.94 | 1.76-2.17 | 1.77 | 1.62-1.92 |
| Banfora against lower land | 16 | 1.61 | 1.45-1.76 | 1.75 | 1.60-1.92 | 1.68 | 1.58-1.79 |
| Banfora against rest of south | 16 | 1.22 | 1.15-1.28 | 1.11 | 1.07-1.16 | 1.08 | 1.04-1.12 |
| Tenakourou against lower land | 2 | 1.35 | 1.09-1.58 | 1.33 | 1.16-1.49 | 1.39 | 1.26-1.49 |
| South-west against rest | 48 | 1.43 | 1.29-1.56 | 1.72 | 1.52-1.93 | 1.67 | 1.54-1.80 |
| Kompienga country against rest | 6 | 0.84 | 0.69-0.97 | 0.87 | 0.70-1.03 | 0.95 | 0.84-1.06 |
| Bagre country against rest | 8 | 0.92 | 0.84-1.00 | 0.84 | 0.78-0.92 | 0.92 | 0.85-1.01 |
| Volta lakes pooled against rest | 14 | 0.88 | 0.80-0.97 | 0.85 | 0.76-0.94 | 0.93 | 0.86-1.02 |
| Eastern Volta against rest | 45 | 0.92 | 0.85-1.01 | 0.86 | 0.78-0.96 | 0.90 | 0.85-0.96 |
| Ouagadougou country against rest | 7 | 0.87 | 0.77-0.95 | 0.88 | 0.79-0.96 | 0.86 | 0.79-0.92 |
| Bobo-Dioulasso country against rest | 7 | 1.29 | 1.12-1.48 | 1.41 | 1.28-1.54 | 1.35 | 1.24-1.45 |

Season and band repeats in both networks, from `second.py`:

```
season South against rest, December to February: FLASHMAP 24.59 (10.73-39.88) | WGLC 21.05 (10.45-26.76)
season South against rest, March to May: FLASHMAP 2.42 (1.88-3.05) | WGLC 2.66 (2.24-3.06)
season South against rest, June to August: FLASHMAP 0.98 (0.85-1.09) | WGLC 1.13 (0.93-1.34)
season South against rest, September to November: FLASHMAP 1.89 (1.60-2.22) | WGLC 2.17 (1.72-2.72)
season South against rest, monsoon June to September: FLASHMAP 1.08 (0.96-1.19) | WGLC 1.19 (1.00-1.40)
season South against rest, peak July to August: FLASHMAP 0.86 (0.66-1.07) | WGLC 0.92 (0.76-1.14)
season South against rest, shoulder May and October: FLASHMAP 2.15 (1.83-2.60) | WGLC 2.48 (2.13-2.81)
season South against rest, dry November to April: FLASHMAP 4.34 (3.61-5.04) | WGLC 4.10 (3.52-5.29)
season North against rest, December to February: FLASHMAP 0.00 (0.00-0.01) | WGLC 0.00 (0.00-0.00)
season North against rest, March to May: FLASHMAP 0.16 (0.12-0.20) | WGLC 0.13 (0.11-0.15)
season North against rest, June to August: FLASHMAP 0.86 (0.78-0.95) | WGLC 0.78 (0.69-0.89)
season North against rest, September to November: FLASHMAP 0.71 (0.58-0.84) | WGLC 0.56 (0.43-0.68)
season North against rest, monsoon June to September: FLASHMAP 0.86 (0.78-0.95) | WGLC 0.77 (0.68-0.87)
season North against rest, peak July to August: FLASHMAP 1.07 (0.95-1.20) | WGLC 0.99 (0.82-1.12)
season North against rest, shoulder May and October: FLASHMAP 0.24 (0.19-0.29) | WGLC 0.21 (0.16-0.28)
season North against rest, dry November to April: FLASHMAP 0.04 (0.02-0.06) | WGLC 0.03 (0.01-0.05)
season South border against interior, December to February: FLASHMAP 6.89 (4.64-8.53) | WGLC 6.18 (4.32-9.61)
season South border against interior, March to May: FLASHMAP 2.02 (1.69-2.33) | WGLC 2.00 (1.78-2.19)
season South border against interior, June to August: FLASHMAP 0.95 (0.89-1.03) | WGLC 1.03 (0.94-1.14)
season South border against interior, September to November: FLASHMAP 1.40 (1.19-1.62) | WGLC 1.56 (1.33-1.88)
season South border against interior, monsoon June to September: FLASHMAP 1.01 (0.92-1.08) | WGLC 1.07 (0.97-1.19)
season South border against interior, peak July to August: FLASHMAP 0.88 (0.76-1.03) | WGLC 0.93 (0.80-1.11)
season South border against interior, shoulder May and October: FLASHMAP 1.73 (1.46-1.97) | WGLC 1.84 (1.57-2.08)
season South border against interior, dry November to April: FLASHMAP 3.08 (2.76-3.43) | WGLC 2.59 (2.05-3.47)
season At least 400 m against lower, December to February: FLASHMAP 5.43 (2.62-16.81) | WGLC 6.01 (3.12-17.16)
season At least 400 m against lower, March to May: FLASHMAP 2.02 (1.41-2.55) | WGLC 1.92 (1.48-2.34)
season At least 400 m against lower, June to August: FLASHMAP 1.41 (1.18-1.67) | WGLC 1.34 (1.15-1.57)
season At least 400 m against lower, September to November: FLASHMAP 1.80 (1.47-2.19) | WGLC 1.77 (1.56-2.08)
season At least 400 m against lower, monsoon June to September: FLASHMAP 1.43 (1.27-1.61) | WGLC 1.33 (1.19-1.51)
season At least 400 m against lower, peak July to August: FLASHMAP 1.23 (1.09-1.40) | WGLC 1.20 (1.05-1.39)
season At least 400 m against lower, shoulder May and October: FLASHMAP 2.06 (1.61-2.46) | WGLC 1.99 (1.69-2.30)
season At least 400 m against lower, dry November to April: FLASHMAP 2.42 (1.58-3.30) | WGLC 2.32 (1.53-3.12)
season Banfora against lower land, December to February: FLASHMAP 5.84 (3.53-15.75) | WGLC 6.06 (3.12-17.62)
season Banfora against lower land, March to May: FLASHMAP 2.33 (1.79-2.82) | WGLC 2.38 (1.99-2.76)
season Banfora against lower land, June to August: FLASHMAP 1.25 (1.07-1.48) | WGLC 1.31 (1.07-1.58)
season Banfora against lower land, September to November: FLASHMAP 1.90 (1.57-2.26) | WGLC 1.96 (1.65-2.36)
season Banfora against lower land, monsoon June to September: FLASHMAP 1.32 (1.18-1.48) | WGLC 1.32 (1.13-1.54)
season Banfora against lower land, peak July to August: FLASHMAP 1.08 (0.95-1.22) | WGLC 1.13 (0.96-1.34)
season Banfora against lower land, shoulder May and October: FLASHMAP 2.28 (1.97-2.64) | WGLC 2.40 (2.13-2.69)
season Banfora against lower land, dry November to April: FLASHMAP 2.94 (2.23-3.68) | WGLC 2.86 (2.31-3.61)
season Volta lakes against rest, December to February: FLASHMAP 0.00 (0.00-0.00) | WGLC 0.00 (0.00-0.00)
season Volta lakes against rest, March to May: FLASHMAP 1.20 (0.91-1.58) | WGLC 1.03 (0.80-1.23)
season Volta lakes against rest, June to August: FLASHMAP 0.82 (0.73-0.92) | WGLC 0.77 (0.68-0.86)
season Volta lakes against rest, September to November: FLASHMAP 0.71 (0.63-0.80) | WGLC 0.79 (0.63-0.90)
season Volta lakes against rest, monsoon June to September: FLASHMAP 0.79 (0.72-0.86) | WGLC 0.76 (0.68-0.84)
season Volta lakes against rest, peak July to August: FLASHMAP 0.85 (0.74-0.95) | WGLC 0.75 (0.67-0.83)
season Volta lakes against rest, shoulder May and October: FLASHMAP 1.12 (0.91-1.40) | WGLC 1.06 (0.91-1.20)
season Volta lakes against rest, dry November to April: FLASHMAP 1.17 (0.67-1.87) | WGLC 0.87 (0.49-1.29)
band 250 to 350 m against under 250 m: FLASHMAP 1.03 (0.98-1.10) | WGLC 1.08 (0.97-1.19) | cells 311
band 350 to 450 m against under 250 m: FLASHMAP 1.54 (1.37-1.73) | WGLC 1.72 (1.40-2.13) | cells 19
band At least 450 m against under 250 m: FLASHMAP 2.00 (1.65-2.34) | WGLC 2.15 (1.80-2.61) | cells 5
```

## Pooled against mean of yearly ratios, sensitivity, chance and fakes

```
sensitivity south against rest 2019-2022: pooled 1.44
sensitivity south against rest 2023-2025: pooled 1.40
sensitivity north against rest 2019-2022: pooled 0.65
sensitivity north against rest 2023-2025: pooled 0.69
sensitivity south against north 2019-2022: pooled 1.97
sensitivity south against north 2023-2025: pooled 1.82
sensitivity border against interior 2019-2022: pooled 1.08
sensitivity border against interior 2023-2025: pooled 1.07
sensitivity south border against interior 2019-2022: pooled 1.30
sensitivity south border against interior 2023-2025: pooled 1.20
sensitivity high against lower 2019-2022: pooled 1.55
sensitivity high against lower 2023-2025: pooled 1.71
sensitivity Banfora against lower 2019-2022: pooled 1.57
sensitivity Banfora against lower 2023-2025: pooled 1.65
sensitivity Banfora against rest of south 2019-2022: pooled 1.17
sensitivity Banfora against rest of south 2023-2025: pooled 1.28
sensitivity Tenakourou against lower 2019-2022: pooled 1.26
sensitivity Tenakourou against lower 2023-2025: pooled 1.48
sensitivity southwest against rest 2019-2022: pooled 1.41
sensitivity southwest against rest 2023-2025: pooled 1.45
sensitivity lakes against rest 2019-2022: pooled 0.96
sensitivity lakes against rest 2023-2025: pooled 0.78
sensitivity Volta east against rest 2019-2022: pooled 1.00
sensitivity Volta east against rest 2023-2025: pooled 0.83
sensitivity west against east 2019-2022: pooled 1.40
sensitivity west against east 2023-2025: pooled 1.66
sensitivity Ouagadougou against rest 2019-2022: pooled 0.83
sensitivity Ouagadougou against rest 2023-2025: pooled 0.92
sensitivity Bobo against rest 2019-2022: pooled 1.35
sensitivity Bobo against rest 2023-2025: pooled 1.22
sensitivity south against rest west, centre under 2.0 W: pooled 1.14 | cells 48 against 118
sensitivity north against rest west, centre under 2.0 W: pooled 0.69 | cells 12 against 154
sensitivity north against rest east, centre at least 2.0 W: pooled 0.78 | cells 51 against 147
sensitivity south against north west, centre under 2.0 W: pooled 1.54 | cells 48 against 12
sensitivity border against interior south, centre under 11.0 N: pooled 1.04 | cells 19 against 29
sensitivity border against interior centre, 11.0 to 13.5 N: pooled 1.08 | cells 46 against 207
sensitivity border against interior north, centre at least 13.5 N: pooled 0.97 | cells 19 against 44
sensitivity border against interior west, centre under 2.0 W: pooled 1.06 | cells 42 against 124
sensitivity border against interior east, centre at least 2.0 W: pooled 1.03 | cells 42 against 156
sensitivity south border against interior south, centre under 11.0 N: pooled 1.04 | cells 19 against 29
sensitivity south border against interior centre, 11.0 to 13.5 N: pooled 1.10 | cells 18 against 207
sensitivity south border against interior west, centre under 2.0 W: pooled 1.14 | cells 24 against 124
sensitivity south border against interior east, centre at least 2.0 W: pooled 1.22 | cells 13 against 156
sensitivity high against lower south, centre under 11.0 N: pooled 1.29 | cells 4 against 43
sensitivity high against lower centre, 11.0 to 13.5 N: pooled 1.52 | cells 6 against 244
sensitivity high against lower west, centre under 2.0 W: pooled 1.32 | cells 10 against 155
sensitivity Banfora against lower south, centre under 11.0 N: pooled 1.18 | cells 9 against 43
sensitivity Banfora against lower centre, 11.0 to 13.5 N: pooled 1.61 | cells 7 against 244
sensitivity Banfora against lower west, centre under 2.0 W: pooled 1.31 | cells 16 against 155
sensitivity Banfora against rest of south south, centre under 11.0 N: pooled 1.20 | cells 9 against 39
sensitivity Banfora against rest of south west, centre under 2.0 W: pooled 1.22 | cells 16 against 39
sensitivity Tenakourou against lower south, centre under 11.0 N: pooled 1.01 | cells 2 against 43
sensitivity Tenakourou against lower west, centre under 2.0 W: pooled 1.10 | cells 2 against 155
sensitivity southwest against rest south, centre under 11.0 N: pooled 0.92 | cells 34 against 14
sensitivity southwest against rest centre, 11.0 to 13.5 N: pooled 1.47 | cells 14 against 239
sensitivity southwest against rest west, centre under 2.0 W: pooled 1.15 | cells 48 against 118
south against rest cells 48 | pooled 1.42 | mean of yearly ratios 1.43 | years above 1: 7 of 7 | yearly ratios 1.59 1.76 1.21 1.24 1.35 1.49 1.37
north against rest cells 63 | pooled 0.67 | mean of yearly ratios 0.67 | years above 1: 0 of 7 | yearly ratios 0.51 0.63 0.61 0.87 0.68 0.65 0.75
south against north cells 48 | pooled 1.90 | mean of yearly ratios 1.95 | years above 1: 7 of 7 | yearly ratios 2.65 2.38 1.78 1.35 1.80 2.02 1.67
border against interior cells 84 | pooled 1.07 | mean of yearly ratios 1.08 | years above 1: 6 of 7 | yearly ratios 1.06 1.10 1.13 1.04 0.97 1.18 1.08
south border against interior cells 37 | pooled 1.26 | mean of yearly ratios 1.27 | years above 1: 7 of 7 | yearly ratios 1.32 1.45 1.32 1.15 1.12 1.31 1.20
high against lower cells 10 | pooled 1.62 | mean of yearly ratios 1.62 | years above 1: 7 of 7 | yearly ratios 1.88 1.89 1.24 1.17 1.59 1.92 1.64
Banfora against lower cells 16 | pooled 1.61 | mean of yearly ratios 1.60 | years above 1: 7 of 7 | yearly ratios 1.86 1.72 1.36 1.31 1.56 1.85 1.57
Banfora against rest of south cells 16 | pooled 1.22 | mean of yearly ratios 1.21 | years above 1: 7 of 7 | yearly ratios 1.27 1.07 1.22 1.10 1.25 1.36 1.23
Tenakourou against lower cells 2 | pooled 1.35 | mean of yearly ratios 1.36 | years above 1: 5 of 7 | yearly ratios 1.60 1.71 0.81 0.91 1.15 1.59 1.71
southwest against rest cells 48 | pooled 1.43 | mean of yearly ratios 1.43 | years above 1: 7 of 7 | yearly ratios 1.69 1.60 1.11 1.24 1.40 1.55 1.42
lakes against rest cells 14 | pooled 0.88 | mean of yearly ratios 0.88 | years above 1: 1 of 7 | yearly ratios 0.83 0.97 1.00 1.07 0.82 0.68 0.82
Volta east against rest cells 45 | pooled 0.92 | mean of yearly ratios 0.92 | years above 1: 2 of 7 | yearly ratios 0.94 0.88 1.10 1.06 0.78 0.87 0.83
west against east cells 166 | pooled 1.50 | mean of yearly ratios 1.51 | years above 1: 7 of 7 | yearly ratios 1.64 1.56 1.22 1.19 1.74 1.55 1.70
Ouagadougou against rest cells 7 | pooled 0.87 | mean of yearly ratios 0.86 | years above 1: 1 of 7 | yearly ratios 0.83 0.67 0.85 0.93 1.05 0.72 0.97
Bobo against rest cells 7 | pooled 1.29 | mean of yearly ratios 1.28 | years above 1: 6 of 7 | yearly ratios 1.72 1.41 0.94 1.22 1.28 1.25 1.14
chance Banfora outline against the rest: real 1.62 | 126 other places: middle 0.85, 95 % range 0.67 to 1.42, maximum 1.52 | as high as the real one: 0 | as low: 126
chance Volta lakes outline against the rest: real 0.88 | 157 other places: middle 0.91, 95 % range 0.69 to 1.48, maximum 1.58 | as high as the real one: 89 | as low: 68
chance south outline against the rest: real 1.42 | 67 other places: middle 0.85, 95 % range 0.70 to 1.17, maximum 1.22 | as high as the real one: 0 | as low: 67
chance north outline against the rest: real 0.67 | 68 other places: middle 0.88, 95 % range 0.73 to 1.20, maximum 1.25 | as high as the real one: 68 | as low: 0
chance Ouagadougou outline against the rest: real 0.87 | 264 other places: middle 0.93, 95 % range 0.61 to 1.45, maximum 1.77 | as high as the real one: 157 | as low: 107
chance Bobo-Dioulasso outline against the rest: real 1.29 | 264 other places: middle 0.92, 95 % range 0.61 to 1.45, maximum 1.77 | as high as the real one: 42 | as low: 222
fake high grounds, from the cells under 400 m: real 1.62 | 2000 sets: middle 0.98, 95 % range 0.83 to 1.17, maximum 1.25 | as high as the real one: 0 | as low: 2000
fake Banfora sets, elevation matched, from all the land: real 1.62 | 2000 sets: middle 1.62, 95 % range 1.54 to 1.68, maximum 1.72 | as high as the real one: 882 | as low: 1118
fake lakes sets, elevation matched, from all the land: real 0.88 | 2000 sets: middle 0.94, 95 % range 0.84 to 1.06, maximum 1.13 | as high as the real one: 1773 | as low: 227
fake south sets, broad elevation matched, from the rest of the land: real 1.42 | 2000 sets: middle 1.01, 95 % range 0.94 to 1.09, maximum 1.13 | as high as the real one: 0 | as low: 2000
fake north sets, broad elevation matched, from the rest of the land: real 0.67 | 2000 sets: middle 1.06, 95 % range 0.99 to 1.12, maximum 1.17 | as high as the real one: 2000 | as low: 0
```

Moved outlines, read plainly: the Banfora outline moved to its 126 other places inside Burkina Faso reaches a 95 % range of 0.67 to 1.42 with a maximum of 1.52, below the real 1.62 in all 126 places; the south outline's 67 other places reach 0.70 to 1.17, maximum 1.22, below the real 1.42; the north outline's 68 other places reach 0.73 to 1.20, maximum 1.25, all above the real 0.67. The lakes outline's 157 other places reach 0.69 to 1.48, maximum 1.58, with 89 as high as the real 0.88 and 68 as low - an ordinary patch of country. The city outlines are ordinary patches too (Ouagadougou 157 of 264 places as high, Bobo-Dioulasso 42 of 264). Fake high grounds drawn from the lower land reach 0.83 to 1.17, maximum 1.25, none as high as the real 1.62 in 2,000 sets; fake south sets reach at most 1.13 and fake north sets at least 0.99, so neither step is an elevation artefact.

## Power framing, recomputed

```
power south against rest: counted 1824221 | at parity 1283121 | at Mali's south-to-Sahel step 2.25: 2887023
power north against rest: counted 1239610 | at parity 1860423 | at parity 1.0: 1860423
power high ground against lower: counted 447368 | at parity 276688 | at Niger's Air mountains 1.5: 415032
power Banfora against lower land: counted 711640 | at parity 443382 | at Niger's Air mountains 1.5: 665072
power Volta lakes against rest: counted 348510 | at parity 395649 | at Mali's Inner Niger Delta 1.05: 415432
power Volta lakes against rest, Air ratio: counted 348510 | at parity 395649 | at Niger's Air mountains 1.5: 593474
power south border against interior: counted 1293959 | at parity 1025996 | at parity 1.0: 1025996
```

At Mali's south-to-Sahel step (2.25, from its 10-11 N and 14-15 N bands) the south would hold about 2,887,023 strokes; it holds 1,824,221, so Burkina Faso's own step, over its shorter north-south run, is gentler than Mali's full Sahara-to-south step. At Niger's Aïr ratio (1.50) the high ground would hold about 415,032; it holds 447,368, so a modest-relief effect of Aïr size is not ruled out - it is about what is seen. The north holds 1,239,610 against about 1,860,423 at parity with the rest.

FLASHMAP's copied day (2 October 2022 repeating 1 October, noted in AGENTS.md) is in these cells at most about 0.01 % of the strokes and cannot move the pattern.

FLASHMAP: Vrije Universiteit Amsterdam and University of East Anglia, CC BY 4.0 in the record and file, CC BY-SA badge in its README, stricter share-alike reading followed, https://zenodo.org/records/18925362 . WGLC: Kaplan and Lau, CC BY-SA 4.0 followed, https://zenodo.org/records/20277101 . Elevation: Copernicus DEM GLO-90, ESA. Borders: Natural Earth, public domain.
