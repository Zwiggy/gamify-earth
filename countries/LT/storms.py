"""Lithuania: the mast and turbine test with whole storm days resampled. Added in review. Needs numpy and countries/EE/test.py.
usage: python3 storms.py season.csv [more.csv or .csv.gz ...]        (what fetch.py writes, May to September 2014-2026)
test.py counts masts that stand side by side as separate sites, so a stroke near three of them counts three times, and its range
treats strokes as independent, though one flash gives several. Here things within 300 m are one site, a stroke counts once,
the strokes are moved 3-8 km, and the 95 % range comes from resampling storm days 2,000 times. All ground strokes in
fetch.py's box are used: cutting them off at the border would thin out the moved strokes near it."""
import csv, gzip, importlib.util, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location('ee', os.path.join(HERE, '..', 'EE', 'test.py'))
ee = importlib.util.module_from_spec(s); s.loader.exec_module(ee)
ee.SHIFTS = 100
D = [r for p in sys.argv[1:] for r in csv.DictReader((gzip.open if p.endswith('.gz') else open)(p, 'rt')) if r['kind'] == 'ground']
la, lo = np.array([float(r['lat']) for r in D]), np.array([float(r['lon']) for r in D])
x, y = ee.utm35(la, lo)
day, err = np.array([r['time_utc'][:10] for r in D]), np.array([float(r['error_km']) for r in D])
year = np.array([int(d[:4]) for d in day])
print('ground strokes in the box:', len(x))
rows = lambda f: list(csv.DictReader(open(f'{HERE}/{f}')))
at = lambda r: ee.utm35(float(r['lat']), float(r['lon']))
S = [r for r in rows('osm-sites.csv') if 'power=generator' not in r['type']]
big = ee.sites([at(r) for r in S if float(r['height_m']) >= 150])
mid = np.array([p for p in ee.sites([at(r) for r in S if 100 <= float(r['height_m']) < 150]) if np.hypot(*(big - p).T).min() > 2])
rest = np.array([p for p in big if all(math.hypot(*(p - np.array(ee.utm35(*q)))) > 1 for q in ((54.6871, 25.2147), (55.6111, 26.4313)))])
print('| Near | Sites | Strokes | By chance | Times chance | Range |\n|---|---|---|---|---|---|')
for name, S, r, e in (('150 m or more, 300 m', big, .3, 99), ('the same, error 0.5 km or less', big, .3, .5), ('the same, error 0.2 km or less', big, .3, .2),
                      ('150 m or more, 500 m', big, .5, 99), ('150 m or more, 1 km', big, 1, 99), ('150 m or more, 2 km', big, 2, 99),
                      ('without Vilnius TV tower and Visaginas, 300 m', rest, .3, 99), ('100 to 150 m, 300 m', mid, .3, 99)):
    g = err <= e
    ee.test(name, x[g], y[g], day[g], S, r)
# Turbines with a start year, each counted only from that year on, and not within 2 km of a tall mast.
W = [(int(r['start_date'][:4]), at(r)) for r in rows('osm-turbines.csv') if r['start_date'][:4].isdigit()]
W = [(a, p) for a, p in W if np.hypot(*(big - np.array(p)).T).min() > 2]
days, di = np.unique(day, return_inverse=True)
O, E, N = np.zeros(len(days)), np.zeros(len(days)), 40
for a in sorted({a for a, _ in W}):
    m, Q = year >= a, np.array([p for b, p in W if a == b])
    O += np.bincount(di[m][ee.near(x[m], y[m], np.argsort(y[m]), Q, .3)], minlength=len(days))
    for _ in range(N):
        d, t = ee.RNG.uniform(3, 8, m.sum()), ee.RNG.uniform(0, 2 * math.pi, m.sum())
        u, v = x[m] + d * np.cos(t), y[m] + d * np.sin(t)
        E += np.bincount(di[m][ee.near(u, v, np.argsort(v), Q, .3)], minlength=len(days)) / N
w = ee.RNG.multinomial(len(days), np.full(len(days), 1 / len(days)), 2000)
a, b = np.percentile((w @ O) / np.maximum(w @ E, 1e-9), [2.5, 97.5])
print(f'| turbines with a start year, 300 m | {len(W)} | {int(O.sum())} | {E.sum():.1f} | {O.sum() / E.sum():.2f} | {a:.2f}-{b:.2f} |')
