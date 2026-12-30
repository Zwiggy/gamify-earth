"""Austria: grid.csv from the hours with lightning. Needs pandas, pyarrow, numpy, matplotlib.      usage: python3 grid.py
Each 0.25 degree square's hours are shared among the 0.1 degree cells it overlaps, by area, as in countries/PL/grid.py. The map
shows nothing finer than 0.25 degree. Also writes sample.csv: 1,000 rows spread evenly over the 33 years."""
import os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, HERE + '/../../tools']
from common import BORDERS
from fetch import read


def share(edges, n_to, first):
    """Share of each 0.25 degree source square (edges: its south or west edge) that falls in 0.1 degree cell k, from first + k/10."""
    lo = first + np.arange(n_to)[:, None] / 10
    return np.clip(np.minimum(edges + .25, lo + .1) - np.maximum(edges, lo), 0, None) * 4


d = read()
la, lo = np.sort(d.latitude.unique()), np.sort(d.longitude.unique())
N = np.zeros((len(la), len(lo)))
np.add.at(N, (np.searchsorted(la, d.latitude), np.searchsorted(lo, d.longitude)), 1)
y0, x0 = np.floor(la[0] * 10 - 1.25) / 10, np.floor(lo[0] * 10 - 1.25) / 10
ny, nx = int((la[-1] - y0) * 10) + 3, int((lo[-1] - x0) * 10) + 3
A, B = share(la - .125, ny, y0), share(lo - .125, nx, x0).T
g, known = A @ N @ B, A @ (N > 0) @ B * 6.25                                # known: the share of a cell that lies in squares the source has
g = np.where(known > 0, g / np.maximum(known, .01), 0)                    # at the border some squares are missing: fill up to a whole cell
X, Y = np.meshgrid(x0 + np.arange(nx) / 10 + .05, y0 + np.arange(ny) / 10 + .05)
m = np.zeros(X.size, bool)
for r in BORDERS['AT']['rings']:
    m |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()])
g = np.where(m.reshape(X.shape), g, 0).round().astype(int)
with open(HERE + '/grid.csv', 'w') as o:
    o.write('lat_south,lon_west,strokes\n')
    for i, j in zip(*g.nonzero()):
        o.write(f'{y0 + i / 10:.1f},{x0 + j / 10:.1f},{g[i, j]}\n')
with open(HERE + '/sample.csv', 'w') as o:
    o.write('time_utc,lat,lon,kind,peak_current_ka,error_km\n')
    for t, a, b in d.iloc[np.linspace(0, len(d) - 1, 1000).astype(int)].itertuples(index=False):
        o.write(f'{t:%Y-%m-%dT%H:%M:%SZ},{a:.2f},{b:.2f},ground,,\n')
print('cells', (g > 0).sum(), 'of', m.sum(), 'hours', g.sum())
