"""Luxembourg: turn DWD's monthly files into grid.csv. Needs netCDF4, numpy and matplotlib.
usage: python3 grid.py FOLDER 2007 2025        (the folder fetch.py keeps its files in; first and last year)
DWD's cells are 0.05 degrees and centred on multiples of 0.05; this project's cells are 0.1 degrees with edges on whole tenths.
One of our cells therefore holds one DWD cell in the middle, half of each DWD cell on its four sides and a quarter of each
on its four corners. Counts are shared out by those weights and rounded to whole numbers at the end.
Keeps cells whose centre is inside the country, as tools/make_grid.py does."""
import glob, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, HERE + '/../../tools')
from common import BORDERS
from fetch import read

tot = None
for p in sorted(glob.glob(sys.argv[1] + '/LInumsum*.nc.gz')):
    if int(sys.argv[2]) <= int(os.path.basename(p)[8:12]) <= int(sys.argv[3]):
        lat, lon, c = read(p)
        tot = c if tot is None else tot + c
iy, ix = np.round(lat * 20).astype(int), np.round(lon * 20).astype(int)   # in twentieths of a degree
ours = {}
for a in range(len(lat)):
    for b in range(len(lon)):
        if tot[a, b]:
            for y, wy in ((iy[a] // 2, 1.0),) if iy[a] % 2 else ((iy[a] // 2 - 1, .5), (iy[a] // 2, .5)):
                for x, wx in ((ix[b] // 2, 1.0),) if ix[b] % 2 else ((ix[b] // 2 - 1, .5), (ix[b] // 2, .5)):
                    ours[(y, x)] = ours.get((y, x), 0) + tot[a, b] * wy * wx
cells = np.array(sorted(ours))
centre = (cells[:, ::-1] + .5) * .1
inside = np.zeros(len(cells), bool)
for ring in BORDERS['LU']['rings']:
    inside |= Path(ring).contains_points(centre)
n = 0
with open(HERE + '/grid.csv', 'w') as o:
    o.write('lat_south,lon_west,strokes\n')
    for y, x in cells[inside]:
        k = round(ours[(y, x)])
        if k > 0:
            o.write(f'{y * .1:.1f},{x * .1:.1f},{k}\n'); n += k
print('LU cells', int(inside.sum()), 'strokes', n)
