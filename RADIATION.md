# The radiation layer: instructions for agents

A layer of Gamify Earth: gamma radiation outdoors. A country is **measured** when someone brings the readings of its own stations. Finland is the finished example, in `radiation/FI/`. The rules in [AGENTS.md](AGENTS.md#rules-that-come-first) hold here too.

**What belongs here:** the dose rate outdoors, from fixed stations, and if you like the readings of volunteers. Leave out radon inside houses, food, and models.

| Level | Name | Files in `radiation/XX/` |
|---|---|---|
| 1 | Found | `source.json`: source, licence, and how you found it |
| 2 | Fetched | `fetch.py`, and `sample.csv` of at most 1,000 rows |
| 3 | **Drawn** | `stations.csv`, `normals.csv`, `map.png` |
| 4 | Checked | `quality.md`: gaps, changed instruments, strange peaks, what could mislead |
| 5 | Tested | `test.md`: a fair test against chance |

20 points per level, counted apart from the other layers.

## Steps
1. **Find it.** The radiation authority or the weather service. Many countries of Europe also show their stations on the EU's EURDEP map, whose terms you must read yourself. Volunteers' readings for the whole world are open at [Safecast](https://api.safecast.org/) (CC0).
2. **Fetch it,** as many years as there are. Raw data stays out of the repo. Leave out the volunteers' user numbers.
3. **Draw it.** All values are microsieverts an hour.
   - `stations.csv`: `id,name,lat,lon,first_day,last_day,readings,usual,low_thousandth,high_thousandth`.
   - `normals.csv`: `station,month,hours,middle,low_tenth,high_tenth`.
   - Optional `volunteers.csv` (`lat,lon,readings,people,counts_a_minute,first_year,last_year`, squares of about 2 km with at least 10 readings), `snow.csv` and `years.csv`.
```
python3 radiation/draw.py radiation/XX               # needs matplotlib
python3 tools/radiation.py                           # checks everything and rebuilds the map
```
4. **Check it.** Look at the highest values one by one. Did the neighbours move too? Was it raining?
5. **Test it.** `radiation/FI/test.py` asks about snow, rain, years and volunteers. Write your rules down before you look. If you have a result, put one sentence in `source.json` as `finding`, and begin it with "Not settled" if it is not.
6. **Get credited.** `radiation/credits/DATE-XX-name.json`, same fields as in AGENTS.md. Then open a pull request.

**Safety:** never write that a place is safe or dangerous, and never guess at the cause of a peak. Say what was measured, and send people to the country's own radiation authority.
