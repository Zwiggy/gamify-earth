"""Does more rain fall in Estonia than before? Follows plan.md.
usage: python3 rain/EE/test.py CLEAN.csv     needs numpy, pandas, matplotlib
Writes result.json, years.csv and summers.png next to this file. A year is
only compared with years measured the same way: manual gauges 1991-2002 and
automatic weighing gauges 2012-2026, never across the 2003-2011 changeover.
Each station is compared only with itself; the slope is the middle of all
slopes between pairs of years inside a gauge stretch, against 10,000
shuffles of five-year blocks inside each stretch, as in Finland's rain test."""
import json, os, sys
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))


def era(y):
    return np.where((y >= 1991) & (y <= 2002), 1, np.where(y >= 2012, 2, 0))


def load(path):
    d = pd.read_csv(path, usecols=['id', 'name', 'lat', 'lon', 'day', 'rain_mm'],
                    dtype={'id': str}).dropna(subset=['rain_mm'])
    n = len(d)
    d = d.drop_duplicates(['id', 'day'])
    d['r'] = d.rain_mm.clip(lower=0)
    d['y'] = d.day.str[:4].astype(int)
    d['m'] = d.day.str[5:7].astype(int)
    return d, n


def season(d, months, kind='sum', missing=3):
    """One value per station and year. December belongs to the winter that follows."""
    q = d[d.m.isin(months)]
    y = q.y + ((q.m == 12) & (12 in months))
    v = q.r if kind == 'sum' else (q.r >= kind).astype(float)
    full = sum({12: 31, 1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30,
                7: 31, 8: 31, 9: 30, 10: 31, 11: 30}[m] for m in months)
    if len(months) == 12:
        full = 365
    g = v.groupby([q.id, y.rename('y')]).agg(['sum', 'size']).reset_index()
    return g[g['size'] >= full - missing].rename(columns={'sum': 't', 'id': 'place'})


def years(q, seen=10, wide=15, eras=True):
    """What each year was like: station + year, one value each."""
    if eras:
        q = q[era(q.y.values) > 0]
    while True:
        a = len(q)
        q = q[q.groupby('place').y.transform('nunique') >= seen]
        q = q[q.groupby('y').place.transform('size') >= wide]
        if len(q) == a:
            break
    p = pd.factorize(q.place)[0]
    yi, ys = pd.factorize(q.y, sort=True)
    t = q.t.values
    P, Y = np.zeros(p.max() + 1), np.zeros(len(ys))
    for _ in range(5000):
        P = np.bincount(p, t - Y[yi]) / np.bincount(p)
        Y1 = np.bincount(yi, t - P[p]) / np.bincount(yi)
        Y1 -= Y1.mean()
        e = abs(Y1 - Y).max()
        Y = Y1
        if e < 1e-6:
            break
    return pd.Series(Y, index=ys), int(q.place.nunique()), float(t.mean())


def pairs(x, eras=True):
    i, j = np.triu_indices(len(x), 1)
    if eras:
        k = era(x)[i] == era(x)[j]
        return i[k], j[k]
    return i, j


def trend(s, n=10000, seed=7, eras=True):
    g = np.random.default_rng(seed)
    x, v = s.index.values, s.values
    i, j = pairs(x, eras)
    dx = (x[j] - x[i]).astype(float)
    a = np.median((v[j] - v[i]) / dx)
    if eras:
        E = [np.flatnonzero(era(x) == e) for e in np.unique(era(x))]
    else:
        E = [np.arange(len(x))]
    k, null = 0, []
    for _ in range(n):
        w = np.empty(len(v))
        for q in E:
            B = [q[b:b + 5] for b in range(0, len(q), 5)]
            w[q] = v[np.concatenate([B[b] for b in g.permutation(len(B))])]
        m = np.median((w[j] - w[i]) / dx)
        null.append(10 * m)
        k += abs(m) >= abs(a)
    lo, hi = np.percentile(null, [2.5, 97.5]) if n > 10 else (0, 0)
    return float(10 * a), round(100 * (k + 1) / (n + 1), 2), (float(lo), float(hi))


def job(a):
    s, k, mean, n, eras = a
    b, c, (lo, hi) = trend(s, n, eras=eras)
    return {'years': f'{s.index[0]}-{s.index[-1]}', 'n_years': len(s),
            'stations': k, 'usual': round(mean, 2),
            'change_per_decade': round(b, 3),
            'percent_per_decade': round(100 * b / mean, 2),
            'chance_range_per_decade': [round(lo, 3), round(hi, 3)],
            'chance_percent': c}


