"""The Bahamas: turn the rows from fetch.py into grid.csv. Needs numpy and matplotlib, like tools/make_grid.py.
usage: python3 grid.py strokes.csv [more.csv ...]
NOAA's cells are centred on whole tenths of a degree; this project's cells have their edges there. So each NOAA cell lies
across four of ours, a quarter in each, and its count is shared out in quarters. Counts are rounded to whole numbers at the end.
Keeps cells whose centre is inside the country, as tools/make_grid.py does."""
import collections, csv, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/../../tools')
from common import BORDERS, CELL

src = collections.Counter()
for p in sys.argv[1:]:
    for r in csv.DictReader(open(p)):
        if r['kind'] != 'cloud':
            src[(round(float(r['lat']) * 10), round(float(r['lon']) * 10))] += 1
ours = collections.Counter()
for (iy, ix), n in src.items():
    for dy in (-1, 0):
        for dx in (-1, 0):
            ours[(iy + dy, ix + dx)] += n / 4
cells = np.array(sorted(ours))
centre = (cells[:, ::-1] + .5) * CELL
inside = np.zeros(len(cells), bool)
for ring in BORDERS['BS']['rings']:
    inside |= Path(ring).contains_points(centre)
tot = 0
with open(HERE + '/grid.csv', 'w') as o:
    o.write('lat_south,lon_west,strokes\n')
    for (iy, ix) in cells[inside]:
        k = round(ours[(iy, ix)])
        if k > 0:
            o.write(f'{iy * CELL:.1f},{ix * CELL:.1f},{k}\n'); tot += k
print('BS cells', int(inside.sum()), 'strokes', tot)
