"""Is the sea catching up with the rising land of Finland? Follows plan.md.
usage: python3 sealevel/FI/test.py FOLDER     FOLDER: the years from fetch.py, and psmsl/ with ID.rlrdata, list.txt (PSMSL, station list) and midas.txt (Nevada Geodetic Laboratory)
needs numpy, pandas, scipy. Writes result.json, years.csv and rates.csv. About a minute."""
import glob, importlib.util, json, os, sys
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
from scipy.stats import rankdata
HERE = os.path.dirname(os.path.abspath(__file__)); _s = importlib.util.spec_from_file_location('snowtest', HERE + '/../../snow/FI/test.py'); W = importlib.util.module_from_spec(_s); _s.loader.exec_module(W)
NOW = {14: 'Helsinki', 57: 'Vaasa', 71: 'Hanko', 79: 'Oulu', 172: 'Pori', 194: 'Pietarsaari', 229: 'Kemi', 239: 'Turku', 240: 'Raahe', 249: 'Föglö', 285: 'Kaskinen', 315: 'Hamina', 376: 'Rauma'}


def months(D):
    A = []
    for i in NOW:
        q = pd.read_csv(f'{D}/psmsl/{i}.rlrdata', sep=';', header=None, usecols=[0, 1], names=['t', 'mm']); q = q[q.mm > -9999]; A.append(pd.DataFrame(dict(g=i, y=q.t.astype(int), m=((q.t % 1) * 12).astype(int) + 1, mm=q.mm.astype(float))))
    return pd.concat(A, ignore_index=True)


def yearly(d):
    d = d.assign(v=d.mm - d.groupby(['g', 'm']).mm.transform('mean') + d.groupby('g').mm.transform('mean')); q = d.groupby(['g', 'y']).v.agg(['mean', 'size']).reset_index(); return q[q['size'] >= 11].rename(columns={'mean': 'v'})[['g', 'y', 'v']]


def common(q, least):
    """Every gauge its own level and steady rate; what is left and shared is the curve. Exact least squares"""
    while True:
        n = len(q); q = q[q.groupby('y').g.transform('size') >= least]; q = q[q.groupby('g').y.transform('size') >= 20]
        if len(q) == n: break
    g, G = pd.factorize(q.g); y, Y = pd.factorize(q.y, sort=True); Y = np.asarray(Y, float); x = q.y.values - Y.mean(); M = np.zeros((len(q), 2 * len(G) + len(Y))); k = np.arange(len(q)); M[k, g] = 1; M[k, len(G) + g] = x; M[k, 2 * len(G) + y] = 1
    c = np.linalg.lstsq(M, q.v.values, rcond=None)[0][2 * len(G):]; z = np.asarray(Y, float); return pd.Series(c - np.polyval(np.polyfit(z, c, 1), z), index=Y.astype(int)), len(G)


def bend(x, V):
    """Average rate of the last half minus the first half, from a parabola. V: one curve in every row"""
    u = x - x.mean(); return np.polynomial.polynomial.polyfit(u, np.atleast_2d(V).T, 2)[2] * (x[-1] - x[0])


def noise(g, x, sd, ph, n):
    N = int(x[-1] - x[0]) + 1; e = g.normal(0, sd, (n, N)); s = np.sqrt(1 - ph * ph)
    for i in range(1, N): e[:, i] = ph * e[:, i - 1] + s * e[:, i]
    return e[:, (x - x[0]).astype(int)]


def memory(x, v):
    r = v - np.polyval(np.polyfit(x, v, 2), x); near = np.diff(x) == 1; return r.std(ddof=3), max(0., float(np.corrcoef(r[1:][near], r[:-1][near])[0, 1]))


def chance(g, x, v, n):
    sd, ph = memory(x, v); b = bend(x, v)[0]; return b, 100 * (1 + (abs(bend(x, noise(g, x, sd, ph, n))) >= abs(b)).sum()) / (n + 1), sd, ph


def bendtest(a):
    name, s, k, seed = a; x = s.index.values.astype(float); b, c, sd, ph = chance(np.random.default_rng(seed), x, s.values, 10000); half = np.std(bend(x, noise(np.random.default_rng(seed + 50), x, sd, ph, 4000))) * 1.96
    return name, dict(years=f'{int(x[0])}-{int(x[-1])}', n_years=len(x), gauges=k, last_half_minus_first_mm_a_year=round(float(b), 2), range_95=[round(float(b - half), 2), round(float(b + half), 2)], chance_percent=round(float(c), 2), scatter_mm=round(float(sd), 1), memory=round(ph, 2))


def made(a):
    x, sd, ph, true, seed = a; g = np.random.default_rng(seed); u = x - x.mean(); V = noise(g, x, sd, ph, 150) + true / (x[-1] - x[0]) * u ** 2; return sum(chance(g, x, v, 500)[1] < 5 for v in V)


def km(a, b, c, d): a, b, c, d = map(np.radians, (a, b, c, d)); return 12742 * np.arcsin(np.sqrt(np.sin((c - a) / 2) ** 2 + np.cos(a) * np.cos(c) * np.sin((d - b) / 2) ** 2))


def hours(D):
    d = pd.concat([pd.read_csv(f, usecols=['id', 'name', 'time', 'cm'], dtype={'id': str}) for f in sorted(glob.glob(D + '/[12]*.csv'))], ignore_index=True); d['y'] = d.time.str[:4].astype(int); d['m'] = d.time.str[5:7].astype(int); return d