def fake(a):
    seed, x, v, w, n = a
    g = np.random.default_rng(seed)
    k = 0
    for _ in range(n):
        k += trend(pd.Series(g.choice(v, len(v)) + w / 10 * (x - x.mean()),
                             index=x), 200, int(g.integers(1e9)))[1] < 5
    return k


if __name__ == '__main__':
    d, n = load(sys.argv[1])
    R = {'station_days': n, 'first': d.day.min(), 'last': d.day.max(),
         'stations': int(d.id.nunique())}
    print(R)
    Q = {'summer': season(d, [6, 7, 8]),
         'winter': season(d, [12, 1, 2]),
         'spring': season(d, [3, 4, 5]),
         'autumn': season(d, [9, 10, 11]),
         'year': season(d[d.y <= 2025], list(range(1, 13)), missing=10),
         'summer days with 1 mm or more': season(d, [6, 7, 8], 1),
         'summer days with 20 mm or more': season(d, [6, 7, 8], 20)}
    Y = {k: (*years(q), True) for k, q in Q.items()}
    s, k, mean, _ = Y['summer']
    Y['summer, 1991-2002 alone'] = (s[s.index <= 2002], k, mean, True)
    Y['summer, 2012 on alone'] = (s[s.index >= 2012], k, mean, True)
    Y['summer, careless, gauge change ignored'] = (
        *years(season(d, [6, 7, 8]), eras=False), False)
    Y['winter, careless, gauge change ignored'] = (
        *years(season(d, [12, 1, 2]), eras=False), False)
    Y['summer, without Tallinn-Harku and Tartu-Tõravere'] = (
        *years(season(d[~d.id.isin(['AJHARK01', 'AJTART01'])], [6, 7, 8])), True)
    Y['summer, west of 25.5E'] = (*years(season(d[d.lon < 25.5], [6, 7, 8]),
                                          wide=8), True)
    Y['summer, east of 25.5E'] = (*years(season(d[d.lon >= 25.5], [6, 7, 8]),
                                          wide=8), True)
    x = s.index.values
    e = era(x)
    r = s.values.copy()
    b = trend(s, 1)[0]
    r -= b / 10 * (x - x.mean())
    for q in (1, 2):
        r[e == q] -= r[e == q].mean()
    with ProcessPoolExecutor(6) as X:
        A = list(X.map(job, [(a, b, c, 10000, f) for a, b, c, f in Y.values()]))
        F = [list(X.map(fake, [(i + 10 * j, x, r, w * mean / 100, 40)
                               for i in range(5)]))
             for j, w in enumerate((0, 2, 3, 5))]
    for q, a in zip(Y, A):
        R[q] = a
        print(q, a, flush=True)
    for q, f in zip(('made up, no change: passes, percent',
                     'made up, 2 percent per decade: found, percent',
                     'made up, 3 percent per decade: found, percent',
                     'made up, 5 percent per decade: found, percent'), F):
        R[q] = sum(f) / 2
        print(q, R[q])
    t = (100 * s / mean).round(1)
    R['yearly summer, percent from average'] = {str(a): float(c)
                                                for a, c in t.items()}
    json.dump(R, open(os.path.join(HERE, 'result.json'), 'w'),
              indent=1, ensure_ascii=False)
    t.rename_axis('year').rename('summer_percent').to_csv(
        os.path.join(HERE, 'years.csv'), lineterminator='\n')
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'figure.facecolor': '#0d1117', 'axes.facecolor': '#0d1117',
                         'text.color': '#dbe2ea', 'axes.labelcolor': '#dbe2ea',
                         'xtick.color': '#9aa7b5', 'ytick.color': '#9aa7b5',
                         'axes.edgecolor': '#2b3442', 'font.size': 12})
    p, a = plt.subplots(figsize=(11, 4.6), layout='constrained')
    a.bar(t.index, t.values,
          color=['#4aa3ff' if c > 0 else '#c9a26b' for c in t], width=.8)
    a.axvspan(2002.5, 2011.5, color='#2b3442', lw=0)
    a.text(2007, t.max(), 'new gauges\nleft out', ha='center', va='top')
    a.set(title='Summer rain in Estonia, compared with the average summer',
          ylabel='Percent more or less')
    a.spines[['top', 'right']].set_visible(False)
    p.savefig(os.path.join(HERE, 'summers.png'), dpi=130)
