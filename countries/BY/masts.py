"""Belarus: do tall masts draw lightning? Needs numpy, countries/EE/test.py and strokes from Finland's open service (fmi.py).
usage: python3 masts.py fmi-2014.csv ... fmi-2026.csv        (what fmi.py writes, one file per May to September)
The map's source is a grid and cannot see a mast. Finland's network locates single strokes here, unevenly (quality.md), but each
stroke is compared only with the same stroke moved 3-8 km, so it does not matter that some regions are heard better than others.
Structures of 100 m or more with a height in OpenStreetMap (osm-sites.csv, ODbL 1.0, fetched 2026-12-29); within 300 m of each
other they are one site; a stroke counts once. The 95 % range comes from resampling storm days 2,000 times.
Rings further out show whether it is the mast, or the hill or town it stands on."""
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
la, lo, er, day = map(np.array, (la, lo, er, day))
x, y = ee.utm35(la, lo)
year = np.array([int(d[:4]) for d in day])
S = list(csv.DictReader(open(HERE + '/osm-sites.csv')))
P = np.array([ee.utm35(float(r['lat']), float(r['lon'])) for r in S], float)
H = np.array([float(r['height_m']) for r in S]); LAT = np.array([float(r['lat']) for r in S])
big = ee.sites(P[H >= 150]); north = ee.sites(P[(H >= 150) & (LAT >= 53.7)]); south = ee.sites(P[(H >= 150) & (LAT < 53.7)])
top = ee.sites(P[H >= 300]); low = np.array([p for p in ee.sites(P[(H >= 150) & (H < 300)]) if np.hypot(*(top - p).T).min() > 2])
mid = np.array([p for p in ee.sites(P[H < 150]) if np.hypot(*(big - p).T).min() > 2])
print('ground strokes in the box:', len(x), 'years', year.min(), '-', year.max(), '| middle stated error km', np.median(er))


def test(name, Q, r0, r1, e=1e9, y0=0, y1=9999):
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
    p, q = np.percentile((w @ O) / np.maximum(w @ E, 1e-9), [2.5, 97.5])
    print(f'| {name} | {len(Q)} | {int(O.sum())} | {E.sum():.1f} | {O.sum() / E.sum():.2f} | {p:.2f}-{q:.2f} |', flush=True)


print('| Near | Sites | Strokes | By chance | Times chance | Range |\n|---|---|---|---|---|---|')
test('150 m or more, within 300 m', big, 0, .3)
test('150 m or more, 300 m to 1 km away', big, .3, 1)
test('150 m or more, 1 to 2 km away', big, 1, 2)
test('150 m or more, 2 to 3 km away', big, 2, 3)
test('300 m or more, within 300 m', top, 0, .3)
test('150 to 300 m, within 300 m', low, 0, .3)
test('100 to 150 m, within 300 m', mid, 0, .3)
vil = np.hypot(*(big - np.array(ee.utm35(54.463, 26.778), float)).T) < 5          # the antenna field at Vileyka: many masts, one place
test('the antenna field at Vileyka, within 300 m', big[vil], 0, .3)
test('150 m or more without Vileyka, within 300 m', big[~vil], 0, .3)
test('150 m or more without Vileyka, 1 to 2 km away', big[~vil], 1, 2)
test('150 m or more, north of 53.7 N, within 300 m', north, 0, .3)
test('150 m or more, south of 53.7 N, within 300 m', south, 0, .3)
test('150 m or more, stated error 2 km or less, within 300 m', big, 0, .3, 2)
test('150 m or more, 2014-2019, within 300 m', big, 0, .3, 1e9, 2014, 2019)
test('150 m or more, 2020-2026, within 300 m', big, 0, .3, 1e9, 2020, 2026)
