"""France: turn the WGLC file into wglc-grid.csv. Needs netCDF4, numpy and matplotlib.
usage: python3 grid.py FILE 2010 2025        (the file wglc.py keeps; first and last year)
WGLC's cells are 1/12 degree; this project's cells are 1/10 degree. Each source cell's strokes are shared among the cells
of this grid it overlaps, by the share of its area in each. Totals are rounded to whole numbers at the end.
Keeps cells whose centre is inside the country, as tools/make_grid.py does. No cell is added by hand."""
import os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from wglc import read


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


def metro_rings():
    """The metropolitan rings of the repo border outline for France: mainland, Corsica and Ile d'Oleron.
    The outline as drawn also holds overseas departments (French Guiana, Guadeloupe, Martinique,
    Mayotte and Reunion) far outside the box; those rings are excluded here and stated in quality.md."""
    out = []
    for r in BORDERS['FR']['rings']:
        a = np.array(r)
        if a[:, 0].min() > -6 and a[:, 0].max() < 11 and a[:, 1].min() > 40 and a[:, 1].max() < 52:
            out.append(r)
    return out


def keep(S, W):
    """Which cells are kept: centre inside a metropolitan ring of the repo border outline for France."""
    X, Y = np.meshgrid(W + .05, S + .05)
    pts = np.c_[X.ravel(), Y.ravel()]
    land = np.zeros(len(pts), bool)
    for r in metro_rings():
        land |= Path(r).contains_points(pts)
    return land.reshape(X.shape)


if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    y1, y2 = int(sys.argv[2]), int(sys.argv[3])
    lat, lon, months, n, _ = read(sys.argv[1])
    use = [k for k, (y, m) in enumerate(months) if y1 <= y <= y2]
    g, S, W = regrid(lat, lon, n[use].sum(0))
    land = keep(S, W)
    g = np.where(land, g, 0).round().astype(int)
    with open(HERE + '/wglc-grid.csv', 'w') as o:
        o.write('lat_south,lon_west,strokes\n')
        for i, j in zip(*g.nonzero()):
            o.write(f'{S[i]:.1f},{W[j]:.1f},{g[i, j]}\n')
    print('FR cells', int((g > 0).sum()), 'of', int(land.sum()), 'centre-inside cells, strokes', int(g.sum()), 'months', len(use))
