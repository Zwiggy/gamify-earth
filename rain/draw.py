"""Draw rain/XX/map.png: a usual year in squares (if there are any), the stations, and their months. usage: python3 rain/draw.py XX   (needs matplotlib)"""
import csv, json, os, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); cc = sys.argv[1]; B = json.load(open(H + '/../data/borders.json', encoding='utf-8')); C = f'{H}/{cc}/'
R = lambda f: list(csv.DictReader(open(C + f, encoding='utf-8'))); s = json.load(open(C + 'source.json', encoding='utf-8')); N = {}
for r in R('normals.csv'): N.setdefault(r['station'], [0] * 12)[int(r['month']) - 1] = float(r['rain_mm'])
S = [r for r in R('stations.csv') if r['id'] in N]; X, Y = (np.array([float(r[k]) for r in S]) for k in ('lon', 'lat')); V = np.array([N[r['id']] for r in S]); T = V.sum(1)
plt.rcParams.update({'text.color': '#e6edf3', 'axes.labelcolor': '#e6edf3', 'xtick.color': '#b8c3ce', 'ytick.color': '#b8c3ce', 'axes.edgecolor': '#2b3442', 'font.size': 11})
f, (a, b) = plt.subplots(1, 2, figsize=(13, 8), facecolor='#0d1117', gridspec_kw=dict(width_ratios=[1, 1.2]))
for q in (a, b): q.set_facecolor('#0d1117')
for k, v in B.items():
    for r in v['rings']: r = np.array(r); a.fill(r[:, 0], r[:, 1], fc='#18202a', ec='#5b6875' if k == cc else '#2b3643', lw=.7)
lo, hi = np.percentile(T, [2, 98]); bx = [X.min(), X.max(), Y.min(), Y.max()]; kw = dict(cmap='cividis', vmin=lo, vmax=hi)
if os.path.exists(C + 'squares.csv'): Q = np.array([[float(r[k]) for k in ('lon_west', 'lat_south', 'year_mm')] for r in R('squares.csv')]); a.scatter(Q[:, 0] + .1, Q[:, 1] + .05, c=Q[:, 2], s=17, marker='s', linewidths=0, zorder=2, **kw); bx = [min(bx[0], Q[:, 0].min()), max(bx[1], Q[:, 0].max()), min(bx[2], Q[:, 1].min()), max(bx[3], Q[:, 1].max())]
m = a.scatter(X, Y, s=26, c=T, edgecolors='white', linewidths=.6, zorder=3, **kw); c = f.colorbar(m, ax=a, orientation='horizontal', pad=.02, shrink=.7); c.set_label('Usual rain and melted snow in a year, mm'); c.outline.set_visible(False)
a.set_xlim(bx[0] - .5, bx[1] + .5); a.set_ylim(bx[2] - .3, bx[3] + .4); a.set_aspect(1 / np.cos(np.radians(Y.mean()))); a.set_xticks([]); a.set_yticks([]); a.set_title(f"{B[cc]['name']}: {len(S)} stations (circles)", fontsize=13)
x = np.arange(12); b.bar(x, np.median(V, 0), color='#2f6fc4', width=.75); b.vlines(x, *np.percentile(V, [10, 90], axis=0), color='#b9f0ff', lw=2)
b.set_xticks(x, 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()); b.set_ylabel('mm'); b.set_title('A usual month at the middle station. Lines hold eight stations in ten', fontsize=13); b.grid(axis='y', color='#1e2732'); b.set_axisbelow(True); b.spines[['top', 'right']].set_visible(False)
f.text(.5, .012, f"Data: {s['attribution']}. Borders: Natural Earth.", ha='center', fontsize=9, color='#9aa7b4'); f.tight_layout(rect=(0, .03, 1, 1)); f.savefig(C + 'map.png', dpi=100, facecolor=f.get_facecolor())
