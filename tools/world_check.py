"""Figures for a country's quality.md: FLASHMAP against itself and against the other world network, WGLC, 2019-2025.
Needs netCDF4, numpy, matplotlib. usage: python3 tools/world_check.py CC FLASHMAP_FILE WGLC_FILE
Both are put on FLASHMAP's cells of 0.25 degree (three by three WGLC cells make one). A cell counts when its centre is in the country."""
import os, sys
import numpy as np
from matplotlib.path import Path
ROOT = os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), '..')
CC, ff, wf = sys.argv[1:4]
sys.path[:0] = [os.path.join(ROOT, 'tools'), os.path.join(ROOT, 'countries', CC, 'world'), os.path.join(ROOT, 'countries', CC)]
from common import BORDERS
import fetch, wglc
S, W, days, n = fetch.read(ff)
X, Y = np.meshgrid(W + .125, S + .125)
m = np.zeros(X.size, bool)
for r in BORDERS[CC]['rings']:
    m |= Path(np.array(r)[:, :2]).contains_points(np.c_[X.ravel(), Y.ravel()])
m = m.reshape(X.shape)
KM = ((111.19 * .25) ** 2 * np.cos(np.radians(Y)))[m]
P = np.c_[Y[m], X[m]]
yr, mo = np.array([d.year for d in days]), np.array([d.month for d in days])
c = n[:, m].astype(float)
_, _, M, w, _ = wglc.read(wf, box=fetch.BOX)
q = w.reshape(len(M), len(S), 3, len(W), 3).sum((2, 4))[:, m]
M = np.array(M)
use = (M[:, 0] >= 2019) & (M[:, 0] <= 2025)
q, M = q[use], M[use]
D, T, G, YS = c.sum(1), c.sum(0), q.sum(0), range(2019, 2026)
R = lambda v: ' '.join(f'{x:.3g}' for x in v)
print(CC, '| cells', len(KM), '| km2', round(KM.sum()), '| days', len(days), '| ground strokes', int(T.sum()), '| fewest in a cell', int(T.min()))
print('strokes per km2 a year: FLASHMAP %.3g, WGLC %.3g, share %.2f' % (T.sum() / KM.sum() / 7, G.sum() / KM.sum() / 7, G.sum() / T.sum()), '| cells, 5th, 50th, 95th percentile:', R(np.percentile(T / KM / 7, [5, 50, 95])))
print('by year, FLASHMAP:', R(D[yr == y].sum() / KM.sum() for y in YS), '| WGLC:', R(q[M[:, 0] == y].sum() / KM.sum() for y in YS))
print('by calendar month %, FLASHMAP:', R(100 * D[mo == k].sum() / D.sum() for k in range(1, 13)), '| WGLC:', R(100 * q[M[:, 1] == k].sum() / G.sum() for k in range(1, 13)))
print('correlation of the two over the cells: %.2f' % np.corrcoef(T / KM, G / KM)[0, 1], '| over the 84 months: %.2f' % np.corrcoef([D[(yr == a) & (mo == b)].sum() for a, b in M], q.sum(1))[0, 1])
print('each year against all seven:', R(np.corrcoef(c[yr == y].sum(0), T)[0, 1] for y in YS))
print('days without a stroke:', int((D == 0).sum()), '| busiest:', days[int(D.argmax())], int(D.max()), '| ten busiest hold %.0f %%' % (100 * np.sort(D)[-10:].sum() / D.sum()))
for name, v in (('FLASHMAP', T / KM / 7), ('WGLC', G / KM / 7)):
    o = np.argsort(v)
    print(name, 'brightest cells:', ', '.join(f'{P[k][0]:.2f} {P[k][1]:.2f} ({v[k]:.3g})' for k in o[::-1][:3]), '| darkest:', ', '.join(f'{P[k][0]:.2f} {P[k][1]:.2f} ({v[k]:.3g})' for k in o[:3]))
print('| Part | Cells | FLASHMAP per km² a year | WGLC | WGLC for one FLASHMAP |\n|---|---|---|---|---|')
for ax, a in ((0, 'N'), (1, 'E')):
    e = np.unique(np.linspace(np.floor(P[:, ax].min()), np.ceil(P[:, ax].max()), 6).round())
    for lo, hi in zip(e[:-1], e[1:]):
        k = (P[:, ax] >= lo) & (P[:, ax] < hi)
        if k.any():
            print(f'| {lo:.0f} to {hi:.0f} {a} | {k.sum()} | {T[k].sum() / KM[k].sum() / 7:.3g} | {G[k].sum() / KM[k].sum() / 7:.3g} | {G[k].sum() / T[k].sum():.2f} |')
