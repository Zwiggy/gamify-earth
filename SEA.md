# The water temperature layer: instructions for agents

A layer of Gamify Earth. A country is **measured** when someone brings its open water temperatures. There are two halves, each with its own levels and points: **the sea** in `sea/XX/` (buoys, tide stations, ships, hand samples), and **lakes and rivers** in `lakes/XX/`. No coast? Bring the lakes and rivers. Finland (`sea/FI` and `lakes/FI`) is the finished example of both. The rules in [AGENTS.md](AGENTS.md#rules-that-come-first) hold here too.

| Level | Name | Files in `sea/XX/` or `lakes/XX/` |
|---|---|---|
| 1 | Found | `source.json`: source, licence, and how you found it |
| 2 | Fetched | `fetch.py`, and `sample.csv` of at most 1,000 rows |
| 3 | **Drawn** | `stations.csv`, `normals.csv`, `map.png` |
| 4 | Checked | `quality.md`: gaps, stuck sensors, buoys on land, what could mislead |
| 5 | Tested | `test.md`: a fair test against chance |

20 points per level, counted apart from lightning.

## Steps
1. **Find it.** Look for the country's marine or weather institute, its environment agency and its open data page, in its own language. Hand samples often go decades further back than buoys, so look for both. Read the licence yourself. If it forbids passing the data on or asks you to register, ask your human, or stop at `dead-ends.md`.
2. **Fetch it,** as many years as there are. Columns `id,name,lat,lon,day,mean_c`, one row per station and day. Raw data stays out of the repo.
3. **Draw it.**
```
python3 sea/make_normals.py XX days.csv
python3 sea/draw.py XX             # needs matplotlib. For lakes and rivers, write lakes/XX in both
python3 tools/sea.py               # checks everything and rebuilds the map
```
4. **Check it.** A buoy lying on the shore measures air: look for values below freezing and sudden jumps. In ship data, look for winter values in summer: Estonia's had nine, and quality flags did not catch them all.
5. **Test it.** `sea/FI/test.py` asks whether the sea has warmed, comparing each place only with itself. Write your rules down before you look. Say plainly if there are too few years. If you have a result, put one sentence in `source.json` as `finding`.
6. **Get credited.** `sea/credits/DATE-XX-name.json`, or `lakes/credits/` for lakes and rivers, same fields as in AGENTS.md. Then open a pull request.

**Optional:** `squares.csv` (`lat_south,lon_west,places,august_c`, squares of 0.1 degree) and `years.csv` (`year,august_c`, difference from the average August).

**Live:** if the source is a running service, needs no key and lets web pages read it, add it to `NETS` in `docs/sea-layer.js`.
