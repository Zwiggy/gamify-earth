"""Does the spring flood come earlier in Finland's rivers, and do its lakes rise less in spring? Follows rivers/FI/plan.md and levels/FI/plan.md.
usage: python3 rivers/FI/test.py flow|level CLEAN.csv     needs numpy, pandas, matplotlib. Writes result.json, years.csv and a picture into rivers/FI or levels/FI
The yearly figure and the shuffles are the snow's and the sea's own, from snow/FI/test.py and sea/FI/test.py."""
import importlib.util, json, os, sys
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); _s = importlib.util.spec_from_file_location('snowtest', HERE + '/../../snow/FI/test.py'); W = importlib.util.module_from_spec(_s); sys.modules['snowtest'] = W; _s.loader.exec_module(W)
SEEN, WIDE = 20, 8


def grids(path):
    """One table per place: a row for each year, 366 columns (29 February is dropped, so 365 are used)"""
    d = pd.read_csv(path, usecols=['id', 'day', 'value', 'part']); t = pd.to_datetime(d.day); k = (t.dt.month == 2) & (t.dt.day == 29); d, t = d[~k], t[~k]; leap = t.dt.is_leap_year & (t.dt.month > 2)
    d = d.assign(y=t.dt.year.values, j=(t.dt.day_of_year - leap).values - 1); O = {}      # a stretch with its own zero point is a place of its own
    for (i, h), q in d.groupby(['id', 'part']): a = q.y.min(); G = np.full((q.y.max() - a + 1, 365), np.nan); G[q.y - a, q.j] = q.value; O[i, h] = a, G
    return O


def full(G, a, b): return np.isfinite(G[:, a:b]).mean(1) >= .9
def fill(v): i = np.arange(len(v)); k = np.isfinite(v); return np.interp(i, i[k], v[k])


def flow(i, a, G):
    """Every yearly figure of a river place"""
    R = []; Y = a + np.arange(len(G)); h, w = 181, 59; T = full(G, 0, h)
    for r, y in zip(G[T], Y[T]):
        v = fill(r[:h]); c = v.cumsum()
        if c[-1] > 0: R += [(i, y, 'mid', float(np.interp(.5, c / c[-1], np.arange(h) + 1.))), (i, y, 'peak', int(v.argmax()) + 1), (i, y, 'high', v.max())]
    Q = np.vstack([np.full(365, np.nan), G])[:-1]; U = np.hstack([Q[:, 334:], G[:, :w]])           # December of the year before, January, February
    for q, X, k in (('winter', U, full(U, 0, U.shape[1])), ('year', G, full(G, 0, 365))): R += [(i, y, q, np.nanmean(r)) for r, y in zip(X[k], Y[k])]
    k = full(G, 151, 273); R += [(i, y, 'low', np.convolve(fill(r[151:273]), np.ones(7) / 7, 'valid').min()) for r, y in zip(G[k], Y[k])]
    return R


def level(i, a, G):
    """Every yearly figure of a lake place. The top is searched from 1 March to 31 August, the bottom from 1 January to the top"""
    R = []; Y = a + np.arange(len(G)); T = full(G, 0, 243)
    for r, y in zip(G[T], Y[T]): v = fill(r[:243]); p = 59 + int(v[59:].argmax()); R += [(i, y, 'rise', v[p] - v[:p + 1].min()), (i, y, 'peak', p + 1)]
    k = full(G, 0, 365) & full(G, 0, 90); return R + [(i, y, 'winter', np.nanmean(r[:90]) - np.nanmean(r)) for r, y in zip(G[k], Y[k])]


def tables(path, f):
    A = pd.read_csv(path, usecols=['id', 'name', 'lat', 'water', 'basin', 'number', 'regulated'], dtype={'number': str, 'regulated': str, 'water': str}).drop_duplicates('id').set_index('id')
    d = pd.DataFrame([(*r, h) for (i, h), (a, G) in grids(path).items() for r in f(i, a, G)], columns=['place', 'y', 'q', 't', 'part']); d['share'] = 100 * d.t / d.groupby(['place', 'part', 'q']).t.transform('mean'); return A, d


