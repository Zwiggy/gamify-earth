"""Prepare in-country rows and evenly spaced sample from one or more regional CSVs.
Run from repository root: python3 countries/SG/first-source/prepare.py output.csv input.csv [...]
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
    rings = json.loads((ROOT / 'data/borders.json').read_text())['SG']['rings']
    inside = np.zeros(len(rows), bool)
    for ring in rings:
        inside |= Polygon(ring).contains_points(coords)
    selected = [r for r, ok in zip(rows, inside) if ok]
    ground = [r for r in selected if r['kind']=='ground']
    others = [r for r in selected if r['kind']!='ground']
    n_ground = min(len(ground), max(500,1000-len(others)))
    n_other = min(len(others),1000-n_ground)
    def spread(group,n):
        return [group[i] for i in np.linspace(0,len(group)-1,n,dtype=int)] if n else []
    # Class-stratified time spread: the sample is NOT an estimate of class ratio.
    sample = sorted(spread(ground,n_ground)+spread(others,n_other),key=lambda r:tuple(r[k] for k in HEADER))
    for path, data in [(Path(sys.argv[1]), selected),
                       (ROOT / 'countries/SG/first-source/sample.csv', sample)]:
        with path.open('w', newline='') as f:
            w = csv.DictWriter(f, HEADER, lineterminator='\n')
            w.writeheader()
            w.writerows(data)
    print('Regional', len(rows), 'Singapore', len(selected))


if __name__ == '__main__':
    main()
