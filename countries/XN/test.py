"""Northern Cyprus: does the land get more or less lightning than the sea, and does the season decide? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py wglc_timeseries_05m_monthly.nc FLASHMAP_Daily_CG_Strokes_2019_2025.nc
The north alone is only about 80 by 20 km with a long tail, so the first test is on the whole island: its land against the sea within
75 km of it. The second is the north against the rest of the island. Both are run season by season in WGLC (5 arc-minutes, 2010-2025) and
FLASHMAP (0.25 degree, 2019-2025). The range (95 %) comes from resampling whole years, 2,000 times.
Chance: the island's shape moved to every place in the sea around (31-37 N, 27.5-36 E) where all of it is water at least 25 km from land,
against the sea within 75 km of the moved shape. Places overlap, so they are not that many separate trials."""
import os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, '..', '..', 'tools')]
from common import BORDERS
from fetch import read
import netCDF4
BOX = 27.5, 31.0, 36.0, 37.0
RNG = np.random.default_rng(1)
SEASONS = (('All year', range(1, 13)), ('June to August', (6, 7, 8)), ('September to November', (9, 10, 11)), ('December to February', (12, 1, 2)), ('March to May', (3, 4, 5)))


def run(name, G, X, Y, step):
    """G: strokes by year, month, lat, lon."""
    P, KM2 = np.c_[X.ravel(), Y.ravel()], (111.19 * step) ** 2 * np.cos(np.radians(Y))
    ny = len(G)

    def ins(cc):
        m = np.zeros(len(P), bool)
        for r in BORDERS[cc]['rings']:
            r = np.array(r)
            if r[:, 0].max() > BOX[0] and r[:, 0].min() < BOX[2] and r[:, 1].max() > BOX[1] and r[:, 1].min() < BOX[3]:
                m |= Path(r).contains_points(P)
        return m.reshape(X.shape)
    land = np.any([ins(c) for c in BORDERS], axis=0)
    north, south = ins('XN'), ins('CY')

    def grow(m, km):
        o = np.zeros(m.shape, bool)
        for y, x in zip(Y[m], X[m]):
            o |= np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km
        return o
    isl = north | south
    if step < .1:                                  # the strip between the two outlines (the buffer zone) is land too
        isl |= grow(north, 10) & grow(south, 10) & ~grow(~(grow(north, 10) | grow(south, 10)), 10)
    sea = ~land & ~isl

    def ratio(a, b, mm):
        A, B = (G[:, [m - 1 for m in mm]][..., q].sum((1, 2)) / KM2[q].sum() for q in (a, b))
        k = RNG.multinomial(ny, np.full(ny, 1 / ny), 2000)
        lo, hi = np.percentile((k @ A) / np.maximum(k @ B, 1e-12), [2.5, 97.5])
        return A.sum() / ny, B.sum() / ny, A.sum() / B.sum(), lo, hi, int((A > B).sum())
    ring = grow(isl, 75) & sea
    away = ~grow(land | isl, 25)
    I = np.argwhere(isl)
    o = I.min(0)
    I = I - o
    places = []
    for a in range(X.shape[0] - I[:, 0].max()):
        for b in range(X.shape[1] - I[:, 1].max()):
            if away[I[:, 0] + a, I[:, 1] + b].all():
                m = np.zeros(X.shape, bool); m[I[:, 0] + a, I[:, 1] + b] = True
                places.append((m, grow(m, 75) & sea & ~m))
    print(f'\n{name}: cells in the north {int(north.sum())}, in the rest of the island {int(south.sum())}, sea around {int(ring.sum())} | places at sea the shape fits: {len(places)}')
    print('| What | Season | Strokes per km2 a year | Beside it | Times | Range | Years above 1 | Moved shape, middle and 95 % | Moved shapes as far, same side |\n|---|---|---|---|---|---|---|---|---|')
    for what, a, b in (('The island against the sea around', isl, ring), ('The north against the sea around the island', north, ring), ('The north against the rest of the island', north, south)):
        for s, mm in SEASONS:
            p, q, r, lo, hi, up = ratio(a, b, mm)
            c = ['', '']
            if what.startswith('The island') and places:
                T = G[:, [m - 1 for m in mm]].sum((0, 1))
                v = np.array([(T[m].sum() / KM2[m].sum()) / (T[n].sum() / KM2[n].sum()) for m, n in places])
                c = [f'{np.median(v):.2f}, {np.percentile(v, 2.5):.2f}-{np.percentile(v, 97.5):.2f}', f'{int((v >= r).sum() if r >= 1 else (v <= r).sum())} of {len(v)}']
            print(f'| {what} | {s} | {p:.3g} | {q:.3g} | {r:.2f} | {lo:.2f}-{hi:.2f} | {up} of {ny} | {c[0]} | {c[1]} |')


lat, lon, months, n, _ = read(sys.argv[1], BOX)
X, Y = np.meshgrid(lon, lat)
run('WGLC, 2010-2025', n.reshape(len(months) // 12, 12, *X.shape), X, Y, 1 / 12)
ds = netCDF4.Dataset(sys.argv[2])
la, lo = np.array(ds['lat'][:]), np.array(ds['lon'][:])
i, j = np.where((la >= BOX[1]) & (la < BOX[3]))[0], np.where((lo >= BOX[0]) & (lo < BOX[2]))[0]
t = netCDF4.num2date(ds['time'][:], ds['time'].units)
B = np.zeros((7, 12, len(i), len(j)))
for v in ('CG_positive_stroke_count', 'CG_negative_stroke_count'):
    for a in range(0, len(t), 285):
        q = np.nan_to_num(np.ma.filled(ds[v][a:a + 285, i[0]:i[-1] + 1, j[0]:j[-1] + 1], 0))
        for d, z in zip(t[a:a + 285], q):
            B[d.year - 2019, d.month - 1] += z
X, Y = np.meshgrid(lo[j] + .125, la[i] + .125)          # lat and lon are the south-west corners of the cells
run('FLASHMAP, 2019-2025', B, X, Y, .25)
