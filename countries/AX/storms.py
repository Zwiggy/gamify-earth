"""Åland: the turbine and mast test with whole storm days resampled. Added in review. Needs numpy and countries/EE/test.py.
usage: python3 storms.py season.csv [more.csv or .csv.gz ...]        (what fetch.py writes, May to September 2005-2026)
test.py's range treats strokes as independent, but one storm, even one flash, gives several. Here each stroke counts once,
the strokes are moved 3-8 km 300 times, and the 95 % range comes from resampling storm days 2,000 times."""
import csv, gzip, importlib.util, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location('ee', os.path.join(HERE, '..', 'EE', 'test.py'))
ee = importlib.util.module_from_spec(s); s.loader.exec_module(ee)
D = [r for p in sys.argv[1:] for r in csv.DictReader((gzip.open if p.endswith('.gz') else open)(p, 'rt')) if r['kind'] == 'ground']
KX, KY = 111.32 * math.cos(math.radians(60.2)), 110.57
x, y = np.array([float(r['lon']) for r in D]) * KX, np.array([float(r['lat']) for r in D]) * KY
err, year = np.array([float(r['error_km']) for r in D]), np.array([int(r['time_utc'][:4]) for r in D])
days, di = np.unique([r['time_utc'][:10] for r in D], return_inverse=True)
w = ee.RNG.multinomial(len(days), np.full(len(days), 1 / len(days)), 2000)
rows = lambda f: list(csv.DictReader(open(f'{HERE}/{f}')))
T = [(int(r['start_year']), float(r['lon']) * KX, float(r['lat']) * KY) for r in rows('osm-turbines.csv') if r['start_year']]
M = [(2005, float(r['lon']) * KX, float(r['lat']) * KY) for r in rows('osm-sites.csv') if float(r['height_m']) >= 80]
print('| Near, within 300 m | Things | Strokes | By chance | Times chance | Range | Storm days with a hit |\n|---|---|---|---|---|---|---|')
for name, S, e in (('turbines, all strokes', T, 99), ('turbines, error 0.5 km or less', T, .5), ('turbines, error 0.2 km or less', T, .2), ('masts of 80 m or more', M, 99)):
    O, E = np.zeros(len(days)), np.zeros(len(days))
    for a in sorted({s[0] for s in S}):
        m, Q = (year >= a) & (err <= e), np.array([s[1:] for s in S if s[0] == a])
        O += np.bincount(di[m][ee.near(x[m], y[m], np.argsort(y[m]), Q, .3)], minlength=len(days))
        for _ in range(300):
            d, t = ee.RNG.uniform(3, 8, m.sum()), ee.RNG.uniform(0, 2 * math.pi, m.sum())
            u, v = x[m] + d * np.cos(t), y[m] + d * np.sin(t)
            E += np.bincount(di[m][ee.near(u, v, np.argsort(v), Q, .3)], minlength=len(days)) / 300
    a, b = np.percentile((w @ O) / np.maximum(w @ E, 1e-9), [2.5, 97.5])
    print(f'| {name} | {len(S)} | {int(O.sum())} | {E.sum():.1f} | {O.sum() / E.sum():.2f} | {a:.2f}-{b:.2f} | {int((O > 0).sum())} |', flush=True)
