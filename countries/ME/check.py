"""Montenegro: check WGLC against FLASHMAP, a second world grid from another network.
usage: python3 check.py WGLC_FILE FLASHMAP_FILE
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (the file fetch.py keeps), CC BY-SA 4.0,
                 https://zenodo.org/records/20277101
  FLASHMAP_FILE  FLASHMAP_Monthly_CG_Strokes_2019_2025.nc, CC BY 4.0 in the record and in
                 the file, https://zenodo.org/records/18925362
FLASHMAP counts strokes to ground per month in 0.5 degree cells (Vaisala GLD360), 2019-2025.
WGLC counts cloud and ground together and is scaled up for what WWLLN misses, so WGLC should
have more strokes than FLASHMAP, not fewer. Both are summed over the half-degree cells whose
centre is inside the repo border outline for Montenegro. Montenegro is small: only a few half-degree
cells qualify, and they also hold sea and neighbouring countries, so this check is coarse and says so."""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
import netCDF4
from matplotlib.path import Path
from common import BORDERS
from fetch import read

# WGLC, aggregated to half-degree cells
lat, lon, months, n, _ = read(sys.argv[1])
keep_y = [k for k, (y, m) in enumerate(months) if 2019 <= y <= 2025]

ds = netCDF4.Dataset(sys.argv[2])
fla, flo = np.array(ds['lat'][:], float), np.array(ds['lon'][:], float)
ft = netCDF4.num2date(ds['time'][:], ds['time'].units)
fmonths = [(d.year, d.month) for d in ft]
i = np.where((fla > 41) & (fla < 44.5))[0]; j = np.where((flo > 17.5) & (flo < 21))[0]
fcg = (np.ma.filled(ds['CG_positive_stroke_count'][:, i[0]:i[-1] + 1, j[0]:j[-1] + 1], 0)
       + np.ma.filled(ds['CG_negative_stroke_count'][:, i[0]:i[-1] + 1, j[0]:j[-1] + 1], 0)).astype(float)
fla, flo = fla[i], flo[j]
print('FLASHMAP months', fmonths[0], fmonths[-1], len(fmonths), 'lat centres', fla, 'lon centres', flo)

# half-degree cells with centre inside Montenegro outline
cells = []
for a, la in enumerate(fla):
    for b, lo in enumerate(flo):
        if any(Path(r).contains_point((lo, la)) for r in BORDERS['ME']['rings']):
            cells.append((a, b, la, lo))
print('half-degree cells with centre inside Montenegro:', [(la, lo) for _, _, la, lo in cells])

def wglc_in(la, lo, ks):
    """WGLC strokes in the half-degree cell centred at la, lo (source cells whose centre is in it)."""
    ii = np.where((lat >= la - .25) & (lat < la + .25))[0]
    jj = np.where((lon >= lo - .25) & (lon < lo + .25))[0]
    return n[np.ix_(ks, ii, jj)].sum()

for y in range(2019, 2026):
    ks = [k for k in keep_y if months[k][0] == y]
    fk = [k for k, (yy, m) in enumerate(fmonths) if yy == y]
    w = sum(wglc_in(la, lo, ks) for _, _, la, lo in cells)
    f = sum(fcg[fk, a, b].sum() for a, b, _, _ in cells)
    print(y, 'WGLC', round(float(w)), 'FLASHMAP ground', round(float(f)), 'ratio', round(float(w / f), 2) if f else None)
ks = keep_y
w = sum(wglc_in(la, lo, ks) for _, _, la, lo in cells)
f = sum(fcg[:, a, b].sum() for a, b, _, _ in cells)
print('2019-2025 WGLC', round(float(w)), 'FLASHMAP ground', round(float(f)), 'ratio', round(float(w / f), 2))
for _, _, la, lo in cells:
    print('cell', la, lo, 'WGLC', round(float(wglc_in(la, lo, ks))),
          'FLASHMAP', round(float(fcg[:, [a for a, b, x, y in cells if x == la and y == lo][0],
                                         [b for a, b, x, y in cells if x == la and y == lo][0]].sum())))
# by calendar month, ratio of the two networks
for m in range(1, 13):
    k2 = [k for k in keep_y if months[k][1] == m]
    fk = [k for k, (yy, mm) in enumerate(fmonths) if mm == m]
    w = sum(wglc_in(la, lo, k2) for _, _, la, lo in cells)
    f = sum(fcg[fk, a, b].sum() for a, b, _, _ in cells)
    print('month', m, 'WGLC', round(float(w)), 'FLASHMAP', round(float(f)),
          'ratio', round(float(w / f), 2) if f else None)
