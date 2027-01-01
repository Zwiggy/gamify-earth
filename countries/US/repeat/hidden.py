"""How much real coming-back could the test miss? Made-up data: a share of the strikes is put on fixed spots, each hit 5 times on different days, and blurred by the files' own error ellipses.
usage: python3 countries/US/repeat/hidden.py FOLDER RESULT.json (from test.py; the answer is added to it)"""
import json, os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, test as T


def one(q):
    seed, f, W, a, b, M, A = q; g = np.random.default_rng(seed); y, x, d = T.moved(*W.T, M, g); n = int(f * len(y)); i = g.choice(len(y), n, False); s = g.choice(len(y), n // 5 + 1); u = s[np.arange(n) // 5]
    e = g.integers(0, len(a), n); t = g.uniform(0, np.pi, n); p, r = g.normal(0, a[e] * 1e3 / 1.177), g.normal(0, b[e] * 1e3 / 1.177); y2, x2 = y.copy(), x.copy()      # the ellipse holds half of the strikes
    y2[i] = y[u] + np.rint((p * np.sin(t) + r * np.cos(t)) / T.MY).astype(int); x2[i] = x[u] + np.rint((p * np.cos(t) - r * np.sin(t)) / T.MX).astype(int); k = (y2 >= 0) & (y2 < T.NY) & (x2 >= 0) & (x2 < T.NX); k[k] = M[y2[k], x2[k]]; return f, T.ratio(y2[k], x2[k], d[k], A)[0]


if __name__ == '__main__':
    P = sys.argv[1].rstrip('/') + '/'; d = pd.read_pickle(P + 'all.pkl').drop_duplicates(['t', 'lat', 'lon', 'ka']); d = d[d.net == 'Merli']; G, near, o = T.ground(P + 'geo/'); d['y'], d['x'] = np.rint(d.lat * 3600).astype(int) - T.Y0, np.rint(d.lon * 3600).astype(int) - T.X0
    d = d[(d.y >= 0) & (d.y < T.NY) & (d.x >= 0) & (d.x < T.NX) & (d.a <= .2)]; W = np.c_[d.y, d.x, (d.t.dt.normalize() - d.t.min().normalize()).dt.days]; W = W[T.thin(W[:, 0], W[:, 1], near, np.random.default_rng(5))]; M = G['land']; m = T.auto(M.astype(float)); A = m[T.NEAR].sum(), m[T.RING].sum()
    a, b = np.maximum(d.a.values, .05)[:200000], np.maximum(d.b.values, .05)[:200000]; J = [(i, f, W, a, b, M, A) for f in (0, .01, .02, .03, .05) for i in range(60)]
    with ProcessPoolExecutor(6) as X: R = pd.DataFrame(list(X.map(one, J)), columns=['share', 'ratio'])
    top = R.ratio[R.share == 0].quantile(.95); q = R[R.share > 0].groupby('share').ratio.agg(['median', lambda v: round(float((v > top).mean()), 2)]); q.columns = ['ratio', 'found']; print(top, q.to_string()); r = json.load(open(sys.argv[2])); r['hidden'] = {f'{100 * s:.0f} % of strikes on spots hit 5 times': dict(ratio=round(float(v.ratio), 4), found=float(v.found)) for s, v in q.iterrows()}; json.dump(r, open(sys.argv[2], 'w'), indent=1)
