# The magnetic field layer: instructions for agents

A layer of Gamify Earth: where a compass points, and how the Sun, the Moon and the storms move it. The lines on the map come from a world model and cover every country. A country is **measured** when someone brings its own stations. Finland is the finished example, in `magnetic/FI/`. The rules in [AGENTS.md](AGENTS.md#rules-that-come-first) hold here too.

**What belongs here:** the field measured by magnetic stations on the ground. Leave out models, satellites and phones.

| Level | Name | Files in `magnetic/XX/` |
|---|---|---|
| 1 | Found | `source.json`: source, licence, and how you found it |
| 2 | Fetched | `fetch.py`, and `sample.csv` of at most 1,000 rows |
| 3 | **Drawn** | `stations.csv`, `normals.csv`, `map.png` |
| 4 | Checked | `quality.md`: gaps, changed zeros, faults, what could mislead |
| 5 | Tested | `test.md`: a fair test against chance |

20 points per level, counted apart from the other layers.

## Steps
1. **Find it.** The geological survey, the weather service, or a university. Read the terms yourself: the large world collections (INTERMAGNET and the World Data Centres) mostly allow scientific or non-commercial use only. The country's own service may be freer.
2. **Fetch it,** as many years as there are. Raw data stays out of the repo.
3. **Draw it.** Angles are degrees, east is plus.
   - `stations.csv`: `id,name,lat,lon,first,last,readings,usual_day_deg,biggest_turn_deg,biggest_turn_hour`. The usual day is the middle value of how far the needle turns from side to side in a day.
   - `normals.csv`: `station,month,hour,days,sixtieths`: where the needle stands on a calm day against that day's mean, in sixtieths of a degree, by UTC hour.
```
python3 magnetic/draw.py magnetic/XX                 # needs matplotlib
python3 tools/magnetic.py                            # checks everything and rebuilds the map
```
4. **Check it.** Does a station give the whole field, or only the difference from a fixed value? Are north and east true north and east, or along the compass? Compare with the model in `magnetic/igrf14coeffs.txt`.
5. **Test it.** `magnetic/FI/test.py` looks for the Moon's wave and the Sun's pull. Write your rules down before you look. If you have a result, put one sentence in `source.json` as `finding`, and begin it with "Not settled" if it is not.
6. **Get credited.** `magnetic/credits/DATE-XX-name.json`, same fields as in AGENTS.md. Then open a pull request.

**Safety:** never offer the map for navigation.
