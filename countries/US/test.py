"""United States, lower 48: do big cities, rivers, or places where rivers meet get more lightning than the land around them?
usage: python3 test.py      after fetch.py --all, reduce.py and heights.py. Needs numpy, scipy, matplotlib. About 30 seconds.
Every 0.1 degree land cell is set against the land 30 to 80 km around it (log of the ratio), on all 23 years. "Height taken out" also
removes what height and ruggedness explain, fitted apart for east and west of 100 W. Chance: the same set of cells is slid 100 to 400 km
in 1,000 random directions over the same map, so storms and slopes stay as they are. Odd and even years are shown apart."""
import json, glob, numpy as np
from matplotlib.path import Path
from scipy.spatial import cKDTree
from fetch import DATA
S = DATA + '/'
Z = [np.load(f) for f in sorted(glob.glob(S + 'nldn-20*.npz'))]
A = Z[0]['area']; T = np.array([z['month'].sum(0) for z in Z], float); lat, lon = Z[0]['lat'], Z[0]['lon']; X, Y = np.meshgrid(lon, lat)
d = np.load(S + 'height.npz'); el, sd, ls = d['mean'], d['sd'], d['land']
P = np.c_[X.ravel(), Y.ravel()]


def rings(g):
    return [np.array(p[0]) for p in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']])]


us = np.zeros(len(P), bool)
for f in json.load(open(S + 'states.geojson'))['features']:
    p = f['properties']
    if p['iso_a2'] == 'US' and p['postal'] not in ('AK', 'HI'):
        for r in rings(f['geometry']):
            us |= Path(r).contains_points(P)
us = us.reshape(X.shape)
lk = np.zeros(len(P), bool)
for f in json.load(open(S + 'lakes.geojson'))['features']:
    for r in rings(f['geometry']):
        if r[:, 0].max() > -126 and r[:, 0].min() < -66 and r[:, 1].max() > 23 and r[:, 1].min() < 52:
            lk |= Path(r[:, :2]).contains_points(P)
lk = lk.reshape(X.shape); land = us & ~lk & (A > 0) & (ls > .5)
print('land cells', land.sum(), 'lake cells', (lk & (A > 0)).sum())


def disc(a, km):
    out = np.zeros(a.shape); c = np.cumsum(np.pad(a, ((0, 0), (1, 0))), 1); R = int(km / 11.119); j = np.arange(a.shape[1])
    for i in range(a.shape[0]):
        cs = np.cos(np.radians(lat[i]))
        for dy in range(-R, R + 1):
            k = i + dy
            if 0 <= k < a.shape[0]:
                w = int(np.sqrt(max(km ** 2 - (dy * 11.119) ** 2, 0)) / (11.119 * cs))
                out[i] += c[k][np.clip(j + w + 1, 0, a.shape[1])] - c[k][np.clip(j - w, 0, a.shape[1])]
    return out


ring = lambda a: disc(a * land, 80) - disc(a * land, 30)
AL = ring(A); N1 = np.maximum(ring(np.ones(A.shape)), 1)


def excess(t):
    with np.errstate(all='ignore'):
        e = np.log((t / A) / (ring(t) / AL))
    e[~land | ~np.isfinite(e)] = np.nan
    return e


E = {'all': excess(T.sum(0)), 'odd': excess(T[0::2].sum(0)), 'even': excess(T[1::2].sum(0))}
de = el - ring(el) / N1; ds = sd - ring(sd) / N1; east = X > -100


def adj(e, say=False):
    o = e.copy()
    for part in (east, ~east):
        q = np.isfinite(e) & part; M = np.c_[np.ones(q.sum()), de[q], ds[q], de[q] ** 2]
        b, *_ = np.linalg.lstsq(M, e[q], rcond=None); o[q] = e[q] - M @ b
        if say:
            print('height takes up share of variance %.2f' % (1 - np.var(o[q]) / np.var(e[q])), 'per 100 m x%.3f' % np.exp(100 * b[1]))
    return o


EA = {k: adj(e, k == 'all') for k, e in E.items()}
v = np.isfinite(E['odd']) & np.isfinite(E['even'])
print('odd against even years, single squares: r %.2f' % np.corrcoef(E['odd'][v], E['even'][v])[0, 1], '| height out: %.2f' % np.corrcoef(EA['odd'][v], EA['even'][v])[0, 1])
rng = np.random.default_rng(1)
SH = [(int(a), int(b)) for a, b in rng.integers(-40, 41, (6000, 2)) if 10 <= np.hypot(a, b * .78) <= 40][:1000]


def shift(ix, e):
    out = []
    for a, b in SH:
        i, j = ix[:, 0] + a, ix[:, 1] + b; k = (i >= 0) & (i < e.shape[0]) & (j >= 0) & (j < e.shape[1]); x = e[i[k], j[k]]; x = x[np.isfinite(x)]
        if len(x) >= .6 * len(ix):
            out.append(x.mean())
    return np.array(out)


def show(name, m):
    ix = np.argwhere(m & land)
    for lab, EE in (('raw', E), ('height taken out', EA)):
        g = lambda q: np.exp(np.nanmean(EE[q][ix[:, 0], ix[:, 1]])); r = np.log(g('all')); s = shift(ix, EE['all'])
        print(f'{name:36s} {lab:16s} cells {len(ix):5d} times {np.exp(r):.3f} odd {g("odd"):.3f} even {g("even"):.3f} | chance {np.exp(np.median(s)):.3f} ({np.exp(np.percentile(s, 2.5)):.3f}-{np.exp(np.percentile(s, 97.5)):.3f}) of {len(s)}, as high {(s >= r).mean():.3f}')


def near(L, km):
    m = np.zeros(A.shape, bool)
    for la, lo in L:
        m |= np.hypot((Y - la) * 111.19, (X - lo) * 111.19 * np.cos(np.radians(la))) <= km
    return m


C = []
for f in json.load(open(S + 'cities.geojson'))['features']:
    p = f['properties']
    if p['adm0_a3'] == 'USA' and p['adm1name'] not in ('Alaska', 'Hawaii'):
        C.append((p['pop_max'], p['name'], p['latitude'], p['longitude']))
C.sort(reverse=True)
big = [c for c in C if c[0] >= 1e6]; mid = [c for c in C if 2e5 <= c[0] < 1e6]; sm = [c for c in C if c[0] < 5e4]
for nm, L in ((f'cities of 1M+ ({len(big)})', big), (f'cities 0.2-1M ({len(mid)})', mid), (f'towns under 50k ({len(sm)})', sm)):
    show(nm + ', 15 km', near([c[2:] for c in L], 15))


def disk(e, la, lo):
    q = near([(la, lo)], 15) & land & np.isfinite(e)
    return e[q].mean() if q.sum() >= 4 else np.nan


spots = [(la, lo) for la in lat[5:-5:3] for lo in lon[5:-5:3] if land[int((la - 23) * 10), int((lo + 126) * 10)]]
V, e_ = np.array([disk(EA['all'], *p) for p in spots]), np.array([p[1] > -100 for p in spots])
print('each city of 1M+ by itself, height taken out, against every 15 km circle on land in its half of the country', len(spots))
for c in big:
    r = [disk(EA[k], *c[2:]) for k in ('all', 'odd', 'even')]; x = V[e_ == (c[3] > -100)]; x = x[np.isfinite(x)]
    if np.isfinite(r[0]):
        print('| %s | %.2f | %.2f | %.2f | %d of %d |' % (c[1], *np.exp(r), (x >= r[0]).sum(), len(x)))
L = []
for fn in ('rivers', 'rivers-na'):
    for f in json.load(open(S + f'{fn}.geojson'))['features']:
        g = f['geometry']; p = f['properties']
        if not g or 'Lake Centerline' in str(p.get('featurecla')):
            continue
        for l in (g['coordinates'] if g['type'] == 'MultiLineString' else [g['coordinates']]):
            l = np.array(l)[:, :2]
            if l[:, 0].max() > -126 and l[:, 0].min() < -66 and l[:, 1].max() > 23 and l[:, 1].min() < 52:
                L.append((p.get('name') or 'no.' + str(p.get('rivernum')), l))
riv = np.zeros(A.shape, bool); D = []
for n, l in L:
    s = np.vstack([np.linspace(a, b, max(2, int(np.hypot(*(b - a)) / .02) + 1)) for a, b in zip(l[:-1], l[1:])]); D.append(s)
    i = np.floor((s[:, 1] - 23) * 10).astype(int); j = np.floor((s[:, 0] + 126) * 10).astype(int); k = (i >= 0) & (i < 290) & (j >= 0) & (j < 600); riv[i[k], j[k]] = 1
allp = np.vstack(D); own = np.concatenate([np.full(len(s), q) for q, s in enumerate(D)]); tr = cKDTree(allp); J = []
for q, (n, l) in enumerate(L):
    for e in (l[0], l[-1]):
        if any(own[t] != q and L[own[t]][0] != n for t in tr.query_ball_point(e, .012)) and all(np.hypot(*(e - k)) > .05 for k in J):
            J.append(e)
J = np.array(J); con = np.zeros(A.shape, bool)
i = np.floor((J[:, 1] - 23) * 10).astype(int); j = np.floor((J[:, 0] + 126) * 10).astype(int); k = (i >= 0) & (i < 290) & (j >= 0) & (j < 600); con[i[k], j[k]] = 1
print('river lines', len(L), 'meeting points', len(J), 'cells', (con & land).sum())
show('river squares', riv); show('squares where rivers meet', con)
ix = np.argwhere(con & land & np.isfinite(EA['all'])); r_ = np.argwhere(riv & ~con & land & np.isfinite(EA['all'])); t = cKDTree(np.c_[r_[:, 0], r_[:, 1] * .78])
nb = [t.query_ball_point((a, b * .78), 9) for a, b in ix]; ok = [k for k, x in enumerate(nb) if len(x) >= 5]
for lab, e in (('raw', E['all']), ('height taken out', EA['all'])):
    real = np.mean([e[tuple(ix[k])] for k in ok]); s = np.array([np.mean([e[tuple(r_[nb[k][int(rng.integers(len(nb[k])))]])] for k in ok]) for _ in range(1000)])
    print('meeting squares against other river squares within 100 km,', lab, len(ok), '%.3f' % np.exp(real), '| random river squares %.3f (%.3f-%.3f)' % tuple(np.exp(np.percentile(s, [50, 2.5, 97.5]))), 'as high', np.mean(s >= real))