def pick(d, q, places=None, share=False):
    q = d[d.q == q]; q = q if places is None else q[q.place.isin(places)]; q = q.assign(place=q.place * 10 + q.part); q = q[['place', 'y', 't']] if not share else q[['place', 'y', 'share']].rename(columns={'share': 't'}); return q[np.isfinite(q.t)]


if __name__ == '__main__':
    kind, path = sys.argv[1:3]; A, d = tables(path, flow if kind == 'flow' else level); free = A.index[A.regulated == 'no']; other = A.index[A.regulated != 'no'] if kind == 'flow' else A.index[A.regulated.notna() & (A.regulated != 'no')]; S, N = A.index[A.lat < 64], A.index[A.lat >= 64]; OUT = HERE if kind == 'flow' else HERE + '/../../levels/FI'
    def Q(q, places=free, share=False, wide=WIDE): return W.years(pick(d, q, places, share), SEEN, wide)
    R = {'places': len(A), 'unregulated places': len(free)}
    if kind == 'flow':
        M = "middle of the half-year's water, day of the year"; Y = {M: Q('mid'), 'day of the highest flow': Q('peak'), 'highest flow, percent of usual': Q('high', share=True), 'winter flow, percent of usual': Q('winter', share=True), 'summer low flow, percent of usual': Q('low', share=True), 'whole year, percent of usual': Q('year', share=True),
            M + ', south of 64 degrees': Q('mid', free.intersection(S), wide=5), M + ', north of 64 degrees': Q('mid', free.intersection(N), wide=5), M + ', places that may be regulated': Q('mid', other)}; made = (-1, -2)
    else:
        G = pd.read_csv(OUT + '/regulated.csv', dtype=str); near = {n[:4] for n in G.lake_number.dropna()}; strict = free[~A.number[free].str[:4].isin(near)]; R['strictly unregulated places'] = len(strict)
        M = 'spring rise, cm'; Y = {M: Q('rise'), 'day of the highest level': Q('peak'), 'winter against the year, cm': Q('winter'), M + ', stricter list': Q('rise', strict), M + ', south of 64 degrees': Q('rise', free.intersection(S), wide=5), M + ', north of 64 degrees': Q('rise', free.intersection(N), wide=5), M + ', regulated lakes': Q('rise', other)}; made = (-1, -2)
        g = A.regulated[A.regulated.str.isdigit()].astype(int); q = pick(d, 'rise', g.index); f = (q.place // 10).map(g); b, c = q[q.y < f].groupby('place').t.agg(['mean', 'size']), q[q.y > f].groupby('place').t.agg(['mean', 'size']); k = b.index[b['size'] >= 10].intersection(c.index[c['size'] >= 10])
        R['regulated lakes with 10 years on both sides'] = {'places': len(k), 'middle rise before, cm': round(float(b['mean'][k].median()), 1), 'middle rise after, cm': round(float(c['mean'][k].median()), 1), 'grew at': int((c['mean'][k] > b['mean'][k]).sum())}; print(R['regulated lakes with 10 years on both sides'])
    print(R, flush=True); W.run(Y, M, made, R); s = Y[M][0]
    if kind == 'flow':
        t = pick(d, 'mid', [1406]).set_index('y').t.sort_index(); R['Tornio river at Karunki alone'] = W.job((5, t, 1, float(t.mean()), 2000)); print('Karunki', R['Tornio river at Karunki alone'])
    R['yearly ' + M] = {str(a): round(float(b), 1) for a, b in s.items()}; json.dump(R, open(OUT + '/result.json', 'w'), indent=1); s.round(1).rename_axis('year').rename('value').to_csv(OUT + '/years.csv', lineterminator='\n')
    W.draw(s, OUT + ('/spring.png' if kind == 'flow' else '/rise.png'), "The middle of the spring water in Finland's unregulated rivers, against the average year" if kind == 'flow' else "How much Finland's unregulated lakes rise in spring, against the average year", 'Days later (up) or earlier (down)' if kind == 'flow' else 'Centimetres', '#6fb7ff', '#f2a33a')
