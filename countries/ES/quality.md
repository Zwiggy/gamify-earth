# Spain: how good is the data?
Checked 2026-12-28. The map covers the whole country, from a world grid: ground strokes per day and 0.25 degree cell (FLASHMAP, from Vaisala's GLD360 network), 2019-2025. Spain's own network (AEMET) is not open for the whole country, but its flashes for one region, Andalusia, are (`andalusia.py`). So here a world grid can be judged against a national network, in a sixth of the country. A second world grid, WGLC (WWLLN network), was also tried. `check.py` does the comparisons.

- **In Andalusia the grid agrees with Spain's own network.** On 133 quarter-degree cells well inside the region, 2019-2025, the grid and AEMET's ground flashes correlate 0.83 over the cells and 0.92 over the 84 months. No day has more than 300 strokes in the grid and none in AEMET's files, or more than 200 flashes in AEMET's files and none in the grid. February 2020 is empty in both.
- **The other world grid is worse, which is why it is not the map.** WGLC correlates 0.60 with AEMET over the same cells and 0.79 over the months. Over all of Spain it has a quarter of this grid's strokes (0.15 to 0.41 by year), and its share swings with the calendar month, from 0.18 in August to 0.66 in December, as it does in Venezuela and the Congo. The two world grids still agree on the broad pattern of the country (correlation 0.94): most in the north-east, least in the west.
- **The scale cannot be pinned down.** The grid has 0.97 ground strokes per km² per year over Spain. In Andalusia it has 0.7 to 1.9 strokes for each of AEMET's ground flashes, changing from year to year, and AEMET's own counting changed in 2021 (below). Neither can be called the truth.
- **Years cannot be compared.** Ground strokes per km² over Spain: 0.76 in 2019, 0.58 in 2020, 1.01 in 2021, 0.64 in 2022, 1.09, 1.19 and 1.49 in 2023-2025. AEMET's ground flashes in Andalusia do not rise like that (27,000 in 2019 and 33,000 in 2025, with 20,000 to 37,000 between), so part of the rise is the network finding more.
- **The west may be too dark.** Inside Andalusia, AEMET has 1.27 times as many flashes per km² west of 6 W as east of 3.5 W; WGLC says 1.10; this grid says 0.77. Two networks against one. If the same holds further north, Extremadura and the west are darker on the map than they should be. This could not be checked outside Andalusia.
- **Coarse.** A source cell is about 28 by 21 km. Shared out on this project's grid the map shows blocks of two or three cells. Nothing can be said about single towns, hills or coasts.
- **Seven years.** 2019-2025. One storm day can hold 79,000 strokes (1 September 2021), a tenth of a year, so single bright blocks may be single storms.
- **The Canary Islands are nearly empty, and that may be right.** 10 cells, 2,125 strokes in seven years, 0.04 per km² per year. They fall below the map's scale and look black.
- **Not cut short.** The file is 2,187,188,969 bytes and its MD5 sum matches the one Zenodo lists. All 2,557 days are there. The counts are whole numbers. 904 days have no stroke anywhere in Spain, 167 of them from June to September; in Andalusia no such day is contradicted by AEMET, elsewhere they could not be checked.
- **Days are UTC days.** AEMET's times fit the grid's days best with no shift of the clock (daily correlation 0.80, lower for every shift of an hour or more).
- **No positions, no times of day, no currents** are used. The file also holds mean peak currents per cell, not used here.

**About the Andalusian flashes used for the check and the test** (AEMET through REDIAM, 2000-2026, 2,420,134 records):
- Each record is a flash with a number of strokes. From 2018 there is also peak current, an error ellipse and a mark for cloud flashes. The data model says every record is a flash to ground. That stopped being true: cloud flashes are 59 of 86,266 in 2018, 27,356 of 50,207 in 2021 and 234,576 of 268,340 in 2026. The yearly table files and the web service have no mark, so from 2021 they mix the two. `andalusia.py` takes the mark from the text files.
- **2001 is cut off** at 65,535 records, the row limit of an old spreadsheet: nothing after 12 October.
- Strokes per ground flash: 2.0 to 3.4 until 2020, then 1.4 to 1.6 in 2021-2025 and 3.9 in 2026. The grouping of strokes into flashes changed, so flash counts before and after 2021 are not the same thing.
- Stated position error (long half-axis), ground flashes: median 0.5 to 0.6 km in 2018-2020, 0.3 km from 2022. A fifth are above 2 km in 2018-2020, a twentieth in 2026. Before 2018 no error is given.
- The same flash listed twice (same second, same place): 0 to 80 a year until 2016, except 1,170 in 2001; 100 to 950 a year since 2017. Under 0.6 % in every year but 2001 (1.8 %).
- Files up to 2015 cover a rectangle, 35.9-38.8 N, 7.6-1.6 W; from 2016 they are cut to Andalusia's outline.
- In 2018 a hundred records are in a different order in the two files; `andalusia.py` matches on time and place, and every record finds its partner.

**A second map, by another player.** amsalejandro27 lit Spain first, in [pull request #15](https://github.com/esaruoho/gamify-earth/pull/15), from WGLC's long-term average (May to October). It is kept whole in [second-map](second-map/quality.md). Its pattern agrees with this map (correlation 0.90 over the shared cells). It also tried a mast test and reported plainly that cells of about 95 km² cannot show masts.

**Not checked:** how many strokes either network misses, and the grid outside Andalusia against any national data.

AEMET and Junta de Andalucía (REDIAM), CC BY 4.0, https://portalrediam.cica.es/geonetwork/static/api/records/43b161c4-7323-4433-a156-d6ecd94477ee . WGLC: Kaplan and Lau, CC BY-SA 4.0, https://doi.org/10.5281/zenodo.20277101 .
