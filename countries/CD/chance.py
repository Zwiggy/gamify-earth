"""Democratic Republic of the Congo: could a patch of Lake Tanganyika's shape beat the land around it this much by chance?
Added in review. Needs netCDF4, numpy, matplotlib.
usage: python3 chance.py WGLC_FILE lakes.geojson        (the same two as test.py)
Lays the lake's outline over every place in the box around the country where at least 95 % of it falls on dry land more than 100 km
from the real lake, four ways up, and compares each place with the land within 100 km of it, exactly as test.py does for the lake.
Then the same for Lake Albert."""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'test.py')).read()
exec(src[:src.index("print('| Water")].replace('__file__', repr(os.path.join(HERE, 'test.py'))))   # its grid G, lakes and within()
from common import BORDERS
near = [r for b in BORDERS.values() for r in b['rings'] if np.array(r)[:, 0].max() > W[0] and np.array(r)[:, 0].min() < W[-1] and np.array(r)[:, 1].max() > S[0] and np.array(r)[:, 1].min() < S[-1]]
land = inside(S, W, near) & ~water
T = G.sum(0)
val = lambda a, b: (T[a].sum() / KM2[a].sum()) / (T[b].sum() / KM2[b].sum())


def grow(mask, km=100):
    """Cells within km of any cell of the mask, a row at a time (fast enough to do thousands of times)."""
    out = np.zeros(mask.shape, bool)
    for i in np.where(mask.any(1))[0]:
        j = np.where(mask[i])[0]; a, b = X[i, j[0]], X[i, j[-1]]
        lo, hi = max(0, i - 10), min(len(S), i + 11)
        r = np.sqrt(np.maximum(0, km ** 2 - ((Y[lo:hi] - S[i] - .05) * 111.19) ** 2)) / (111.19 * np.cos(np.radians(S[i] + .05)))
        out[lo:hi] |= (X[lo:hi] >= a - r - 1e-9) & (X[lo:hi] <= b + r + 1e-9) & (abs(Y[lo:hi] - S[i] - .05) * 111.19 <= km)
    return out


for name in ('Lake Tanganyika', 'Lake Albert'):
    L = shape[name]
    real, far = val(L, grow(L) & land), land & ~grow(L)
    Q0 = np.argwhere(L); Q0 = Q0 - Q0.min(0); h, w = Q0.max(0); R = []
    for Q in (Q0, np.c_[h - Q0[:, 0], Q0[:, 1]], np.c_[Q0[:, 0], w - Q0[:, 1]], Q0[:, ::-1]):
        for a in range(0, len(S) - Q[:, 0].max(), 3):
            for b in range(0, len(W) - Q[:, 1].max(), 3):
                i, j = Q[:, 0] + a, Q[:, 1] + b
                if far[i, j].mean() >= .95:
                    m = np.zeros(L.shape, bool); m[i, j] = True; m &= land
                    R.append(val(m, grow(m) & land & ~m))
    R = np.array(R)
    print(f'{name}: times the land around {real:.2f} | outline moved to {len(R)} places: middle {np.median(R):.2f}, 95 % {np.percentile(R, 2.5):.2f}-{np.percentile(R, 97.5):.2f}, highest {R.max():.2f} | as high: {(R >= real).sum()}', flush=True)
