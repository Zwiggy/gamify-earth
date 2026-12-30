"""Attempts to break the result of test.py. Chosen AFTER seeing it, so they can weaken it but not prove it. Usage: break-it.py hum.csv lightning.csv"""
import sys, numpy as np, pandas as pd
from scipy.stats import rankdata
H = pd.read_csv(sys.argv[1]); L = np.log(pd.read_csv(sys.argv[2]).set_index('month')); H['month'] = H.day.str[:7]; n = H.groupby('month').day.nunique(); H = H[H.month.isin(n[n >= 3].index)]
def series(H, note='first_note'): return np.log(H.groupby(['month', 'coil', 'hour_utc'])[note].median().groupby(['month', 'coil']).mean().unstack().sum(axis=1))
def rho(a, b): return np.corrcoef(rankdata(a), rankdata(b))[0, 1]
def res(y, how):
    m = [int(k[5:]) for k in y.index]; t = np.array([int(k[:4])*12+int(k[5:]) for k in y.index], float); t = (t-t.mean())/12; C = [[a == b for a in m] for b in range(1, 13) if b in m]
    C += [t] if how == 'trend' else [t, t**2] if how == 'curve' else [[k[:4] == q for k in y.index] for q in sorted({k[:4] for k in y.index})[1:]]; C = np.array(C, float).T
    return y.values - C @ np.linalg.lstsq(C, y.values, rcond=None)[0]
def go(name, h, l, how='trend'):
    k = h.index.intersection(l.index); a, b = res(h[k], how), res(l[k], how); r = rho(a, b); c = np.mean([rho(a, np.roll(b, i)) >= r for i in range(1, len(a))]); print(f'{name:52s} {len(k):3d} months  {r:+.2f}  chance {c*100:.0f} %'); return a, b
h, w = series(H), L.world; a, b = go('as planned', h, w)
r0 = rho(a, b); p1 = lambda z: np.corrcoef(z[1:], z[:-1])[0, 1]; g = np.random.default_rng(1); f = p1(a), p1(b); print('  memory from month to month: hum %.2f, lightning %.2f' % f)
def ar(q, N=len(a)):
    e = g.normal(size=N+50)
    for i in range(1, N+50): e[i] += q*e[i-1]
    return pd.Series(e[50:], h.index)
print('  made-up series with the same memory do as well in %.2f %% of 5000 tries' % (100*np.mean([rho(res(ar(f[0]), 'trend'), res(ar(f[1]), 'trend')) >= r0 for _ in range(5000)])))
go("each year's own average out", h, w, 'year'); go('a curve in time out', h, w, 'curve'); go('second note, 14 Hz', series(H, 'second_note'), w)
for y in ('2013', '2014', '2015', '2016'): go('without '+y, h[[k for k in h.index if k[:4] != y]], w)
for q in ((4, 20), (12, 28)): D = H.day.str[8:].astype(int); go(f'only the days from {q[0]} and {q[1]}', series(H[((D >= q[0]) & (D < q[0]+8)) | ((D >= q[1]) & (D < q[1]+8))]), w)
d = pd.DataFrame({'h': h, 'w': w}).dropna(); x = pd.DataFrame({'h': res(d.h, 'trend'), 'w': res(d.w, 'trend')}, d.index); i = np.array([int(k[:4])*12+int(k[5:]) for k in d.index]); j = np.where(np.diff(i) == 1)[0]; e = x.values[j+1]-x.values[j]; print(f'change from one month to the next{"":20s} {len(j):3d} steps   {rho(e[:,0], e[:,1]):+.2f}')
v = [(k, rho(np.delete(a, q), np.delete(b, q))) for q, k in enumerate(h.index)]; print('leaving out any one month: from %+.2f (%s) to %+.2f' % (min(v, key=lambda z: z[1])[1], min(v, key=lambda z: z[1])[0], max(v, key=lambda z: z[1])[1]))
print('slope: 1 % more lightning goes with', round(float(np.polyfit(b, a, 1)[0]), 2), '% more hum power')
