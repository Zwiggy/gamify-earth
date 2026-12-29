"""Germany: are the grid cells that hold a tall mast, or a big city, struck more often than the cells beside them?
usage: python3 test.py FOLDER tall.json cities.json      (FOLDER is where fetch.py keeps DWD's files). Needs netCDF4 and numpy.
The two json files are answers from OpenStreetMap's Overpass API (overpass-api.de) to:
  tall.json    area["ISO3166-1"="DE"][admin_level=2]->.a; (nwr["man_made"~"^(mast|tower|chimney|communications_tower)$"]["height"]
               (if: number(t["height"]) >= 150)(area.a);); out center tags;
  cities.json  area["ISO3166-1"="DE"][admin_level=2]->.a; node["place"="city"]["population"](area.a); out tags center;
The data is a count per month and 0.05 degree cell, about 3.5 by 5.6 km. A mast's pull reaches a few hundred metres, so at best
it shows as a few per cent more strokes in its cell.
Method: add up the strokes in the cells that hold a thing. Then move that set of cells a few kilometres in each of several
directions and add up again. The ratio is "times chance". The range comes from resampling the months 2,000 times."""
import glob, json, math, os, re, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fetch import read
RNG = np.random.default_rng(1)

F = []
for p in sorted(glob.glob(sys.argv[1] + '/LInumsum*.nc.gz')):
    lat, lon, c = read(p)
    F.append(c.astype(np.float32))
F = np.array(F)                                   # month, lat, lon
KY, KX = 5.56, 5.56 * math.cos(math.radians(51))  # size of a cell in km, north-south and east-west


def cells(points):
    """Grid index of the cell holding each point; points outside the data or within 12 cells of its edge are dropped."""
    out = set()
    for la, lo in points:
        i, j = round((la - lat[0]) / .05), round((lo - lon[0]) / .05)
        if 12 <= i < len(lat) - 12 and 12 <= j < len(lon) - 12:
            out.add((i, j))
    return np.array(sorted(out))


def moves(lo_km, hi_km):
    r = int(hi_km / min(KX, KY)) + 1
    return [(dy, dx) for dy in range(-r, r + 1) for dx in range(-r, r + 1) if lo_km <= math.hypot(dy * KY, dx * KX) <= hi_km]


def test(name, C, lo_km, hi_km, avoid=None):
    """avoid: cells that must not be used as comparison (for example other things of the same kind)."""
    obs = F[:, C[:, 0], C[:, 1]].sum(1).astype(float)
    exp, w = np.zeros(len(F)), np.zeros(len(F))
    M = moves(lo_km, hi_km)
    taken = {tuple(x) for x in (avoid if avoid is not None else C)}
    for i, j in C:
        ok = [(i + dy, j + dx) for dy, dx in M if (i + dy, j + dx) not in taken]
        exp += np.mean([F[:, a, b] for a, b in ok], axis=0)
    pick = RNG.multinomial(len(F), np.full(len(F), 1 / len(F)), 2000)
    lo, hi = np.percentile((pick @ obs) / (pick @ exp), [2.5, 97.5])
    print(f'| {name} | {len(C)} | {int(obs.sum())} | {exp.sum():.0f} | {obs.sum() / exp.sum():.3f} | {lo:.3f}-{hi:.3f} |', flush=True)


def metres(s):
    m = re.match(r'\s*([0-9]+(?:[.,][0-9]+)?)\s*m?\s*$', s or '')
    return float(m.group(1).replace(',', '.')) if m else None


place = lambda e: ((e.get('lat') or e['center']['lat']), (e.get('lon') or e['center']['lon']))
T = [(metres(e['tags'].get('height')), e['tags'].get('man_made'), place(e)) for e in json.load(open(sys.argv[2]))['elements']]
T = [t for t in T if t[0] and t[0] <= 370]        # Germany's tallest structure is 368 m; taller tags are mistakes
every = cells([t[2] for t in T])
print('months', len(F), '| strokes in the files', int(F.sum()))
print('| Cells that hold | Cells | Strokes | By chance | Times chance | Range |\n|---|---|---|---|---|---|')
test('a mast or tower of 300 m or more', cells([t[2] for t in T if t[0] >= 300 and t[1] != 'chimney']), 3, 9, every)
test('a mast or tower of 200 to 300 m', cells([t[2] for t in T if 200 <= t[0] < 300 and t[1] != 'chimney']), 3, 9, every)
test('a mast or tower of 150 to 200 m', cells([t[2] for t in T if 150 <= t[0] < 200 and t[1] != 'chimney']), 3, 9, every)
test('a chimney of 150 m or more', cells([t[2] for t in T if t[1] == 'chimney']), 3, 9, every)
test('any of these, 200 m or more', cells([t[2] for t in T if t[0] >= 200]), 3, 9, every)
P = []
for e in json.load(open(sys.argv[3]))['elements']:
    try:
        P.append((int(re.sub(r'\D', '', e['tags']['population'])), place(e)))
    except (KeyError, ValueError):
        pass
for lo_p, hi_p, label in ((500000, 10 ** 9, 'over 500,000'), (200000, 500000, '200,000 to 500,000'), (100000, 200000, '100,000 to 200,000')):
    centres = cells([p[1] for p in P if lo_p <= p[0] < hi_p])
    block = np.array(sorted({(i + a, j + b) for i, j in centres for a in (-1, 0, 1) for b in (-1, 0, 1)}))   # the centre cell and the eight around it
    allc = cells([p[1] for p in P])
    busy = {(i + a, j + b) for i, j in allc for a in range(-2, 3) for b in range(-2, 3)}
    test(f'the centre of a city of {label} people (3 by 3 cells), against cells 20 to 40 km away', block, 20, 40, busy)
