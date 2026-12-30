"""France: do the two world networks agree with France's own network, region by region, in 2025? Needs netCDF4, numpy, matplotlib, scipy.
usage: python3 regions.py FLASHMAP_FILE WGLC_FILE REGIONS_FILE
METEORAGE: flashes to the ground (not strokes) in 2025, from Meteorage's yearly report, pages 9 and 10,
  https://www.meteorage.com/wp-content/uploads/2026/01/EuropeFrance_Meteorage-BILAN-de-FOUDROIEMENT-2025.pdf
  It lists the ten regions with most flashes; the other three are the national total minus those ten.
REGIONS_FILE: regions-version-simplifiee.geojson from https://github.com/gregoiredavid/france-geojson (IGN and INSEE outlines).
A flash is often several strokes, so the ratio to a stroke network should be above 1. What matters is whether it is the same everywhere.
Each source cell is split into 25 points and shared among the regions by where the points fall."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
from scipy.stats import spearmanr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fetch, wglc
TOTAL = 267502
METEORAGE = {'Occitanie': 57195, 'Auvergne-Rhône-Alpes': 48281, 'Nouvelle-Aquitaine': 42264, "Provence-Alpes-Côte d'Azur": 28557,
             'Bourgogne-Franche-Comté': 23079, 'Grand Est': 20318, 'Normandie': 11221, 'Corse': 8584, 'Centre-Val de Loire': 8194,
             'Hauts-de-France': 6594}


def count(y, x, step, n, rings):
    """Strokes inside the rings. y, x: cell centres."""
    o = (np.arange(5) - 2) / 5 * step
    X, Y = np.meshgrid(np.add.outer(x, o).ravel(), np.add.outer(y, o).ravel())
    m = np.zeros(X.size, bool)
    for r in rings:
        m ^= Path(np.array(r)).contains_points(np.c_[X.ravel(), Y.ravel()])
    return float((n * m.reshape(len(y), 5, len(x), 5).mean((1, 3))).sum())


S, W, days, a = fetch.read(sys.argv[1])
a = a[[d.year == 2025 for d in days]].sum(0)
lat, lon, months, b, _ = wglc.read(sys.argv[2])
b = b[[y == 2025 for y, m in months]].sum(0)
rows, rest = [], [0, 0]
for f in json.load(open(sys.argv[3], encoding='utf-8'))['features']:
    g = f['geometry']
    rings = [r for p in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]) for r in p]
    v = count(S + .125, W + .125, .25, a, rings), count(lat, lon, 1 / 12, b, rings)
    if f['properties']['nom'] in METEORAGE:
        rows.append((f['properties']['nom'], METEORAGE[f['properties']['nom']], *v))
    else:
        rest = [rest[0] + v[0], rest[1] + v[1]]
rows.sort(key=lambda r: -r[1])
rows.append(('Île-de-France, Bretagne and Pays de la Loire', TOTAL - sum(METEORAGE.values()), *rest))
print('| Region, 2025 | Météorage flashes | FLASHMAP strokes per flash | WGLC strokes per flash |\n|---|---|---|---|')
for n, m, x, y in rows:
    print(f'| {n} | {m:,} | {x / m:.2f} | {y / m:.2f} |')
T = np.array([r[1:] for r in rows])
print(f'| **All of metropolitan France** | {TOTAL:,} | {T[:, 1].sum() / TOTAL:.2f} | {T[:, 2].sum() / TOTAL:.2f} |')
print('rank correlation of the ten regions: FLASHMAP', round(spearmanr(T[:10, 0], T[:10, 1])[0], 2), 'WGLC', round(spearmanr(T[:10, 0], T[:10, 2])[0], 2))
