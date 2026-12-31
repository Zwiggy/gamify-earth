"""Draw sea/XX/map.png: the usual August in squares (if there are any), the stations, and their year. usage: python3 sea/draw.py XX, or lakes/XX   (needs matplotlib)"""
import csv, json, os, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); folder = sys.argv[1] if '/' in sys.argv[1] else 'sea/' + sys.argv[1]; cc = folder[-2:]; B = json.load(open(H + '/../data/borders.json', encoding='utf-8')); C = f'{H}/../{folder}/'
R = lambda f: list(csv.DictReader(open(C + f, encoding='utf-8'))); S = R('stations.csv'); s = json.load(open(C + 'source.json', encoding='utf-8')); N = R('normals.csv')
plt.rcParams.update({'text.color': '#e6edf3', 'axes.labelcolor': '#e6edf3', 'xtick.color': '#b8c3ce', 'ytick.color': '#b8c3ce', 'axes.edgecolor': '#2b3442', 'font.size': 11})
f, (a, b) = plt.subplots(1, 2, figsize=(13, 8), facecolor='#0d1117', gridspec_kw=dict(width_ratios=[1, 1.2]))
for q in (a, b): q.set_facecolor('#0d1117')
for k, v in B.items():
    for r in v['rings']: r = np.array(r); a.fill(r[:, 0], r[:, 1], fc='#18202a', ec='#5b6875' if k == cc else '#2b3643', lw=.7)
X = np.array([float(r['lon']) for r in S]); Y = np.array([float(r['lat']) for r in S]); bx = [X.min(), X.max(), Y.min(), Y.max()]
if os.path.exists(C + 'squares.csv'):
    Q = np.array([[float(r[k]) for k in ('lon_west', 'lat_south', 'august_c')] for r in R('squares.csv')]); m = a.scatter(Q[:, 0] + .05, Q[:, 1] + .05, c=Q[:, 2], s=13, marker='s', cmap='cividis', linewidths=0, zorder=2)
    c = f.colorbar(m, ax=a, orientation='horizontal', pad=.02, shrink=.7); c.set_label('Usual August, degrees C'); c.outline.set_visible(False); bx = [min(bx[0], Q[:, 0].min()), max(bx[1], Q[:, 0].max()), min(bx[2], Q[:, 1].min()), max(bx[3], Q[:, 1].max())]
a.scatter(X, Y, s=46, c='#ff8a4c', edgecolors='white', linewidths=1, zorder=3); a.set_xlim(bx[0] - .5, bx[1] + .5); a.set_ylim(bx[2] - .3, bx[3] + .4); a.set_aspect(1 / np.cos(np.radians(Y.mean()))); a.set_xticks([]); a.set_yticks([]); a.set_title(f"{B[cc]['name']}: {'automatic stations' if folder[:3] == 'sea' else 'daily stations'} (circles)", fontsize=13)
o = np.argsort(Y); col = plt.cm.viridis(np.linspace(.15, .95, len(S)))
for n, i in enumerate(o):
    L = [(int(r['stretch']), float(r['mean_c'])) for r in N if r['station'] == S[i]['id']]; x = np.arange(1, 37); y = np.full(36, np.nan)
    for k, v in L: y[k - 1] = v
    b.plot((x - .5) / 3, y, color=col[n], lw=1.4, label=S[i]['name'] if n in (0, len(S) - 1) else None)
b.set_xlim(0, 12); b.set_xticks(np.arange(12) + .5, 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()); b.set_ylabel('Degrees C'); b.set_title('A usual year at each station, dark: south, light: north', fontsize=13); b.grid(color='#1e2732'); b.legend(frameon=False, loc='upper left'); b.spines[['top', 'right']].set_visible(False)
f.text(.5, .012, f"Data: {s['attribution']}. Borders: Natural Earth.", ha='center', fontsize=9, color='#9aa7b4'); f.tight_layout(rect=(0, .03, 1, 1)); f.savefig(C + 'map.png', dpi=100, facecolor=f.get_facecolor())
