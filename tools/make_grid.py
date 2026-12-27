"""Turn a country's strokes into the shared 0.1-degree grid.
usage: python3 tools/make_grid.py CC strokes.csv [more.csv ...]     (.csv or .csv.gz, columns as in AGENTS.md)
Counts strokes marked ground or unknown, never cloud. Keeps cells whose centre is inside the country."""
import csv, gzip, sys
import numpy as np
from matplotlib.path import Path
from common import BORDERS, CELL, folder


def write_grid(cc, lat, lon):
    iy, ix = np.floor(np.asarray(lat) / CELL + 1e-9).astype(int), np.floor(np.asarray(lon) / CELL + 1e-9).astype(int)
    cells, n = np.unique(np.c_[iy, ix], axis=0, return_counts=True)
    centre = (cells[:, ::-1] + .5) * CELL
    inside = np.zeros(len(cells), bool)
    for r in BORDERS[cc]['rings']:
        inside |= Path(r).contains_points(centre)
    with open(folder(cc) + '/grid.csv', 'w') as o:
        o.write('lat_south,lon_west,strokes\n')
        for (a, b), k in zip(cells[inside], n[inside]):
            o.write(f'{a * CELL:.1f},{b * CELL:.1f},{k}\n')
    print(cc, 'cells', int(inside.sum()), 'strokes', int(n[inside].sum()))


if __name__ == '__main__':
    lat, lon = [], []
    for p in sys.argv[2:]:
        with (gzip.open if p.endswith('.gz') else open)(p, 'rt') as f:
            for r in csv.DictReader(f):
                if r['kind'] != 'cloud':
                    lat.append(float(r['lat'])); lon.append(float(r['lon']))
    write_grid(sys.argv[1], lat, lon)
