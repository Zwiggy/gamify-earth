"""Extra looks made AFTER the result of test.py was known, so they are checks, not tests of their own. usage: python3 volcanoes/IS/extra.py DIR"""
import glob, sys
import numpy as np, pandas as pd, test as t
d = sys.argv[1]; T = {c: [(pd.Timestamp(s) - t.R0).days for s in v.split()] for c, v in t.E.items()}; read, near = pd.read_csv, t.near
def go(name, change=None, km=20, mag=1.):
    t.KM, t.MAG = km, mag; pd.read_csv = (lambda f, usecols: change(read(f)))if change else read
    X = t.daily(d)[2]; r, p, n, A = t.test(X, T, 7, 10000, np.random.default_rng(1)); print(f'{name}: average rank {r:.1f}, chance {p:.2f} %', flush=True); return X, A
print(sum(read(f).event_id.duplicated().sum() for f in glob.glob(d + '/quakes-*.csv')), 'quakes listed twice within a month')
X, A = go('as in the test'); go('each quake once', lambda q: q.drop_duplicates('event_id')); go('only quakes checked by a person', lambda q: q[q.evaluation_mode == 'manual']); go('within 10 km', km=10); go('within 30 km', km=30); go('magnitude 1.5 or more', mag=1.5); go('magnitude 2 or more', mag=2.)
O = t.table(X, T, 7); L = len(X['GRV']); print('rank of the week, separate weeks, followed by an eruption within 7 days')
for lo, hi in ((0, 50), (50, 80), (80, 90), (90, 95), (95, 99), (99, 101)):
    n = k = 0
    for c in X:
        w = [u for u in range(7, L - 7) if not O[c][1][u]][::7]; w = [u for u in w if lo <= A[c][u] < hi]; n += len(w); k += sum(any(u <= e < u + 7 for e in T[c]) for u in w)
    print(f'{lo}-{min(hi, 100)}: {n} weeks, {k} eruptions, {100 * k / n:.2f} %')
R = [t.rank(O, 'REY', u) for u in T['REY']]; print('Reykjanes 2024-2025, eight later eruptions, average rank', round(np.mean(R[1:]), 1))
q = pd.concat([read(f, usecols=['time', 'latitude', 'longitude', 'magnitude', 'evaluation_mode']) for f in glob.glob(d + '/quakes-*.csv')]); y = q.time.str[:4].astype(int).to_numpy(); m = (q.magnitude >= 1).to_numpy(); print('magnitude 1 or more, by year', dict(zip(*[v.tolist() for v in np.unique(y[m], return_counts=True)]))); a = (q.evaluation_mode == 'automatic').to_numpy(); print('not checked by a person, by year', dict(zip(*[v.tolist() for v in np.unique(y[a], return_counts=True)])))
