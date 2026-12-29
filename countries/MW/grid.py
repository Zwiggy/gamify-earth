"""Malawi: turn the FLASHMAP file into grid.csv. Needs netCDF4, numpy and matplotlib.
usage: python3 grid.py FILE 2019 2025        (the file fetch.py keeps; first and last year)
FLASHMAP's cells are 0.25 degrees; this project's cells are 0.1 degrees. Each source cell's strokes are shared among the
cells of this grid it overlaps, by the share of its area in each. So the map cannot show anything finer than 0.25 degrees:
it looks like blocks of two or three cells. Totals are rounded to whole numbers at the end.
Keeps cells whose centre is inside the country, as tools/make_grid.py does. One ring of the border gets no cell that way:
Chizumulu Island in Lake Malawi, about 5 km across, where no 0.1 degree centre falls inside the outline. For a ring like
that, and only for it, the cells its line passes through are kept too (the rule of countries/PG, used there for every ring).
Those cells also hold some lake water."""
import os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read


def share(edges, n_to, first):
    """Matrix (target cells x source cells): the share of each 0.25 degree source cell that falls in each 0.1 degree target cell.
    edges: south or west edges of the source cells. Target cell k starts at first + k/10."""
    w = np.zeros((n_to, len(edges)))
    for s, a in enumerate(edges):
        for k in range(n_to):
            lo, hi = first + k / 10, first + (k + 1) / 10
            w[k, s] = max(0.0, min(a + .25, hi) - max(a, lo)) * 4
    return w


def on_line(rings, gs, gw):
    """Cells of the 0.1 degree grid (south edges gs, west edges gw) that a ring's line passes through, found by walking
    each edge in steps of 0.005 degrees."""
    m = np.zeros((len(gs), len(gw)), bool)
    for r in rings:
        p = np.array(r, float)
        for (x1, y1), (x2, y2) in zip(p, np.roll(p, -1, 0)):
            t = np.linspace(0, 1, int(max(abs(x2 - x1), abs(y2 - y1)) / .005) + 2)
            i = np.floor((y1 + t * (y2 - y1) - gs[0]) * 10 + 1e-9).astype(int)
            j = np.floor((x1 + t * (x2 - x1) - gw[0]) * 10 + 1e-9).astype(int)
            ok = (i >= 0) & (i < len(gs)) & (j >= 0) & (j < len(gw))
            m[i[ok], j[ok]] = True
    return m


def regrid(S, W, n):
    """Strokes on the 0.1 degree grid, and the south and west edges of its cells."""
    y0, x0 = np.floor(S[0] * 10 + 1e-9) / 10, np.floor(W[0] * 10 + 1e-9) / 10
    ny, nx = int(np.ceil((S[-1] + .25 - y0) * 10 - 1e-9)), int(np.ceil((W[-1] + .25 - x0) * 10 - 1e-9))
    return share(S, ny, y0) @ n @ share(W, nx, x0).T, y0 + np.arange(ny) / 10, x0 + np.arange(nx) / 10


if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    y1, y2 = int(sys.argv[2]), int(sys.argv[3])
    S, W, days, n = read(sys.argv[1])
    use = [k for k, d in enumerate(days) if y1 <= d.year <= y2]
    g, gs, gw = regrid(S, W, n[use].sum(0).astype(float))
    X, Y = np.meshgrid(gw + .05, gs + .05)
    inside = np.zeros(X.size, bool)
    for r in BORDERS['MW']['rings']:
        m = Path(r).contains_points(np.c_[X.ravel(), Y.ravel()])
        if not m.any():                            # a ring with no cell centre inside: keep the cells its line passes through
            m = on_line([r], gs, gw).ravel()
            print('ring with no cell centre inside, near', np.round(np.mean(r, 0), 2), '| cells on its line:', int(m.sum()))
        else:
            print('ring near', np.round(np.mean(r, 0), 2), '| cells with their centre inside:', int(m.sum()))
        inside |= m
    k = inside.reshape(X.shape)
    print('cells kept south of 16.5 S:', int(k[Y < -16.5].sum()), '| north of 10 S:', int(k[Y > -10].sum()),
          '| fewest cells in a row of the grid, between the northernmost and southernmost rows:', int(k.sum(1)[k.any(1)].min()))
    g = np.where(inside.reshape(X.shape), g, 0).round().astype(int)
    with open(HERE + '/grid.csv', 'w') as o:
        o.write('lat_south,lon_west,strokes\n')
        for i, j in zip(*g.nonzero()):
            o.write(f'{gs[i]:.1f},{gw[j]:.1f},{g[i, j]}\n')
    print('MW cells', int((g > 0).sum()), 'strokes', int(g.sum()), 'days', len(use), '| cells inside the country', int(inside.sum()))
