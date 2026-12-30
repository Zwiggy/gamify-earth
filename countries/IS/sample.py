"""Iceland: make sample.csv from the FLASHMAP file. Needs netCDF4, numpy and matplotlib.
usage: python3 sample.py FILE        (the file fetch.py keeps)
Draws up to 1,000 of the counted strokes of 2019-2025 at random, among cells whose centre is inside the country;
Iceland is sparse, so if fewer than 1,000 strokes are counted in those cells the sample is all of them, stated
when it runs. Each row sits at the centre of its 0.25 degree cell, at the start of its UTC day, as in fetch.py's output."""
import os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
S, W, days, n = read(sys.argv[1])
X, Y = np.meshgrid(W + .125, S + .125)
inside = np.zeros(X.shape, bool)
for r in BORDERS['IS']['rings']:
    inside |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()]).reshape(X.shape)
c = np.where(inside, n, 0).round().astype(int).ravel()
at = np.searchsorted(c.cumsum(), np.sort(np.random.default_rng(1).choice(c.sum(), min(1000, int(c.sum())), replace=False)), side='right')
with open(HERE + '/sample.csv', 'w') as o:
    o.write('time_utc,lat,lon,kind,peak_current_ka,error_km\n')
    for k, i, j in zip(*np.unravel_index(at, n.shape)):
        o.write(f'{days[k]}T00:00:00Z,{S[i] + .125:.3f},{W[j] + .125:.3f},ground,,\n')
print('sample', min(1000, int(c.sum())), 'of', int(c.sum()))
