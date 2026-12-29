"""Venezuela: could a patch of the lake's size and shape beat its surroundings this much by chance? Needs numpy and matplotlib.
usage: python3 chance.py        (reads grid.csv beside it)
Moves the outline of Lake Maracaibo to every place in the country where it fits on land and stays clear of the real lake, turned
both ways, and compares each place with the land within 100 km of it, exactly as test.py does for the lake."""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, '..', '..', 'tools')]
from grid import keep
g = np.loadtxt(HERE + '/grid.csv', delimiter=',', skiprows=1)
iy, ix = np.round(g[:, 0] * 10).astype(int), np.round(g[:, 1] * 10).astype(int)
y0, x0 = iy.min(), ix.min()
N = np.zeros((np.ptp(iy) + 1, np.ptp(ix) + 1)); N[iy - y0, ix - x0] = g[:, 2]
S, W = (np.arange(N.shape[0]) + y0) / 10, (np.arange(N.shape[1]) + x0) / 10
land, lake = keep(S, W)
X, Y = np.meshgrid(W + .05, S + .05)
A = 111.19 ** 2 * .01 * np.cos(np.radians(Y))


def ratio(m, out):
    near = np.zeros(m.shape, bool)
    for y, x in zip(Y[m], X[m]):
        near |= np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= 100
    r = near & land & ~m & ~out
    return (N[m].sum() / A[m].sum()) / (N[r].sum() / A[r].sum())


real = ratio(lake, lake)
far = np.ones(N.shape, bool)
for y, x in zip(Y[lake], X[lake]):
    far &= np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) > 100
P = np.argwhere(lake); P = P - P.min(0)
R = []
for Q in (P, P[:, ::-1]):
    for a in range(0, N.shape[0] - Q[:, 0].max(), 2):
        for b in range(0, N.shape[1] - Q[:, 1].max(), 2):
            i, j = Q[:, 0] + a, Q[:, 1] + b
            if (land & far)[i, j].all():
                m = np.zeros(N.shape, bool); m[i, j] = True
                R.append(ratio(m, lake))
R = np.array(R)
print(f'the lake: {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, 95 % between {np.percentile(R, 2.5):.2f} and {np.percentile(R, 97.5):.2f}, highest {R.max():.2f} | as high as the lake: {(R >= real).sum()}')
