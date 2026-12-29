"""Luxembourg: could any three cells do what the three mast cells do? Added in review. Needs netCDF4, numpy and matplotlib.
usage: python3 chance.py FOLDER tall.json turbines.json        (the same three as test.py)
Takes every possible set of three cells in the country that hold no listed mast or turbine, compares each with the cells 3 to 9 km
around it exactly as test.py does, and counts how often three such cells come out as high as the three with masts."""
import itertools, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'test.py')).read()
exec(src[:src.index("print('months'")].replace('__file__', repr(os.path.join(HERE, 'test.py'))))   # its data, masts, wind and moves()
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
tot, M, taken = F.sum(0).astype(float), moves(3, 9), {tuple(x) for x in every}
near = lambda i, j: np.mean([tot[i + a, j + b] for a, b in M if (i + a, j + b) not in taken])
home = [(i, j) for i in range(12, len(lat) - 12) for j in range(12, len(lon) - 12) if any(Path(r).contains_point((lon[j], lat[i])) for r in BORDERS['LU']['rings'])]
free = [c for c in home if c not in taken]
val = lambda C: (sum(tot[c] for c in C), sum(near(*c) for c in C))
o, e = val([tuple(c) for c in masts]); real = o / e
for c in masts:
    print('mast cell', round(float(lat[c[0]]), 2), 'N', round(float(lon[c[1]]), 2), 'E: times the cells around', round(tot[tuple(c)] / near(*c), 3))
A, B = np.array([tot[c] for c in free]), np.array([near(*c) for c in free])
I = np.array(list(itertools.combinations(range(len(free)), 3)))
R = A[I].sum(1) / B[I].sum(1)
print('the three mast cells together:', round(real, 3), '| free cells in the country:', len(free), '| sets of three:', len(R), '| middle', round(float(np.median(R)), 3),
      '| 95 % of them', np.round(np.percentile(R, [2.5, 97.5]), 3), '| as high as the masts:', int((R >= real).sum()), f'({(R >= real).mean():.1%})')
