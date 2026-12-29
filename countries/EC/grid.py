"""Ecuador: turn the FLASHMAP file into grid.csv. Needs netCDF4, numpy and matplotlib.
usage: python3 grid.py FILE 2019 2025        (the file fetch.py keeps; first and last year)
FLASHMAP's cells are 0.25 degrees; this project's cells are 0.1 degrees. Each source cell's strokes are shared among the
cells of this grid it overlaps, by the share of its area in each. So the map cannot show anything finer than 0.25 degrees:
it looks like blocks of two or three cells. Totals are rounded to whole numbers at the end.
Keeps cells whose centre is inside the country, as tools/make_grid.py does, and also every cell the border line passes
through, as for Papua New Guinea. Every ring of the border has at least one cell centre inside it (printed below), but the
Galapagos then have only 54 cells, all dark, and on the map they fell below the lower end of the colour scale (tools/draw_map.py
starts it at the 2nd percentile of all cells) and vanished. With the border cells the islands have 117 cells and show. The border
cells also hold some sea."""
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
    for r in BORDERS['EC']['rings']:
        inside |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()])
    inside = inside.reshape(X.shape)
    line = on_line(BORDERS['EC']['rings'], gs, gw)
    keep = inside | line
    g = np.where(keep, g, 0).round().astype(int)
    with open(HERE + '/grid.csv', 'w') as o:
        o.write('lat_south,lon_west,strokes\n')
        for i, j in zip(*g.nonzero()):
            o.write(f'{gs[i]:.1f},{gw[j]:.1f},{g[i, j]}\n')
    print('EC cells', int((g > 0).sum()), 'strokes', int(g.sum()), 'days', len(use), '| cells with their centre inside', int(inside.sum()),
          '| more cells on the border line', int((line & ~inside).sum()))
    gm = gk = 0
    for r in BORDERS['EC']['rings']:
        a = np.array(r)
        m = Path(r).contains_points(np.c_[X.ravel(), Y.ravel()]).reshape(X.shape)
        k = m | on_line([r], gs, gw)
        if a[:, 0].mean() < -85:
            gm, gk = gm + int(m.sum()), gk + int(k.sum())
        print(f'ring around {a[:, 1].mean():.2f} N {a[:, 0].mean():.2f} E: cells with their centre inside {int(m.sum())}, with the border line {int(k.sum())}, of them with strokes {int((g[k] > 0).sum())}')
    print('the Galapagos (rings west of 85 W): cells with their centre inside', gm, '| with the border line', gk)
