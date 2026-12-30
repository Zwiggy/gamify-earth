"""France overseas: strokes per km2 a year in both world networks, 2019-2025. Needs netCDF4, numpy and matplotlib.
usage: python3 overseas.py FLASHMAP_FILE WGLC_FILE
Each source cell is split into 25 points; its strokes count by the share of points inside the territory."""
import os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from grid import OVERSEAS
import fetch, wglc


def part(lat, lon, d):
    o = (np.arange(5) - 2) / 5 * d
    X, Y = np.meshgrid((lon[:, None] + o).ravel(), (lat[:, None] + o).ravel()); m = np.zeros(X.size, bool)
    for r in BORDERS['FR']['rings']:
        m |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()])
    f = m.reshape(X.shape).reshape(len(lat), 5, len(lon), 5).mean((1, 3))
    return f, (f * (d * 111.2) ** 2 * np.cos(np.radians(lat))[:, None]).sum()


rank = lambda a, b: round(float(np.corrcoef(a.argsort().argsort(), b.argsort().argsort())[0, 1]), 2)
for name, box in OVERSEAS.items():
    S, W, days, n = fetch.read(sys.argv[1], box)
    f, km2 = part(S + .125, W + .125, .25)
    s = (n * f).sum((1, 2)); mo = np.array([(d.year - 2019) * 12 + d.month - 1 for d in days]); F = np.bincount(mo, s, 84)
    lat, lon, months, k, _ = wglc.read(sys.argv[2], box)
    g, _ = part(np.asarray(lat, float), np.asarray(lon, float), 1 / 12)
    G = np.zeros(84)
    for i, (y, q) in enumerate(months):
        if 2019 <= y <= 2025: G[(y - 2019) * 12 + q - 1] = (k[i] * g).sum()
    c = F.reshape(7, 12).sum(0)
    print(name, '| km2', int(km2), '| FLASHMAP strokes', int(F.sum()), 'per km2 a year', round(F.sum() / km2 / 7, 2), '| WGLC', int(G.sum()), round(G.sum() / km2 / 7, 2),
          '| same months busy in both, rank correlation', rank(F, G), '| three busiest calendar months', (np.argsort(-c)[:3] + 1).tolist(), f'{100 * np.sort(c)[-3:].sum() / c.sum():.0f} %',
          '| busiest day', f'{100 * s.max() / s.sum():.0f} %', '| by year', F.reshape(7, 12).sum(1).astype(int).tolist())