if __name__ == '__main__':
    D = sys.argv[1]; R = {}; M = months(D); q = yearly(M); pos = {int(l.split(';')[0]): (float(l.split(';')[1]), float(l.split(';')[2])) for l in open(D + '/psmsl/list.txt') if l.strip()}
    s, k = common(q, 8); main = 'all gauges (main test)'; J = {main: (s, k), 'without the first ten years': common(q[q.y > s.index[0] + 9], 8), 'without the last ten years': common(q[q.y <= s.index[-1] - 10], 8)}
    N = q.g.map(lambda i: pos[i][0]); J['south of 62 degrees'] = common(q[N < 62], 4); J['north of 62 degrees'] = common(q[N >= 62], 4)
    H = hours(D); R['hours'] = len(H); R['gauges'] = int(H.id.nunique()); R['hours_from'], R['hours_to'] = H.time.min(), H.time.max()
    with ProcessPoolExecutor(6) as X:
        sd, ph = memory(s.index.values.astype(float), s.values); F = {w: [X.submit(made, (s.index.values.astype(float), sd, ph, w, 900 + 10 * w + i)) for i in range(2)] for w in (0, 1, 2)}
        R['bend'] = dict(X.map(bendtest, [(n, *v, i) for i, (n, v) in enumerate(J.items())])); R['made up, true change in mm a year: found, percent'] = {str(w): round(sum(f.result() for f in F[w]) / 3, 1) for w in F}
    # 2: the rate of the sea against the rise of the ground
    p = q.pivot(index='y', columns='g', values='v').dropna(); R['rate_years'] = f'{p.index[0]}-{p.index[-1]}, {len(p)} years'; rate = {i: np.polyfit(p.index, p[i], 1)[0] for i in p}; P = []
    for l in open(D + '/psmsl/midas.txt'):
        a = l.split(); P.append((a[0], float(a[24]), (float(a[25]) + 180) % 360 - 180, float(a[4]), float(a[10]) * 1000, float(a[13]) * 1000))
    P = [a for a in P if a[3] >= 8 and 59 < a[1] < 67 and 17 < a[2] < 31]; T = []
    for i in rate:
        f = min(P, key=lambda a: km(*pos[i], a[1], a[2])); dist = float(km(*pos[i], f[1], f[2])); z = q[(q.g == i) & (q.y > q.y.max() - 30)]; T.append(dict(id=i, name=NOW[i], lat=pos[i][0], lon=pos[i][1], rate_all=round(rate[i], 2), ground=round(f[4], 2) if dist <= 60 else '', gps=f[0], km=round(dist, 1), rate_30=round(float(np.polyfit(z.y, z.v, 1)[0]), 2), years_30=f'{z.y.min()}-{z.y.max()}', first=int(q[q.g == i].y.min())))
    T = pd.DataFrame(T).sort_values('lat'); T.to_csv(HERE + '/rates.csv', index=False, lineterminator='\n'); print(T.to_string()); U = T[T.ground != '']; a, b = rankdata(-U.rate_all), rankdata(U.ground.astype(float)); r = np.corrcoef(a, b)[0, 1]; g = np.random.default_rng(5)
    R['sinks where the ground rises'] = dict(gauges=len(U), rank_correlation=round(float(r), 3), chance_percent=round(100 * (1 + sum(np.corrcoef(a, g.permutation(b))[0, 1] >= r for _ in range(10000))) / 10001, 2)); e = U.rate_all + U.ground.astype(float); R['the sea\'s own rise, rate + ground, mm a year'] = dict(middle=round(float(e.median()), 2), lowest=round(float(e.min()), 2), highest=round(float(e.max()), 2))
    # 3: storm floods above the year's own level
    H['s'] = H.y + (H.m >= 7); w = H.groupby(['id', 's']).cm.agg(['mean', 'max', 'min', 'size']).reset_index(); w = w[w['size'] >= .9 * 8766]; f = w.assign(t=w['max'] - w['mean']).rename(columns={'id': 'place', 's': 'y'})[['place', 'y', 't']]; Y = W.years(f, 10, 8); W.T.g = np.random.default_rng(8); R['highest hour of the storm year above its mean, cm'] = W.job((8, *Y, 10000))
    # described: both sources month by month, records
    h = H.groupby(['name', 'y', 'm']).cm.agg(['mean', 'size']).reset_index(); h = h[h['size'] >= 600]; C = {}
    for i, n in NOW.items():
        z = h[h.name.str.contains(n)].merge(M[M.g == i], on=['y', 'm']); C[n] = dict(months=len(z), correlation=round(float(np.corrcoef(z['mean'], z.mm)[0, 1]), 4), spread_cm=round(float((z['mean'] - z.mm / 10).std()), 2)) if len(z) > 24 else len(z)
    R['the two sources'] = C; x = H.loc[H.groupby('id').cm.idxmax()]; l = H.loc[H.groupby('id').cm.idxmin()]; R['records'] = {n: [[c, t], [c2, t2]] for n, c, t, c2, t2 in zip(x.name, x.cm, x.time, l.cm, l.time)}
    json.dump(R, open(HERE + '/result.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False); s.round(1).rename_axis('year').rename('mm').to_csv(HERE + '/years.csv', lineterminator='\n'); print(json.dumps(R, indent=1, ensure_ascii=False))
