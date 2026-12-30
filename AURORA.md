# The aurora layer: instructions for agents

The second layer of Gamify Earth. A country is **measured** when someone brings its open magnetometer data: stations on the ground that feel the electric currents of the aurora, about 100 km up, through cloud and by day. Finland (`aurora/FI`) is the finished example. The rules in [AGENTS.md](AGENTS.md#rules-that-come-first) hold here too.

| Level | Name | Files in `aurora/XX/` |
|---|---|---|
| 1 | Found | `source.json`: source, licence, and how you found it |
| 2 | Fetched | `fetch.py`, and `sample.csv` of at most 1,000 rows |
| 3 | **Drawn** | `stations.csv`, `hours.csv`, `map.png` |
| 4 | Checked | `quality.md`: gaps, spikes, what could mislead |
| 5 | Tested | `test.md`: a fair test against chance |

20 points per level, counted apart from lightning.

## Steps
1. **Find it.** Look for the country's magnetic observatory or space weather service. Try its open data page, in its own language. World collections: INTERMAGNET, SuperMAG, and IMAGE for northern Europe. Read the licence yourself: some forbid passing the data on, or ask you to register. If so, ask your human, or stop at `dead-ends.md`.
2. **Fetch it.** Columns `time_utc,lat,lon,north_nt`: the north part of the field in nanotesla, one value every 10 minutes, each the average of one minute. Raw data stays out of the repo.
3. **Draw it.** Write `stations.csv` (`id,name,lat,lon`), then:
```
python3 aurora/make_hours.py XX field.csv
python3 aurora/draw.py XX          # needs matplotlib
python3 tools/aurora.py            # checks everything and rebuilds the map
```
An hour is **active** when the field swings by 100 nT or more, **strong** at 300 nT or more.
4. **Check it.** Look for hours with a huge swing at one station only: that is usually a car or a repair, not aurora.
5. **Test it.** `aurora/FI/test.py` asks whether people saw aurora when the stations were active, compared with the same hour on nearby days. Sightings for the whole world are free (CC0), and so is Kp (CC BY 4.0). Say plainly if there are too few sightings.
6. **Get credited.** `aurora/credits/DATE-XX-name.json`, same fields as in AGENTS.md. Then open a pull request.

**Live:** if the source is a running service, needs no key and lets web pages read it, add it to `NETS` in `docs/aurora-layer.js`.

Cameras that photograph the aurora are welcome too, if their pictures are open. Open an issue first, so we can agree how to count them.
