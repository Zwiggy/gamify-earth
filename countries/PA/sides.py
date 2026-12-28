"""Panama: which cells are land, which are Pacific and which are Caribbean sea, and which side of the country a cell is on.
Used by check.py and test.py. Needs numpy and matplotlib.
Land: cells whose centre is inside any country of the project's border file (data/borders.json, Natural Earth).
Sea: every other cell. The sea is split into the Pacific and the Caribbean by flooding it from one cell in each, through cells
that touch side by side, so the split follows the land itself and is not drawn by hand. A small sea area that neither flood
reaches (a lagoon cut off on the 0.25 degree grid) belongs to neither.
Side of Panama: a cell of Panama is on the Pacific side if the nearest Pacific sea cell is nearer than the nearest Caribbean
sea cell, else on the Caribbean side."""
import numpy as np
from matplotlib.path import Path


def land_mask(X, Y, borders):
    pts = np.c_[X.ravel(), Y.ravel()]
    w, e, s, n = X.min() - 1, X.max() + 1, Y.min() - 1, Y.max() + 1
    m = np.zeros(len(pts), bool)
    for c in borders.values():
        for r in c['rings']:
            a = np.array(r)
            if a[:, 0].max() < w or a[:, 0].min() > e or a[:, 1].max() < s or a[:, 1].min() > n:
                continue
            m |= Path(r).contains_points(pts)
    return m.reshape(X.shape)


def flood(sea, start):
    out = np.zeros(sea.shape, bool)
    todo = [start]
    while todo:
        i, j = todo.pop()
        if 0 <= i < sea.shape[0] and 0 <= j < sea.shape[1] and sea[i, j] and not out[i, j]:
            out[i, j] = True
            todo += [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]
    return out


def oceans(X, Y, land, pacific=(6.0, -80.0), caribbean=(11.0, -79.0)):
    """Pacific and Caribbean sea masks. The two start points are open sea south and north of Panama."""
    sea = ~land
    def cell(p):
        return int(np.argmin(abs(Y[:, 0] - p[0]))), int(np.argmin(abs(X[0] - p[1])))
    pac, car = flood(sea, cell(pacific)), flood(sea, cell(caribbean))
    assert not (pac & car).any(), 'the two oceans meet on this grid'
    return pac, car


def side(X, Y, mask, pac, car):
    """Cells of mask nearer to the Pacific (first) and nearer to the Caribbean (second), by distance between cell centres."""
    def dist(o):
        ys, xs = Y[o], X[o]
        d = np.full(X.shape, np.inf)
        for i, j in zip(*np.nonzero(mask)):
            d[i, j] = np.min(np.hypot((ys - Y[i, j]) * 111.19, (xs - X[i, j]) * 111.19 * np.cos(np.radians(Y[i, j]))))
        return d
    dp, dc = dist(pac), dist(car)
    return mask & (dp < dc), mask & (dp >= dc)
