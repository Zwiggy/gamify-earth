"""Chance tests for countries drawn from FLASHMAP, in both world networks, 2019-2025. Needs netCDF4, numpy, matplotlib.
usage: python3 tools/moved.py coast  CC FLASHMAP_FILE WGLC_FILE LAKES
       python3 tools/moved.py lakes  CC FLASHMAP_FILE WGLC_FILE LAKES 'Name' 'Name' ...
       python3 tools/moved.py islands CC FLASHMAP_FILE WGLC_FILE LAKES 'Name,lat,lon' ...
       python3 tools/moved.py places CC FLASHMAP_FILE WGLC_FILE LAKES 'Name,lat,lon' ...
coast   the country's land within 50 km of the sea against its other land within 100 km of that strip; then the same strip of cells
        moved to every inland place where at least 80 % of it falls on the country's land more than 100 km from the sea. Then single
        cells: how many of the country's cells more than 150 km from the sea have as little as the coast has on average.
lakes   a lake's cells against the land within 100 km; then its shape moved, four ways up, to places in the country where all of it
        is land and no lake is within a cell of it.
islands the land cells of the border ring that holds the point against the sea within 100 km; then its shape moved, four ways up, to
        open sea at least 50 km from any land.
places  the land cells within 25 km of a point against the land 50 to 150 km away; then the same round every land cell of the country
        and every corner between cells.
Cells are FLASHMAP's (0.25 degree; three by three WGLC cells make one). Land is any country's land without lakes. Moved places
overlap, so they are not that many separate trials. A place whose surroundings have no stroke at all in one network is left out. LAKES is Natural Earth's ne_10m_lakes.geojson."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
ROOT = os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), '..')
mode, CC, ff, wf, lf = sys.argv[1:6]
sys.path[:0] = [os.path.join(ROOT, 'tools'), os.path.join(ROOT, 'countries', CC, 'world'), os.path.join(ROOT, 'countries', CC)]
from common import BORDERS
import fetch, wglc
b = fetch.BOX
BOX = b[0] - 2, b[1] - 2, b[2] + 2, b[3] + 2
S, W, days, n = fetch.read(ff, box=BOX)
F = n.sum(0).astype(float)
_, _, months, w, _ = wglc.read(wf, box=BOX)
G = w[[k for k, m in enumerate(months) if 2019 <= m[0] <= 2025]].sum(0).reshape(len(S), 3, len(W), 3).sum((1, 3))
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]


def inside(rings):
    m = np.zeros(len(PTS), bool)
    for r in rings:
        r = np.array(r)[:, :2]
        if r[:, 0].max() > W[0] and r[:, 0].min() < W[-1] + .25 and r[:, 1].max() > S[0] and r[:, 1].min() < S[-1] + .25:
            m |= Path(r).contains_points(PTS)
    return m.reshape(X.shape)


ground = inside([r for c in BORDERS.values() for r in c['rings']])
home = inside(BORDERS[CC]['rings'])
water, shape = np.zeros(X.shape, bool), {}
for f in json.load(open(lf, encoding='utf-8'))['features']:
    g = f['geometry']
    m = inside([p[0] for p in ([g['coordinates']] if g['type'] == 'Polygon' else g['coordinates'])])
    if m.any():
        water |= m
        shape[f['properties'].get('name')] = m
land = ground & ~water


def dist(y, x):
    return np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y)))


def within(mask, km):
    out = np.zeros(X.shape, bool)
    for y, x in zip(Y[mask], X[mask]):
        out |= dist(y, x) <= km
    return out


def both(a, b):
    if min(T[b].sum() for T in (F, G)) == 0:
        return None
    return [(T[a].sum() / KM2[a].sum()) / (T[b].sum() / KM2[b].sum()) for T in (F, G)]


def show(name, real, R):
    R = [x for x in R if x]
    if not real or not R:
        print(f'| {name} | both | not testable | {len(R)} | | | | |', flush=True)
        return
    for k, net in enumerate(('FLASHMAP', 'WGLC')):
        r, v = np.array([x[k] for x in R]), real[k]
        far = (r <= v).sum() if v < 1 else (r >= v).sum()
        lo, hi = np.percentile(r, [2.5, 97.5])
        print(f'| {name} | {net} | {v:.3f} | {len(r)} | {np.median(r):.2f} | {lo:.2f}-{hi:.2f} | {r.min():.3f}-{r.max():.2f} | {far} |', flush=True)


HEAD = '| Place | Network | Times the land around | Places tried | Middle | 95 % between | Lowest and highest | As far from 1, same side |\n|---|---|---|---|---|---|---|---|'
if mode == 'coast':
    sea = ~ground
    n50, n100, n150 = within(sea, 50), within(sea, 100), within(sea, 150)
    mine = home & land
    strip, inland = mine & n50, mine & ~n100
    q, R = np.argwhere(strip), []
    for a in range(-len(S), len(S)):
        for c in range(-len(W), len(W)):
            p = q + (a, c)
            p = p[(p >= 0).all(1) & (p < X.shape).all(1)]
            if len(p) < .8 * len(q):
                continue
            hit = inland[p[:, 0], p[:, 1]]
            if hit.sum() >= .8 * len(q):
                m = np.zeros(X.shape, bool)
                m[p[hit, 0], p[hit, 1]] = True
                R.append(both(m, mine & within(m, 100) & ~m))
    print('coast cells:', int(strip.sum()), '| inland places the strip fits in:', len(R))
    if R:
        print(HEAD)
        show('The coast', both(strip, mine & within(strip, 100) & ~strip), R)
    far = mine & ~n150
    if not far.any():
        sys.exit('no cell of the country is more than 150 km from the sea')
    for T, net in ((F, 'FLASHMAP'), (G, 'WGLC')):
        v, e = T[strip].sum() / KM2[strip].sum(), (T / KM2)[far]
        print(net, '| cells more than 150 km from the sea:', len(e), '| with as little as the coast on average:', int((e <= v).sum()), '| the darkest of them, times the coast:', round(float(e.min() / v), 2))
elif mode == 'islands':
    sea = ~ground
    free = sea & ~within(ground, 50)
    print(HEAD)
    for arg in sys.argv[6:]:
        name, y, x = arg.split(',')
        ring = [r for r in BORDERS[CC]['rings'] if Path(np.array(r)[:, :2]).contains_point((float(x), float(y)))]
        assert len(ring) == 1, name
        L = inside(ring)
        if not L.any():
            show(f'{name} (0 cells)', None, [])
            continue
        q = np.argwhere(L)
        q = q - q.min(0)
        h, wd = q.max(0)
        R, seen = [], set()
        for Q in (q, np.c_[h - q[:, 0], q[:, 1]], np.c_[q[:, 0], wd - q[:, 1]], np.c_[h - q[:, 0], wd - q[:, 1]]):
            key = tuple(sorted(map(tuple, Q.tolist())))
            if key in seen:
                continue
            seen.add(key)
            for a in range(0, len(S) - h, 2):
                for c in range(0, len(W) - wd, 2):
                    if free[Q[:, 0] + a, Q[:, 1] + c].all():
                        m = np.zeros(X.shape, bool)
                        m[Q[:, 0] + a, Q[:, 1] + c] = True
                        R.append(both(m, within(m, 100) & sea & ~m))
        show(f'{name} ({int(L.sum())} cells)', both(L, within(L, 100) & sea), R)
elif mode == 'lakes':
    dry = home & land & ~within(water, 28)
    print(HEAD)
    for name in sys.argv[6:]:
        L = shape[name]
        q = np.argwhere(L)
        q = q - q.min(0)
        h, wd = q.max(0)
        R, seen = [], set()
        for Q in (q, np.c_[h - q[:, 0], q[:, 1]], np.c_[q[:, 0], wd - q[:, 1]], np.c_[h - q[:, 0], wd - q[:, 1]]):
            key = tuple(sorted(map(tuple, Q.tolist())))
            if key in seen:
                continue
            seen.add(key)
            for a in range(0, len(S) - h, 2):
                for c in range(0, len(W) - wd, 2):
                    if dry[Q[:, 0] + a, Q[:, 1] + c].all():
                        m = np.zeros(X.shape, bool)
                        m[Q[:, 0] + a, Q[:, 1] + c] = True
                        R.append(both(m, within(m, 100) & land & ~m))
        show(f'{name} ({int(L.sum())} cells)', both(L, within(L, 100) & land), R)
else:
    def place(y, x):
        d = dist(y, x)
        a = (d <= 25) & land
        return both(a, (d >= 50) & (d <= 150) & land) if a.any() else None
    R = [place(y + e, x + e) for y, x in zip(Y[home & land], X[home & land]) for e in (0, .125)]
    R = [r for r in R if r]
    print(HEAD)
    for a in sys.argv[6:]:
        name, y, x = a.split(',')
        show(name, place(float(y), float(x)), R)
