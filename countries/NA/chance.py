"""Namibia: could a strip of the coast's size and shape be this dark by chance? Added in review. Needs numpy and matplotlib.
usage: python3 chance.py        (reads grid.csv beside it)
The coast strip is the Namibian cells within 50 km of the sea. It is laid over every inland place in the country (more than
100 km from the sea) where at least 90 % of it falls on such land, four ways up, and compared with the rest of Namibia more
than 50 km from the sea. The whole coast is long, so it is also done by halves; each half is compared with the inland beside it."""
import os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
g = np.loadtxt(HERE + '/grid.csv', delimiter=',', skiprows=1)
iy, ix = np.round(g[:, 0] * 10).astype(int), np.round(g[:, 1] * 10).astype(int)
y0, x0 = iy.min() - 8, ix.min() - 8
N = np.zeros((np.ptp(iy) + 17, np.ptp(ix) + 17)); N[iy - y0, ix - x0] = g[:, 2]
home = np.zeros(N.shape, bool); home[iy - y0, ix - x0] = True
X, Y = np.meshgrid((np.arange(N.shape[1]) + x0) / 10 + .05, (np.arange(N.shape[0]) + y0) / 10 + .05)
P = np.c_[X.ravel(), Y.ravel()]
land = np.zeros(len(P), bool)
for b in BORDERS.values():
    for r in b['rings']:
        a = np.array(r)
        if a[:, 0].max() > X.min() and a[:, 0].min() < X.max() and a[:, 1].max() > Y.min() and a[:, 1].min() < Y.max():
            land |= Path(r).contains_points(P)
sea = ~land.reshape(N.shape)
KM = np.array([np.hypot((Y[sea] - y) * 111.19, (X[sea] - x) * 111.19 * np.cos(np.radians(y))).min() for x, y in P]).reshape(N.shape)
A = 111.19 ** 2 * .01 * np.cos(np.radians(Y))
ratio = lambda m, r: (N[m].sum() / A[m].sum()) / (N[r].sum() / A[r].sum())
inland = home & (KM > 50)
print('| Coast strip | Cells | Times the inland | Moved to | Middle | Lowest | As dark |\n|---|---|---|---|---|---|---|')
for name, half in (('The whole coast', Y < 0), ('Its northern half, north of 22.8 S', Y > -22.8), ('Its southern half', Y <= -22.8)):
    c = home & half & (KM <= 50)
    real, ok, R = ratio(c, inland & half), home & (KM > 100), []
    Q0 = np.argwhere(c); Q0 = Q0 - Q0.min(0); h, w = Q0.max(0)
    for Q in (Q0, np.c_[h - Q0[:, 0], Q0[:, 1]], np.c_[Q0[:, 0], w - Q0[:, 1]], Q0[:, ::-1]):
        for a in range(0, N.shape[0] - Q[:, 0].max(), 2):
            for b in range(0, N.shape[1] - Q[:, 1].max(), 2):
                i, j = Q[:, 0] + a, Q[:, 1] + b; k = ok[i, j]
                if k.mean() >= .9:
                    m = np.zeros(N.shape, bool); m[i[k], j[k]] = True
                    R.append(ratio(m, inland & ~m))
    R = np.array(R)
    print(f'| {name} | {c.sum()} | {real:.3f} | {len(R)} places | {np.median(R):.2f} | {R.min():.2f} | {(R <= real).sum()} |', flush=True)
