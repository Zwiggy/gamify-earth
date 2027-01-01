"""Second part: (1) does a MERLIN strike fall near an old CGLSS strike more often than chance gives (plan.md, other test 2)?
(2) added after the results: which spots on dry land, far from listed obstacles, are hit on the most different days, and what is left without them?
usage: python3 countries/US/repeat/cross.py FOLDER OUT.json SPOTS.csv"""
import json, os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, test as T
from scipy.stats import poisson


def two(ya, xa, B, A): c = T.cross(T.grid(ya, xa), B); return c[T.NEAR].sum() / A[0] / (c[T.RING].sum() / A[1])
def job(q): seed, n, W, B, M, A = q; g = np.random.default_rng(seed); return [two(*T.moved(*W.T, M, g)[:2], B, A) for _ in range(n)]


def spots(m, c, M, near):
    """Dry-land places hit on more different days than their surroundings: days within 100 m, against twelve circles of the same size 450 m away"""
    from scipy.spatial import cKDTree
    a = m.drop_duplicates(['y', 'x', 'd']); yx = np.c_[a.y * T.MY, a.x * T.MX]; t = cKDTree(yx); D = a.d.values; o = c.drop_duplicates(['y', 'x', 'd']); to = cKDTree(np.c_[o.y * T.MY, o.x * T.MX]); Do = o.d.values
    days = lambda tree, d, q: np.array([len(set(d[i])) for i in tree.query_ball_point(q, 100)]); turn = np.arange(12) * np.pi / 6; ring = 450 * np.c_[np.sin(turn), np.cos(turn)]
    k = M[a.y.values, a.x.values]; L = yx[k]; n = t.query_ball_point(L, 100, return_length=True); e = (t.query_ball_point(L, 600, return_length=True) - t.query_ball_point(L, 300, return_length=True)) / 27; Q = L[poisson.sf(n - 1, np.maximum(e, 1)) < 1e-2]; R = []
    for q in Q:
        v = days(t, D, q[None])[0]; w = days(t, D, q + ring); R.append((*q, v, w.mean(), w.max(), poisson.sf(v - 1, max(w.mean(), .5))))
    K = pd.DataFrame(R, columns=['y', 'x', 'days', 'around', 'around_most', 'p']).sort_values('p'); keep = []
    for r in K.itertuples(index=False):
        if r.p > 1e-4: break
        if all(np.hypot(r.y - b.y, r.x - b.x) > 250 for b in keep): keep.append(r)
    K = pd.DataFrame(keep); q = K[['y', 'x']].values; K['old_days'] = days(to, Do, q); K['old_around'] = [days(to, Do, v + ring).mean().round(1) for v in q]; K['lat'], K['lon'] = (K.y / T.MY + T.Y0) / 3600, (K.x / T.MX + T.X0) / 3600; K['listed_obstacle_m'] = near[np.rint(K.y / T.MY).astype(int), np.rint(K.x / T.MX).astype(int)].round().astype(int)
    print(len(Q), 'looked at,', len(K), 'spots under 1e-4, out of', len(L), 'strikes'); K = K.drop(columns=['y', 'x']).round({'around': 1, 'lat': 5, 'lon': 5}); K['p'] = K.p.map('{:.0e}'.format); print(K.head(25).to_string()); print('all spots together: old network', K.old_days.sum(), 'days, around', round(K.old_around.sum(), 1)); return K


if __name__ == '__main__':
    P = sys.argv[1].rstrip('/') + '/'; d = pd.read_pickle(P + 'all.pkl').drop_duplicates(['t', 'lat', 'lon', 'ka']); G, near, o = T.ground(P + 'geo/')
    d['y'], d['x'] = np.rint(d.lat * 3600).astype(int) - T.Y0, np.rint(d.lon * 3600).astype(int) - T.X0; d = d[(d.y >= 0) & (d.y < T.NY) & (d.x >= 0) & (d.x < T.NX) & (d.a <= .2)]; d['d'] = (d.t.dt.normalize() - pd.Timestamp('2010-01-01')).dt.days
    m, c = d[d.net == 'Merli'], d[(d.net == 'CGLSS') & (d.a > 0)]; W = m[['y', 'x', 'd']].values.astype(int); W = W[T.thin(W[:, 0], W[:, 1], near, np.random.default_rng(5))]; R = {}
    with ProcessPoolExecutor(6) as X:
        for k, M in G.items():
            a = T.auto(M.astype(float)); A = a[T.NEAR].sum(), a[T.RING].sum(); q, w = m[M[m.y.values, m.x.values]], c[M[c.y.values, c.x.values]]; B = T.grid(w.y.values, w.x.values); t = two(q.y.values, q.x.values, B, A)
            z = np.array(sum(X.map(job, [(50 + i, 50, W, B, M, A) for i in range(20)]), [])); R[f'across-{k}'] = dict(merlin=len(q), cglss=len(w), ratio=round(float(t), 4), copies_middle=round(float(np.median(z)), 4), copies_95=[round(float(v), 4) for v in np.percentile(z, [2.5, 97.5])], chance=round(float((1 + (z >= t).sum()) / 1001), 4)); print(k, R[f'across-{k}'], flush=True)
    json.dump(R, open(sys.argv[2], 'w'), indent=1)
    spots(m, c, G['land'], near).to_csv(sys.argv[3], index=False, lineterminator='\n')
