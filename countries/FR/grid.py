"""France: turn the FLASHMAP file into grid.csv. Needs netCDF4, numpy and matplotlib.
usage: python3 grid.py FILE 2019 2025        (the file fetch.py keeps; first and last year)
FLASHMAP's cells are 0.25 degrees; this project's cells are 0.1 degrees. Each source cell's strokes are shared among the
cells of this grid it overlaps, by the share of its area in each. So the map cannot show anything finer than 0.25 degrees:
it looks like blocks of two or three cells. Totals are rounded to whole numbers at the end.
Keeps cells whose centre is inside the country, as tools/make_grid.py does."""
import os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import BOX, read
# west, south, east, north, in whole quarter degrees
OVERSEAS = {'Guadeloupe': (-62.0, 15.75, -60.75, 16.75), 'Martinique': (-61.5, 14.25, -60.5, 15.0), 'French Guiana': (-55.0, 2.0, -51.25, 6.0),
            'Reunion': (55.0, -21.5, 56.0, -20.75), 'Mayotte': (44.75, -13.25, 45.5, -12.5)}


def share(edges, n_to, first):
    """Matrix (target cells x source cells): the share of each 0.25 degree source cell that falls in each 0.1 degree target cell.
    edges: south or west edges of the source cells. Target cell k starts at first + k/10."""
    w = np.zeros((n_to, len(edges)))
    for s, a in enumerate(edges):
        for k in range(n_to):
            lo, hi = first + k / 10, first + (k + 1) / 10
            w[k, s] = max(0.0, min(a + .25, hi) - max(a, lo)) * 4
    return w


def regrid(S, W, n):
    """Strokes on the 0.1 degree grid, and the south and west edges of its cells."""
    y0, x0 = np.floor(S[0] * 10 + 1e-9) / 10, np.floor(W[0] * 10 + 1e-9) / 10
    ny, nx = int(np.ceil((S[-1] + .25 - y0) * 10 - 1e-9)), int(np.ceil((W[-1] + .25 - x0) * 10 - 1e-9))
    return share(S, ny, y0) @ n @ share(W, nx, x0).T, y0 + np.arange(ny) / 10, x0 + np.arange(nx) / 10


if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    y1, y2 = int(sys.argv[2]), int(sys.argv[3])
    rows = []
    for name, box in {'mainland and Corsica': BOX, **OVERSEAS}.items():
        S, W, days, n = read(sys.argv[1], box)
        use = [k for k, d in enumerate(days) if y1 <= d.year <= y2]
        g, gs, gw = regrid(S, W, n[use].sum(0).astype(float))
        X, Y = np.meshgrid(gw + .05, gs + .05)
        inside = np.zeros(X.size, bool)
        for r in BORDERS["FR"]['rings']:
            inside |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()], radius=1e-9) | Path(r).contains_points(np.c_[X.ravel(), Y.ravel()], radius=-1e-9)   # centres exactly on the line count as inside
        g = np.where(inside.reshape(X.shape), g, 0).round().astype(int)
        rows += [f'{gs[i]:.1f},{gw[j]:.1f},{g[i, j]}\n' for i, j in zip(*g.nonzero())]
        print('FR', name, '| cells', int((g > 0).sum()), 'strokes', int(g.sum()), 'days', len(use), '| cells inside the country', int(inside.sum()))
    with open(HERE + '/grid.csv', 'w') as o:
        o.write('lat_south,lon_west,strokes\n' + ''.join(rows))
