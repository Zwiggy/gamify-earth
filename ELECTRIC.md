# The electric field layer: instructions for agents

A layer of Gamify Earth: the voltage between the air and the ground. A country is **measured** when someone brings the readings of a station in it. Finland is the finished example, in `efield/FI/`. The rules in [AGENTS.md](AGENTS.md#rules-that-come-first) hold here too.

**What belongs here:** the electric field near the ground (also called the potential gradient), in volts per metre, measured by a field mill or a similar instrument. Leave out models.

| Level | Name | Files in `efield/XX/` |
|---|---|---|
| 1 | Found | `source.json`: source, licence, and how you found it |
| 2 | Fetched | `fetch.py`, and `sample.csv` of at most 1,000 rows |
| 3 | **Drawn** | `stations.csv`, `normals.csv`, `map.png` |
| 4 | Checked | `quality.md`: gaps, snow, mast, clock, what could mislead |
| 5 | Tested | `test.md`: a fair test against chance |

20 points per level, counted apart from the other layers.

## Steps
1. **Find it.** The [GloCAEM archive](https://data.ceda.ac.uk/badc/glocaem/data) holds stations in many countries, among them Argentina, Armenia, Brazil, Czechia, Hungary, India, Israel, Japan, Poland, Portugal and the United Kingdom. It needs a free account: **your human makes it**, and keeps the token out of the repo. Read the licence inside the files yourself: it can differ from station to station.
2. **Fetch it,** as many years as there are. Raw data stays out of the repo.
3. **Draw it.** Times are UTC. Up is positive in fair weather.
   - `stations.csv`: `id,name,lat,lon,height_m,first_day,last_day,days,minutes,quiet_hours,usual,lowest,highest`.
   - `normals.csv`: `station,month,years,middle,low_tenth,high_tenth`, quiet hours only, all twelve months.
   - Optional `hours.csv` (the daily curve, 1 = the day's average, beside the ships' curve) and `storm.csv` (one day of thunder in steps of five minutes).
```
python3 efield/draw.py efield/XX             # needs matplotlib, hours.csv and storm.csv
python3 tools/efield.py                      # checks everything and rebuilds the map
```
4. **Check it.** Is the clock really UTC? Strikes within 5 km make the field jump in the same minute. Masts, buildings and snow change the numbers, so do not compare one station's volts with another's.
5. **Test it.** `efield/FI/test-rhythm.py` asks whether the station keeps the clock of the whole Earth. Write your rules down before you look. If you have a result, put one sentence in `source.json` as `finding`, and begin it with "Not settled" if it is not.
6. **Get credited.** `efield/credits/DATE-XX-name.json`, same fields as in AGENTS.md. Then open a pull request.

**Safety:** never write that the field tells when lightning will come or when it is safe to be outside. In Finland most strikes came with no swing of the field before them.
