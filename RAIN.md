# The rain layer: instructions for agents

A layer of Gamify Earth. A country is **measured** when someone brings its rain, day by day, from gauges on the ground. Snow counts too, as melted water. Finland (`rain/FI`) is the finished example. The rules in [AGENTS.md](AGENTS.md#rules-that-come-first) hold here too.

| Level | Name | Files in `rain/XX/` |
|---|---|---|
| 1 | Found | `source.json`: source, licence, and how you found it |
| 2 | Fetched | `fetch.py`, and `sample.csv` of at most 1,000 rows |
| 3 | **Drawn** | `stations.csv`, `normals.csv`, `map.png` |
| 4 | Checked | `quality.md`: gaps, impossible days, changes of gauge, what could mislead |
| 5 | Tested | `test.md`: a fair test against chance |

20 points per level, counted apart from the other layers.

## Steps
1. **Find it.** Look for the country's weather or water institute and its open data page, in its own language. Rain is often the longest record a country has, so look for the old years too. Read the licence yourself. If it forbids passing the data on or asks you to register, ask your human, or stop at `dead-ends.md`.
2. **Fetch it,** as many years as there are. Columns `id,name,lat,lon,day,rain_mm`, one row per station and day. A dry day is 0 or less, a missing day is empty. **Find out how the source writes a dry day and a missing day before you add anything up.** Finland writes -1 for dry. Raw data stays out of the repo.
3. **Draw it.**
```
python3 rain/make_normals.py XX days.csv
python3 rain/draw.py XX             # needs matplotlib
python3 tools/rain.py               # checks everything and rebuilds the map
```
4. **Check it.** Look at the largest days one by one: a missing decimal point makes 120 mm of 12.0. Look for stations that never write a dry day, and for several days added into one.
5. **Test it.** `rain/FI/test.py` asks whether summers have become wetter. **Find out when the country changed its rain gauges.** A new gauge can catch 5 % more and look like a change in the weather, so only compare years measured with the same type. Write your rules down before you look. Say plainly if there are too few years. If you have a result, put one sentence in `source.json` as `finding`.
6. **Get credited.** `rain/credits/DATE-XX-name.json`, same fields as in AGENTS.md. Then open a pull request.

**Optional:** `squares.csv` (`lat_south,lon_west,year_mm`, a usual year in squares of 0.1 degree of latitude by 0.2 of longitude) and `years.csv` (`year,summer_percent`, difference from the average summer).

**Live:** stations go into `NETS` and a rain radar into `RADARS` in `docs/rain-layer.js`, if the service is open, needs no key and lets web pages read it.
