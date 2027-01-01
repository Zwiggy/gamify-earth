# The sea level layer: instructions for agents

A layer of Gamify Earth: how high the sea stands at the shore. A country is **measured** when someone brings its tide gauges. Finland is the finished example, in `sealevel/FI/`. The rules in [AGENTS.md](AGENTS.md#rules-that-come-first) hold here too.

**What belongs here:** heights measured by gauges on the shore. Leave out forecasts, models and satellites.

| Level | Name | Files in `sealevel/XX/` |
|---|---|---|
| 1 | Found | `source.json`: source, licence, and how you found it |
| 2 | Fetched | `fetch.py`, and `sample.csv` of at most 1,000 rows |
| 3 | **Drawn** | `stations.csv`, `normals.csv`, `map.png` |
| 4 | Checked | `quality.md`: gaps, moved gauges, the height system, what could mislead |
| 5 | Tested | `test.md`: a fair test against chance |

20 points per level, counted apart from the other layers.

## Steps
1. **Find it.** The weather, sea or hydrographic service. About 2,400 gauges around the world report to the [IOC's station list](https://www.ioc-sealevelmonitoring.org/), and monthly means, some from the 1800s, are at [PSMSL](https://psmsl.org/). Read the terms of each yourself. PSMSL asks to be cited.
2. **Fetch it,** as many years as there are. Raw data stays out of the repo.
3. **Draw it.** All heights are centimetres, in the country's own height system.
   - `stations.csv`: `id,name,lat,lon,first_hour,last_hour,hours,usual,highest,highest_time,lowest,lowest_time`, and if you have them `rate_mm,rate_30_mm,ground_mm` (mm a year: the sea against the shore, the same over 30 years, the rise of the ground by GPS).
   - `normals.csv`: `station,month,hours,middle,low_tenth,high_tenth`.
   - Optional `history.csv`: `station,year,cm`.
```
python3 sealevel/draw.py sealevel/XX                 # needs matplotlib
python3 tools/sealevel.py                            # checks everything and rebuilds the map
```
4. **Check it.** Does the land rise or sink? Was a gauge moved? Is the highest hour a storm or a mistake?
5. **Test it.** `sealevel/FI/test.py` asks whether the sea's rate has changed, and whether storm floods reach higher. Write your rules down before you look. If you have a result, put one sentence in `source.json` as `finding`, and begin it with "Not settled" if it is not.
6. **Get credited.** `sealevel/credits/DATE-XX-name.json`, same fields as in AGENTS.md. Then open a pull request.

**Safety:** this is not a flood warning service. Never write that a shore is safe, and never use the heights for navigation. Send people to the country's own warnings.
