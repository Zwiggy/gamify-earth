"""Draw groundwater/XX/map.png. usage: python3 groundwater/draw.py groundwater/XX     (needs matplotlib)"""
import csv, json, os, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); cc = sys.argv[1].strip('/')[-2:]; C = f'{H}/{cc}/'; B = json.load(open(H + '/../data/borders.json', encoding='utf-8')); R = lambda f: list(csv.DictReader(open(C + f, encoding='utf-8'))); s = json.load(open(C + 'source.json', encoding='utf-8')); N = {}
for r in R('normals.csv'): N.setdefault(r['station'], [np.nan] * 12)[int(r['month']) - 1] = float(r['middle'])
A = R('stations.csv'); S = [r for r in A if r['id'] in N]; old = [r for r in A if r['id'] not in N]; X, Y = (np.array([float(r[k]) for r in S]) for k in ('lon', 'lat')); V = np.array([N[r['id']] for r in S]); T = np.nanmax(V, 1) - np.nanmin(V, 1)
plt.rcParams.update({'text.color': '#e6edf3', 'axes.labelcolor': '#e6edf3', 'xtick.color': '#b8c3ce', 'ytick.color': '#b8c3ce', 'axes.edgecolor': '#2b3442', 'font.size': 11})
f, (a, b) = plt.subplots(1, 2, figsize=(13, 8), facecolor='#0d1117', gridspec_kw=dict(width_ratios=[1, 1.2]))
for q in (a, b): q.set_facecolor('#0d1117')
for k, v in B.items():
    for r in v['rings']: r = np.array(r); a.fill(r[:, 0], r[:, 1], fc='#18202a', ec='#5b6875' if k == cc else '#2b3643', lw=.7)
a.scatter([float(r['lon']) for r in old], [float(r['lat']) for r in old], s=9, c='#5b6875', linewidths=0, zorder=2); o = np.argsort(T); q = a.scatter(X[o], Y[o], s=46, c=T[o], cmap='viridis', vmin=0, vmax=np.percentile(T, 97), edgecolors='white', linewidths=.4, zorder=3)
c = f.colorbar(q, ax=a, orientation='horizontal', pad=.02, shrink=.7, extend='max'); c.set_label('Usual difference between the highest and lowest month, cm'); c.outline.set_visible(False)
a.set_xlim(X.min() - .8, X.max() + .8); a.set_ylim(Y.min() - .4, Y.max() + .5); a.set_aspect(1 / np.cos(np.radians(Y.mean()))); a.set_xticks([]); a.set_yticks([]); a.set_title(f"{B[cc]['name']}: {len(S)} groundwater stations with a usual year" + (f', {len(old)} others (grey)' if old else ''), fontsize=12)
o = np.argsort(Y); hue = plt.cm.viridis(np.linspace(.15, .95, len(S)))
for n, i in enumerate(o): b.plot(np.arange(12) + .5, V[i], color=hue[n], lw=.9, alpha=.6, label=S[i]['name'] if n in (0, len(S) - 1) else None)
b.set_xlim(0, 12); b.set_xticks(np.arange(12) + .5, 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()); b.set_ylabel("Centimetres from the station's average level"); b.set_title('A usual year at each station, dark: south, light: north', fontsize=13); b.grid(color='#1e2732'); b.legend(frameon=False, loc='upper left'); b.spines[['top', 'right']].set_visible(False)
f.text(.5, .012, f"Data: {s['attribution']}. Borders: Natural Earth.", ha='center', fontsize=9, color='#9aa7b4'); f.tight_layout(rect=(0, .03, 1, 1)); f.savefig(C + 'map.png', dpi=100, facecolor=f.get_facecolor())
