"""Venezuela: turn the WGLC file into grid.csv. Needs netCDF4, numpy and matplotlib.
usage: python3 grid.py FILE 2010 2025        (the file fetch.py keeps; first and last year)
WGLC's cells are 1/12 degree; this project's cells are 1/10 degree. Each source cell's strokes are shared among the cells
of this grid it overlaps, by the share of its area in each. Totals are rounded to whole numbers at the end.
Keeps cells whose centre is inside the country, as tools/make_grid.py does, AND the cells on Lake Maracaibo. The border file
leaves the lake out, because it is open to the sea, but it is Venezuelan water with Venezuelan shores all round, and it is
where the lightning is. The lake is taken as: centre not on land, between 72.1 and 70.9 W and between 8.95 and 10.75 N."""
import os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
LAKE = -72.1, 8.95, -70.9, 10.75  # west, south, east, north


def share(src, n_to, first):
    """Matrix (target cells x source cells): the share of each 1/12 degree source cell that falls in each 0.1 degree target cell.
    src: source cell centres. Target cell k starts at first + k/10."""
    w = np.zeros((n_to, len(src)))
    for s, c in enumerate(src):
        a, b = c - 1 / 24, c + 1 / 24
        for k in range(n_to):
            lo, hi = first + k / 10, first + (k + 1) / 10
            w[k, s] = max(0.0, min(b, hi) - max(a, lo)) * 12
    return w


def regrid(lat, lon, n):
    """Strokes on the 0.1 degree grid, and the south and west edges of its cells."""
    y0, x0 = np.floor(lat[0] * 10 - .5) / 10, np.floor(lon[0] * 10 - .5) / 10
    ny, nx = int(round((lat[-1] - y0) * 10)) + 2, int(round((lon[-1] - x0) * 10)) + 2
    g = share(lat, ny, y0) @ n @ share(lon, nx, x0).T
    return g, y0 + np.arange(ny) / 10, x0 + np.arange(nx) / 10


def keep(S, W):
    """Which cells are kept: (in the country, on the lake)."""
    X, Y = np.meshgrid(W + .05, S + .05)
    pts = np.c_[X.ravel(), Y.ravel()]
    land = np.zeros(len(pts), bool)
    for r in BORDERS['VE']['rings']:
        land |= Path(r).contains_points(pts)
    land = land.reshape(X.shape)
    lake = ~land & (X > LAKE[0]) & (X < LAKE[2]) & (Y > LAKE[1]) & (Y < LAKE[3])
    return land, lake


if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    y1, y2 = int(sys.argv[2]), int(sys.argv[3])
    lat, lon, months, n, _ = read(sys.argv[1])
    use = [k for k, (y, m) in enumerate(months) if y1 <= y <= y2]
    g, S, W = regrid(lat, lon, n[use].sum(0))
    land, lake = keep(S, W)
    g = np.where(land | lake, g, 0).round().astype(int)
    with open(HERE + '/grid.csv', 'w') as o:
        o.write('lat_south,lon_west,strokes\n')
        for i, j in zip(*g.nonzero()):
            o.write(f'{S[i]:.1f},{W[j]:.1f},{g[i, j]}\n')
    print('VE cells', int((g > 0).sum()), 'of them on the lake', int((lake & (g > 0)).sum()), 'strokes', int(g.sum()), 'months', len(use))
