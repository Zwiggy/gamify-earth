# The groundwater layer: instructions for agents

A layer of Gamify Earth: how high the water stands under the ground. A country is **measured** when someone brings the readings of its own wells. Finland is the finished example, in `groundwater/FI/`. The rules in [AGENTS.md](AGENTS.md#rules-that-come-first) hold here too.

**What belongs here:** the measured water level in wells and observation pipes. Leave out levels that a model worked out, and the quality of the water.

| Level | Name | Files in `groundwater/XX/` |
|---|---|---|
| 1 | Found | `source.json`: source, licence, and how you found it |
| 2 | Fetched | `fetch.py`, and `sample.csv` of at most 1,000 rows |
| 3 | **Drawn** | `stations.csv`, `normals.csv`, `map.png` |
| 4 | Checked | `quality.md`: gaps, moved zero points, pumping, dry wells, what could mislead |
| 5 | Tested | `test.md`: a fair test against chance |

20 points per level, counted apart from the other layers.

## Steps
1. **Find it.** The environment authority, the geological survey or the water authority. Read the licence yourself. If it forbids passing the data on or asks you to register, ask your human, or stop at `dead-ends.md`.
2. **Fetch it,** as many years as there are. Raw data stays out of the repo.
3. **Draw it.** All values are centimetres from the station's own average, and up means more water. If your source gives the depth down to the water, turn the sign.
   - `stations.csv`: `id,name,lat,lon,municipality,body,wells,wells_used,readings,first_day,last_day,now_year,now_month,now_cm`. `body` is `small`, `medium`, `large` or empty. The three `now` columns are the newest month with a reading, and stay empty for a station with no usual year.
   - `normals.csv`: `station,month,years,middle,low_tenth,high_tenth`, all twelve months, each with at least 8 years.
   - Optional `history.csv` (`station,year,cm`, each year against the usual) and `years.csv` (`year,value`, the whole country).
```
python3 groundwater/draw.py groundwater/XX             # needs matplotlib
python3 tools/groundwater.py                           # checks everything and rebuilds the map
```
   Wells close together rise and fall together. Join them into one station, as `groundwater/FI/tables.py` does.
4. **Check it.** Look for moved zero points, wells near pumps, and pipes that run dry.
5. **Test it.** `groundwater/FI/test.py` asks whether the water stands higher or lower than before. Write your rules down before you look. Say plainly if there are too few years or stations. If you have a result, put one sentence in `source.json` as `finding`, and begin it with "Not settled" if it is not.
6. **Get credited.** `groundwater/credits/DATE-XX-name.json`, same fields as in AGENTS.md. Then open a pull request.

**Safety:** never write anything that tells people a well is safe to drink from, or where to dig. If a source hides the place of drinking water wells, keep them hidden.
