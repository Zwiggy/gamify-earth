"""France: make sample.csv from the WGLC file. Needs netCDF4, numpy and matplotlib.
usage: python3 sample.py FILE        (the WGLC file that fetch.py keeps)
The source is a monthly grid, not single strokes, so the sample is synthetic in the same way
fetch.py output is: one row per counted stroke at the centre of its 5 arc-minute cell, timed
at the start of its month, kind unknown. 1,000 rows are taken evenly through the whole
2010-2025 run of counted strokes whose cell centre is inside a metropolitan ring of the
repo border outline for France (mainland, Corsica, Ile d'Oleron; the overseas rings in the
outline as drawn are outside the box and not sampled, see quality.md), so the sample is
spread over the period and clipped to metropolitan France and Corsica. It shows the
shape of the data; it is not 1,000 real strokes."""
import os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
from grid import metro_rings

lat, lon, months, n, _ = read(sys.argv[1])
X, Y = np.meshgrid(lon, lat)
pts = np.c_[X.ravel(), Y.ravel()]
inside = np.zeros(len(pts), bool)
for r in metro_rings():
    inside |= Path(r).contains_points(pts)
inside = inside.reshape(X.shape)
counts = np.where(inside[None], n, 0).round().astype(int)     # counted strokes per month and cell
total = counts.sum()
want = (np.arange(1000) + .5) * total / 1000                   # evenly spaced through the run
rows, seen = [], 0
for k, (y, m) in enumerate(months):
    for i, j in zip(*counts[k].nonzero()):
        c = counts[k, i, j]
        while len(rows) < 1000 and seen <= want[len(rows)] < seen + c:
            rows.append(f'{y}-{m:02}-01T00:00:00Z,{lat[i]:.4f},{lon[j]:.4f},unknown,,')
        seen += c
with open(HERE + '/sample.csv', 'w') as o:
    o.write('time_utc,lat,lon,kind,peak_current_ka,error_km\n' + '\n'.join(rows) + '\n')
print('sample rows', len(rows), 'of', int(total), 'counted strokes inside the outline,',
      rows[0][:10], 'to', rows[-1][:10])
