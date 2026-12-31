"""Draw rivers/XX/map.png or levels/XX/map.png. usage: python3 rivers/draw.py rivers/XX     (needs matplotlib)"""
import csv, json, os, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = sys.argv[1].strip('/'); flow = D[:6] == 'rivers'; cc = D[-2:]; C = f'{H}/../{D}/'; B = json.load(open(H + '/../data/borders.json', encoding='utf-8'))
R = lambda f: list(csv.DictReader(open(C + f, encoding='utf-8'))); s = json.load(open(C + 'source.json', encoding='utf-8')); N = {}
for r in R('normals.csv'): N.setdefault(r['station'], [np.nan] * 36)[int(r['stretch']) - 1] = float(r['middle'])
A = R('stations.csv'); S = [r for r in A if r['id'] in N]; X, Y = (np.array([float(r[k]) for r in S]) for k in ('lon', 'lat')); V = np.array([N[r['id']] for r in S]); m = np.nanmean(V, 1)
if flow: k = m > .01; X, Y, V, m = X[k], Y[k], V[k], m[k]; S = [q for q, z in zip(S, k) if z]      # a dry channel has no usual flow to compare with
P = 100 * V / m[:, None] if flow else V - m[:, None]; T = m if flow else np.nanmax(V, 1) - np.nanmin(V, 1)
plt.rcParams.update({'text.color': '#e6edf3', 'axes.labelcolor': '#e6edf3', 'xtick.color': '#b8c3ce', 'ytick.color': '#b8c3ce', 'axes.edgecolor': '#2b3442', 'font.size': 11})
f, (a, b) = plt.subplots(1, 2, figsize=(13, 8), facecolor='#0d1117', gridspec_kw=dict(width_ratios=[1, 1.2]))
for q in (a, b): q.set_facecolor('#0d1117')
for k, v in B.items():
    for r in v['rings']: r = np.array(r); a.fill(r[:, 0], r[:, 1], fc='#18202a', ec='#5b6875' if k == cc else '#2b3643', lw=.7)
old = [r for r in A if r['id'] not in N]; a.scatter([float(r['lon']) for r in old], [float(r['lat']) for r in old], s=5, c='#5b6875', linewidths=0, zorder=2)
from matplotlib.colors import LogNorm
o = np.argsort(T); q = a.scatter(X[o], Y[o], s=10 + 90 * np.sqrt(T[o] / T.max()) if flow else 26, c=T[o], cmap='viridis', norm=LogNorm(max(.5, np.nanpercentile(T, 3)), T.max()) if flow else None, vmin=None if flow else 0, vmax=None if flow else np.nanpercentile(T, 97), edgecolors='white', linewidths=.4, zorder=3)
c = f.colorbar(q, ax=a, orientation='horizontal', pad=.02, shrink=.7, extend='neither' if flow else 'max'); c.set_label('Usual flow, cubic metres a second' if flow else 'Usual difference between the highest and lowest time of the year, cm'); c.outline.set_visible(False)
if flow: c.set_ticks([1, 10, 100]); c.set_ticklabels(['1', '10', '100']); c.ax.minorticks_off()
a.set_xlim(X.min() - .8, X.max() + .8); a.set_ylim(Y.min() - .4, Y.max() + .5); a.set_aspect(1 / np.cos(np.radians(Y.mean()))); a.set_xticks([]); a.set_yticks([]); a.set_title(f"{B[cc]['name']}: {len(S)} {'river places' if flow else 'lake places'} with a usual year" + (f', {len(old)} older (grey)' if old else ''), fontsize=12)
o = np.argsort(Y); hue = plt.cm.viridis(np.linspace(.15, .95, len(S))); x = (np.arange(36) + .5) / 3
for n, i in enumerate(o): b.plot(x, P[i], color=hue[n], lw=.6, alpha=.5, label=S[i]['name'] if n in (0, len(S) - 1) else None)
b.set_xlim(0, 12); b.set_ylim(*((0, np.nanpercentile(P, 99.7)) if flow else np.nanpercentile(P, (.3, 99.7)))); b.set_xticks(np.arange(12) + .5, 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()); b.set_ylabel("Percent of the place's average flow" if flow else "Centimetres from the place's average level"); b.set_title('A usual year at each place, dark: south, light: north', fontsize=13); b.grid(color='#1e2732'); b.legend(frameon=False, loc='upper left'); b.spines[['top', 'right']].set_visible(False)
f.text(.5, .012, f"Data: {s['attribution']}. Borders: Natural Earth.", ha='center', fontsize=9, color='#9aa7b4'); f.tight_layout(rect=(0, .03, 1, 1)); f.savefig(C + 'map.png', dpi=100, facecolor=f.get_facecolor())
