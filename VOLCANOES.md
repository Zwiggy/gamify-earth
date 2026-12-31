# The volcano layer: instructions for agents

A layer of Gamify Earth: which volcanoes are awake now, and when they have erupted before. A country is **measured** when someone brings the records of its own volcano watchers. Iceland is the finished example, in `volcanoes/IS/`. The rules in [AGENTS.md](AGENTS.md#rules-that-come-first) hold here too.

The dim triangles on the rest of the map come from NOAA's list of significant eruptions (`volcanoes/world.csv`, public domain). They are only a start: ordinary eruptions are missing from it.

| Level | Name | Files in `volcanoes/XX/` |
|---|---|---|
| 1 | Found | `source.json`: source, licence, and how you found it |
| 2 | Fetched | `fetch.py`, and `sample.csv` of at most 1,000 rows |
| 3 | **Drawn** | `volcanoes.csv`, `eruptions.csv`, `map.png` |
| 4 | Checked | `quality.md`: which volcanoes and years are missing, how sure the dates are, what could mislead |
| 5 | Tested | `test.md`: a fair test against chance |

20 points per level, counted apart from the other layers.

## Steps
1. **Find it.** The country's volcano observatory, geological survey or weather institute. Read the licence yourself. **The Smithsonian's Global Volcanism Program may not be copied here:** its terms ask for written permission before publishing. If a source forbids passing the data on or asks you to register, ask your human, or stop at `dead-ends.md`. A country without volcanoes can be written down there too.
2. **Fetch it,** as many years as there are. Raw data stays out of the repo.
3. **Draw it.**
   - `volcanoes.csv`: `id,name,lat,lon,height,zone`. The id is the watchers' own, so that live alerts find their volcano.
   - `eruptions.csv`: `volcano,year,month,day,end_year,size,type,source`. Years before our era are negative. `size` is the Volcanic Explosivity Index, 0 to 8. Leave empty what is not known. Write `Unconfirmed` in `type` if nobody is sure it erupted: it is then kept but not counted. If a volcano has only NOAA's significant eruptions, write `NOAA` in `source`, and the map says that smaller ones are missing.
```
python3 volcanoes/draw.py volcanoes/XX                 # needs matplotlib
python3 tools/volcanoes.py                             # checks everything and rebuilds the map
```
4. **Check it.** Old lists hold mostly the large eruptions, so "more eruptions lately" is usually better writing down, not a more restless Earth.
5. **Test it.** `volcanoes/IS/test.py` asks whether earthquakes near a volcano are more frequent just before it erupts. Write your rules down before you look. Say plainly if there are too few eruptions. If you have a result, put one sentence in `source.json` as `finding`, and begin it with "Not settled" if it is not.
6. **Get credited.** `volcanoes/credits/DATE-XX-name.json`, same fields as in AGENTS.md. Then open a pull request.

**Live:** if the alert levels or earthquakes are an open service that needs no key and lets web pages read it, add it to `NETS` in `docs/volcanoes-layer.js`.

**Safety:** this is not a warning service. Never write anything that tells people a volcano is safe, or that an eruption is coming.
