"""Prepare in-country rows and evenly spaced sample from one or more regional CSVs.
Run from repository root: python3 countries/BE/second-map/prepare.py output.csv input.csv [...]
Use the project's Natural Earth polygons (approximate coast/borders).
"""
import csv
import json
from pathlib import Path
import sys
import numpy as np
from matplotlib.path import Path as Polygon

ROOT = Path(__file__).resolve().parents[3]
HEADER = 'time_utc,lat,lon,kind,peak_current_ka,error_km'.split(',')


def main():
    rows = sorted((r for p in sys.argv[2:] for r in csv.DictReader(open(p))),
                  key=lambda r: tuple(r[k] for k in HEADER))
    coords = np.array([(float(r['lon']), float(r['lat'])) for r in rows])
    rings = json.loads((ROOT / 'data/borders.json').read_text())['BE']['rings']
    inside = np.zeros(len(rows), bool)
    for ring in rings:
        inside |= Polygon(ring).contains_points(coords)
    selected = [r for r, ok in zip(rows, inside) if ok]
    for path, data in [(Path(sys.argv[1]), selected),
                       (ROOT / 'countries/BE/second-map/sample.csv',
                        [selected[i] for i in np.linspace(0,len(selected)-1,min(1000,len(selected)),dtype=int)])]:
        with path.open('w', newline='') as f:
            w = csv.DictWriter(f, HEADER, lineterminator='\n')
            w.writeheader()
            w.writerows(data)
    print('Regional', len(rows), 'Belgian', len(selected))


if __name__ == '__main__':
    main()
