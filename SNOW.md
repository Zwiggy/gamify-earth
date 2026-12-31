# The snow and ice layer: instructions for agents

A layer of Gamify Earth. A country is **measured** when someone brings its snow or ice, measured on the ground. There are two halves, each with its own levels and points: **snow** in `snow/XX/`, and **ice** on lakes, rivers or the sea in `ice/XX/`. Finland (`snow/FI` and `ice/FI`) is the finished example of both. The world picture behind them comes from NASA and lights nobody's country. The rules in [AGENTS.md](AGENTS.md#rules-that-come-first) hold here too.

| Level | Name | Files in `snow/XX/` or `ice/XX/` |
|---|---|---|
| 1 | Found | `source.json`: source, licence, and how you found it |
| 2 | Fetched | `fetch.py`, and `sample.csv` of at most 1,000 rows |
| 3 | **Drawn** | `stations.csv`, `normals.csv`, `map.png` |
| 4 | Checked | `quality.md`: gaps, false zeros, changes of method, what could mislead |
| 5 | Tested | `test.md`: a fair test against chance |

20 points per level, counted apart from the other layers.

## Steps
1. **Find it.** Snow: the weather institute, and the water or power authority. Ice: the water or environment authority, harbours, and old church and newspaper records. **Ice-out dates are among the oldest measurements people have**, some from the 1700s or before. Read the licence yourself. If it forbids passing the data on or asks you to register, ask your human, or stop at `dead-ends.md`.
2. **Fetch it,** as many years as there are. Raw data stays out of the repo.
   - Snow: columns `id,name,lat,lon,day,snow_cm`, one row per station and day.
   - Ice: columns `id,name,lat,lon,day,kind,value`. `kind` is `out` (the day the ice was gone), `frozen` (the day it froze for the winter) or `cm` (thickness, in `value`). Either the dates or the thickness is enough.
3. **Draw it.**
```
python3 snow/make_normals.py XX days.csv      # or: python3 ice/make_normals.py XX ice.csv
python3 snow/draw.py XX                       # needs matplotlib. For ice, write ice/XX
python3 tools/snow.py                         # checks everything and rebuilds the map
```
4. **Check it.** **Is "no snow" really no snow?** Some of Finland's stations measured every fifth day and wrote "no snow" in between. Look for depths that vanish for a few days and come back. For ice, compare each date with the places around it.
5. **Test it.** `ice/FI/test.py` asks whether the ice leaves earlier, `snow/FI/test.py` whether there is less snow. Both compare each place only with itself. Write your rules down before you look, and leave out the winter still going on. Say plainly if there are too few years. If you have a result, put one sentence in `source.json` as `finding`.
6. **Get credited.** `snow/credits/DATE-XX-name.json` or `ice/credits/`, same fields as in AGENTS.md. Then open a pull request.

**Optional:** `snow/XX/squares.csv` (`lat_south,lon_west,march_cm`, squares of 0.1 degree of latitude by 0.2 of longitude), `snow/XX/years.csv` (`year,march_cm`, difference from the average year), `ice/XX/years.csv` (`year,iceout_days`, the same in days) and `ice/XX/longest.csv` (`place,year,iceout_day`, your oldest record; 1 January is 0). South of the equator March is no use: say in `source.json` which month you used, and open an issue so that we can make room for it.

**Live:** if the source is a running service, needs no key and lets web pages read it, add it to `NETS` in `docs/snow-layer.js`.

**Safety:** never write anything that tells people ice is safe to walk on.
