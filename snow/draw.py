"""Draw snow/XX/map.png or ice/XX/map.png: the usual middle of March and a usual winter. usage: python3 snow/draw.py XX, or ice/XX for ice   (needs matplotlib)"""
import csv, json, os, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); folder = sys.argv[1] if '/' in sys.argv[1] else 'snow/' + sys.argv[1]; ice = folder[:3] == 'ice'; cc = folder[-2:]; B = json.load(open(H + '/../data/borders.json', encoding='utf-8')); C = f'{H}/../{folder}/'
R = lambda f: list(csv.DictReader(open(C + f, encoding='utf-8'))); s = json.load(open(C + 'source.json', encoding='utf-8')); N = {}; col = 'ice_cm' if ice else 'depth_cm'
for r in R('normals.csv'): N.setdefault(r['station'], [np.nan] * 36)[int(r['stretch']) - 1] = float(r[col])
A = R('stations.csv'); S = [r for r in A if r['id'] in N]; X, Y = (np.array([float(r[k]) for r in S]) for k in ('lon', 'lat')); V = np.roll(np.array([N[r['id']] for r in S]), 18, 1); T = np.array([N[r['id']][8 if ice else 7] for r in S])      # end of March for ice, 11-20 March for snow
plt.rcParams.update({'text.color': '#e6edf3', 'axes.labelcolor': '#e6edf3', 'xtick.color': '#b8c3ce', 'ytick.color': '#b8c3ce', 'axes.edgecolor': '#2b3442', 'font.size': 11})
f, (a, b) = plt.subplots(1, 2, figsize=(13, 8), facecolor='#0d1117', gridspec_kw=dict(width_ratios=[1, 1.2]))
for q in (a, b): q.set_facecolor('#0d1117')
for k, v in B.items():
    for r in v['rings']: r = np.array(r); a.fill(r[:, 0], r[:, 1], fc='#18202a', ec='#5b6875' if k == cc else '#2b3643', lw=.7)
bx = [X.min(), X.max(), Y.min(), Y.max()]; kw = dict(cmap='cividis', vmin=0, vmax=np.nanpercentile(T, 98))
if os.path.exists(C + 'squares.csv'): Q = np.array([[float(r[k]) for k in ('lon_west', 'lat_south', 'march_cm')] for r in R('squares.csv')]); a.scatter(Q[:, 0] + .1, Q[:, 1] + .05, c=Q[:, 2], s=17, marker='s', linewidths=0, zorder=2, **kw); bx = [min(bx[0], Q[:, 0].min()), max(bx[1], Q[:, 0].max()), min(bx[2], Q[:, 1].min()), max(bx[3], Q[:, 1].max())]
if ice: P = [r for r in A if r['usual_iceout']]; a.scatter([float(r['lon']) for r in P], [float(r['lat']) for r in P], s=16, facecolors='none', edgecolors='#8fe0ee', linewidths=.8, zorder=2)
m = a.scatter(X, Y, s=60 if ice else 22, marker='s' if ice else 'o', c=T, edgecolors='white', linewidths=.6, zorder=3, **kw); c = f.colorbar(m, ax=a, orientation='horizontal', pad=.02, shrink=.7); c.set_label('Usual ice thickness at the end of March, cm' if ice else 'Usual snow depth in the middle of March, cm'); c.outline.set_visible(False)
a.set_xlim(bx[0] - .5, bx[1] + .5); a.set_ylim(bx[2] - .3, bx[3] + .4); a.set_aspect(1 / np.cos(np.radians(Y.mean()))); a.set_xticks([]); a.set_yticks([]); a.set_title(f"{B[cc]['name']}: {len(S)} places with thickness (squares), {len(P)} with dates (rings)" if ice else f"{B[cc]['name']}: {len(S)} stations (circles)", fontsize=12)
o = np.argsort(Y); hue = plt.cm.viridis(np.linspace(.15, .95, len(S))); x = (np.arange(36) + .5) / 3
for n, i in enumerate(o): b.plot(x, V[i], color=hue[n], lw=1.3 if ice else .5, alpha=.9 if ice else .5, label=S[i]['name'] if n in (0, len(S) - 1) else None)
b.set_xlim(0, 12); b.set_ylim(0); b.set_xticks(np.arange(12) + .5, 'Jul Aug Sep Oct Nov Dec Jan Feb Mar Apr May Jun'.split()); b.set_ylabel('cm'); b.set_title('A usual winter at each place, dark: south, light: north', fontsize=13); b.grid(color='#1e2732'); b.legend(frameon=False, loc='upper left'); b.spines[['top', 'right']].set_visible(False)
f.text(.5, .012, f"Data: {s['attribution']}. Borders: Natural Earth.", ha='center', fontsize=9, color='#9aa7b4'); f.tight_layout(rect=(0, .03, 1, 1)); f.savefig(C + 'map.png', dpi=100, facecolor=f.get_facecolor())
