"""Ireland: sample.csv and grid.csv from the strokes fetch.py writes.

usage: python3 grid.py strokes.csv
sample.csv is 1,000 rows spread evenly over the whole period in time order,
taken from all strokes in the export footprint, not only Ireland, so the
sample shows what fetch.py returns. grid.csv is written by the repo tool
tools/make_grid.py: 0.1 degree cells, strokes marked ground or unknown
counted (here every stroke is unknown), only cells whose centre is inside
the Ireland border outline kept, and cells with no strokes left out, as the
tool does for every country. test.py builds the full centre-inside lattice
itself, empty cells included, so its areas are not the grid.csv row count.
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from make_grid import write_grid

rows = list(csv.reader(open(sys.argv[1])))
header, data = rows[0], rows[1:]
data.sort()
step = len(data) / 1000
sample = [data[int(i * step)] for i in range(1000)]
with open(HERE + '/sample.csv', 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n')
    w.writerow(header)
    w.writerows(sample)
print('sample.csv', len(sample), 'rows of', len(data))
write_grid('IE', [float(r[1]) for r in data if r[3] != 'cloud'],
           [float(r[2]) for r in data if r[3] != 'cloud'])
