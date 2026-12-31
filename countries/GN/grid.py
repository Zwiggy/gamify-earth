"""Guinea: turn the FLASHMAP file into grid.csv. Needs netCDF4, numpy and matplotlib.
usage: python3 grid.py FILE 2019 2025   (the file fetch.py keeps; first and last year)
FLASHMAP's cells are 0.25 degrees; this project's cells are 0.1 degrees. Each source cell's strokes
are shared among the 0.1 degree cells it overlaps, by the share of its area in each, so the map
cannot show anything finer than 0.25 degrees: it looks like blocks of two or three cells. Totals are
rounded to whole numbers at the end. Keeps cells whose centre is inside Guinea, as
tools/make_grid.py does."""
import os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read


def weights(edges, count, first):
    """Share of each 0.25 degree source cell falling in each 0.1 degree target cell.
    edges are the south or west edges of the source cells; target cell k starts at first + k/10."""
    w = np.zeros((count, len(edges)))
    for s, a in enumerate(edges):
        for k in range(count):
            lo, hi = first + k / 10, first + (k + 1) / 10
            w[k, s] = max(0.0, min(a + .25, hi) - max(a, lo)) * 4
    return w


def regrid(south, west, total):
    """Strokes on the 0.1 degree grid, with the south and west edges of its cells."""
    y0 = np.floor(south[0] * 10 + 1e-9) / 10
    x0 = np.floor(west[0] * 10 + 1e-9) / 10
    ny = int(np.ceil((south[-1] + .25 - y0) * 10 - 1e-9))
    nx = int(np.ceil((west[-1] + .25 - x0) * 10 - 1e-9))
    return weights(south, ny, y0) @ total @ weights(west, nx, x0).T, y0 + np.arange(ny) / 10, x0 + np.arange(nx) / 10


if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    y1, y2 = int(sys.argv[2]), int(sys.argv[3])
    south, west, days, n = read(sys.argv[1])
    use = [k for k, d in enumerate(days) if y1 <= d.year <= y2]
    g, gs, gw = regrid(south, west, n[use].sum(0).astype(float))
    X, Y = np.meshgrid(gw + .05, gs + .05)
    inside = np.zeros(X.size, bool)
    for ring in BORDERS['GN']['rings']:
        inside |= Path(ring).contains_points(np.c_[X.ravel(), Y.ravel()])
    g = np.where(inside.reshape(X.shape), g, 0).round().astype(int)
    with open(os.path.join(HERE, 'grid.csv'), 'w') as o:
        o.write('lat_south,lon_west,strokes\n')
        for i, j in zip(*g.nonzero()):
            o.write(f'{gs[i]:.1f},{gw[j]:.1f},{g[i, j]}\n')
    print('GN cells', int((g > 0).sum()), 'strokes', int(g.sum()), 'days', len(use),
          '| cells inside the country', int(inside.sum()))
