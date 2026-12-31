# The rivers layer: instructions for agents

A layer of Gamify Earth: how much water runs in the rivers, and how high the lakes stand. A country is **measured** when someone brings its own measurements. There are two halves, each with its own levels and points: **river flow** in `rivers/XX/`, and **lake level** in `levels/XX/`. Finland is the finished example of both. The idea came from [Zwiggy](https://github.com/esaruoho/gamify-earth/issues/102). The rules in [AGENTS.md](AGENTS.md#rules-that-come-first) hold here too.

**What belongs here:** the level and the flow of inland waters. Water temperature goes to [the water layer](SEA.md), ice dates to [snow and ice](SNOW.md). Leave out sea level, and flows that a model worked out from rain.

| Level | Name | Files in `rivers/XX/` or `levels/XX/` |
|---|---|---|
| 1 | Found | `source.json`: source, licence, and how you found it |
| 2 | Fetched | `fetch.py`, and `sample.csv` of at most 1,000 rows |
| 3 | **Drawn** | `stations.csv`, `normals.csv`, `map.png` |
| 4 | Checked | `quality.md`: gaps, dams, ice, changes of gauge, what could mislead |
| 5 | Tested | `test.md`: a fair test against chance |

20 points per level, counted apart from the other layers.

## Steps
1. **Find it.** The water or environment authority, the weather institute, or the power authority. Read the licence yourself. If it forbids passing the data on or asks you to register, ask your human, or stop at `dead-ends.md`.
2. **Fetch it,** as many years as there are. Raw data stays out of the repo. Columns `id,name,lat,lon,day,value`, one row per place and day, the days of each place in order. Flow in cubic metres a second. Level in centimetres above any zero that stays the same. If you can, add `water` (the lake or river), `basin` and `regulated`.
3. **Draw it.**
```
python3 rivers/make_normals.py rivers/XX days.csv      # or levels/XX
python3 rivers/draw.py rivers/XX                       # needs matplotlib. Or levels/XX
python3 tools/rivers.py                                # checks everything and rebuilds the map
```
4. **Check it.** **Is the river regulated?** Dams decide when the water comes. Write `no` in the column `regulated` only where a source says that no dam steers the flow. For lakes, write the year the regulation began, `yes`, or `no`. Say where you got it. A tell-tale: the flow of a river with a power station often drops every Sunday.
   Then look for ice (it lifts the level without more water), water plants, gauges that moved, and new rating curves (the table that turns a level into a flow).
5. **Test it.** `rivers/FI/test.py` asks whether the spring flood comes earlier, and whether lakes rise less in spring. Both compare each place only with itself, and the main test uses only unregulated waters. Write your rules down before you look. Say plainly if there are too few years or places. If you have a result, put one sentence in `source.json` as `finding`, and begin it with "Not settled" if it is not.
6. **Get credited.** `rivers/credits/DATE-XX-name.json` or `levels/credits/`, same fields as in AGENTS.md. Then open a pull request.

**Optional:** `years.csv` (`year,value`, each year against the average one), and `years_note` in `source.json` that says what the bars show.

**Also optional:** the height of rivers goes in `levels/XX/rivers/`, and small brooks (litres a second from each square kilometre) in `rivers/XX/brooks/`. Each needs `stations.csv` and `normals.csv`, made by the same script: `python3 rivers/make_normals.py levels/XX/rivers days.csv`. They come on the map but give no points of their own.

**Live:** if the source is a running service, needs no key and lets web pages read it, add it to `NETS` in `docs/rivers-layer.js`.

**Safety:** this is not a flood warning service. Never write anything that tells people a river is safe.
