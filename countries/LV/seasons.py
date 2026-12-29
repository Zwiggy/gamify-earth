"""Latvia: the mast test on a longer run of summers and another list of masts. Added in review. Needs numpy and countries/EE/test.py.
usage: python3 seasons.py strokes-2014.csv ... strokes-2026.csv        (what fetch.py writes, one file per May to September)
test.py uses 2022-2026 and 13 broadcast sites. This uses every structure of 100 m or more with a height in OpenStreetMap
(osm-sites.csv, ODbL 1.0, fetched 2026-12-29), things within 300 m of each other counted as one site and each stroke counted once.
The strokes are moved 3-8 km at random 100 times, and the 95 % range comes from resampling storm days 2,000 times.
The last rows ask whether the ground around the mast does it: a ring that starts 1 km away would then be bright too."""
import csv, importlib.util, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location('ee', os.path.join(HERE, '..', 'EE', 'test.py'))
ee = importlib.util.module_from_spec(s); s.loader.exec_module(ee)
N, RNG = 100, np.random.default_rng(1)
la, lo, er, day = [], [], [], []
for p in sys.argv[1:]:
    for r in csv.DictReader(open(p)):
        if r['kind'] == 'ground':
            la.append(float(r['lat'])); lo.append(float(r['lon'])); er.append(float(r['error_km'])); day.append(r['time_utc'][:10])
x, y = ee.utm35(np.array(la), np.array(lo)); er, day = np.array(er), np.array(day)
year = np.array([int(d[:4]) for d in day])
S = list(csv.DictReader(open(HERE + '/osm-sites.csv')))
at = lambda r: tuple(float(v) for v in ee.utm35(float(r['lat']), float(r['lon'])))
big = ee.sites([at(r) for r in S if float(r['height_m']) >= 150])
mid = np.array([p for p in ee.sites([at(r) for r in S if float(r['height_m']) < 150]) if np.hypot(*(big - p).T).min() > 2])
riga = np.array(ee.utm35(56.924185, 24.137487))
rest = np.array([p for p in big if np.hypot(*(p - riga)) > 1])
print('ground strokes in the box:', len(x), 'years', year.min(), '-', year.max())


def test(name, Q, r0, r1, e, y0=0, y1=9999):
    """Strokes between r0 and r1 km from the sites, against the same strokes moved. Only strokes that can reach a ring are moved."""
    m = (er <= e) & (year >= y0) & (year <= y1)
    m[m] = ee.near(x[m], y[m], np.argsort(y[m]), Q, 8 + r1)
    a, b = x[m], y[m]
    days, di = np.unique(day[m], return_inverse=True)

    def count(u, v):
        o = np.argsort(v)
        h = ee.near(u, v, o, Q, r1)
        if r0:
            h &= ~ee.near(u, v, o, Q, r0)
        return np.bincount(di[h], minlength=len(days)).astype(float)
    O, E = count(a, b), np.zeros(len(days))
    for _ in range(N):
        d, t = RNG.uniform(3, 8, len(a)), RNG.uniform(0, 2 * math.pi, len(a))
        E += count(a + d * np.cos(t), b + d * np.sin(t)) / N
    w = RNG.multinomial(len(days), np.full(len(days), 1 / len(days)), 2000)
    lo_, hi = np.percentile((w @ O) / np.maximum(w @ E, 1e-9), [2.5, 97.5])
    print(f'| {name} | {len(Q)} | {int(O.sum())} | {E.sum():.1f} | {O.sum() / E.sum():.2f} | {lo_:.2f}-{hi:.2f} |', flush=True)


print('| Near | Sites | Strokes | By chance | Times chance | Range |\n|---|---|---|---|---|---|')
test('150 m or more, within 300 m', big, 0, .3, .5)
test('the same without the Riga TV tower', rest, 0, .3, .5)
test('the same, 2014-2021 only', big, 0, .3, .5, 2014, 2021)
test('the same, 2022-2026 only', big, 0, .3, .5, 2022, 2026)
test('the same, every stroke whatever its stated error', big, 0, .3, 99)
test('150 m or more, ring 1 to 2 km away', big, 1, 2, .5)
test('100 to 150 m, within 300 m', mid, 0, .3, .5)
test('the same, ring 1 to 2 km away', mid, 1, 2, .5)
test('the same, within 300 m, every stroke', mid, 0, .3, 99)
