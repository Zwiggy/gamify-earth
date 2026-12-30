"""France: how good is the map's data? Needs netCDF4, numpy and matplotlib. usage: python3 check.py FLASHMAP_FILE WGLC_FILE"""
import os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
import fetch, wglc


def inside(x, y):
    X, Y = np.meshgrid(x, y); m = np.zeros(X.shape, bool)
    for r in BORDERS["FR"]['rings']:
        m |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()]).reshape(X.shape)
    return m, Y


S, W, days, n = fetch.read(sys.argv[1])
m, Y = inside(W + .125, S + .125)
km2 = 27.8 ** 2 * np.cos(np.radians(Y[m]))
c = n[:, m]
yr, mo, dd = (np.array([getattr(d, a) for d in days]) for a in ('year', 'month', 'day'))
YR = range(2019, 2026)
tot = c.sum(0)
print('days', len(days), '| cells', int(m.sum()), '| area km2', int(km2.sum()), '| strokes', int(tot.sum()), '| per km2 a year', round(tot.sum() / km2.sum() / 7, 3))
print('strokes in a cell in seven years: fewest', int(tot.min()), 'median', int(np.median(tot)), 'most', int(tot.max()), '| cells under 100:', int((tot < 100).sum()), '| empty:', int((tot == 0).sum()))
print('strokes by year', [int(c[yr == y].sum()) for y in YR])
print('share by calendar month %', [round(100 * float(c[mo == k].sum() / tot.sum()), 1) for k in range(1, 13)])
day = np.sort(c.sum(1))[::-1]
print('share on the ten busiest days %', round(100 * float(day[:10].sum() / tot.sum()), 1), '| days with no stroke', int((day == 0).sum()))
r = lambda a, b: round(float(np.corrcoef(a.argsort().argsort(), b.argsort().argsort())[0, 1]), 2)
odd = np.isin(yr, (2019, 2021, 2023, 2025))
print('rank correlation, odd years against even years', r(c[odd].sum(0) / km2, c[~odd].sum(0) / km2))
lat, lon, months, k, _ = wglc.read(sys.argv[2])
w, _ = inside(lon, lat)
A = np.zeros((7, 12))
for i, (y, q) in enumerate(months):
    if 2019 <= y <= 2025:
        A[y - 2019, q - 1] = k[i][w].sum()
late, early = (np.array([c[(yr == y) & s].sum() for y in YR]) for s in (mo > 10, mo <= 10))
print('November and December by year', late.astype(int).tolist(), '= % of all', [round(100 * float(x / tot.sum()), 1) for x in late])
print('WGLC over FLASHMAP, November and December, by year', (A[:, 10:].sum(1) / late).round(2).tolist())
print('WGLC over FLASHMAP, January to October, by year', (A[:, :10].sum(1) / early).round(2).tolist())
