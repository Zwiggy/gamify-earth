"""Draw sealevel/XX/map.png. usage: python3 sealevel/draw.py sealevel/XX     (needs matplotlib; history.csv is drawn if it is there)"""
import csv, json, os, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); cc = sys.argv[1].strip('/')[-2:]; C = f'{H}/{cc}/'; B = json.load(open(H + '/../data/borders.json', encoding='utf-8')); R = lambda f: list(csv.DictReader(open(C + f, encoding='utf-8'))) if os.path.exists(C + f) else []; s = json.load(open(C + 'source.json', encoding='utf-8'))
S, G = R('stations.csv'), {}
for r in R('history.csv'): G.setdefault(r['station'], []).append((int(r['year']), float(r['cm'])))
plt.rcParams.update({'text.color': '#e6edf3', 'axes.labelcolor': '#e6edf3', 'xtick.color': '#b8c3ce', 'ytick.color': '#b8c3ce', 'axes.edgecolor': '#2b3442', 'font.size': 11})
f, A = plt.subplots(1, 2 if G else 1, figsize=(15 if G else 7, 8), facecolor='#0d1117', layout='constrained', squeeze=False, gridspec_kw=dict(width_ratios=[.8, 1.2] if G else [1])); A = A[0]; X, Y = (np.array([float(r[k]) for r in S]) for k in ('lon', 'lat'))
for a in A: a.set_facecolor('#0d1117')
a = A[0]
for k, v in B.items():
    for r in v['rings']: r = np.array(r); a.fill(r[:, 0], r[:, 1], fc='#18202a', ec='#5b6875' if k == cc else '#2b3643', lw=.7, zorder=0)
a.set_xlim(X.min() - 1.5, X.max() + 3); a.set_ylim(Y.min() - .8, Y.max() + .8); a.set_aspect(1 / np.cos(np.radians(Y.mean()))); a.set_xticks([]); a.set_yticks([]); a.set_title('How fast the sea sinks or rises against the shore, mm a year', fontsize=12)
v = np.array([float(r['rate_mm']) if r.get('rate_mm') else np.nan for r in S]); m = max(1, np.nanmax(abs(v))) if np.isfinite(v).any() else 1; K = plt.get_cmap('coolwarm_r'); o = np.argsort(Y); col = {S[i]['id']: K(.5 + v[i] / m / 2) if np.isfinite(v[i]) else '#6b7887' for i in range(len(S))}; a.scatter(X, Y, s=90, c=[col[r['id']] for r in S], edgecolors='#0d1117', zorder=3)
for r, q in zip(S, v):
    if np.isfinite(q) or not np.isfinite(v).any(): a.annotate(f"{r['name'].split()[0]}" + (f' {q:+.1f}'.replace('-', '−') if np.isfinite(q) else ''), (float(r['lon']), float(r['lat'])), xytext=(8, 4), textcoords='offset points', fontsize=10)
if G:
    a = A[1]; L = sorted(G, key=lambda i: next(float(r['lat']) for r in S if r['id'] == i)); step = 30
    for j, i in enumerate(L):
        q = np.array(sorted(G[i])); gap = np.where(np.diff(q[:, 0], prepend=q[0, 0]) > 1)[0]; a.plot(np.insert(q[:, 0], gap, np.nan), np.insert(q[:, 1], gap, np.nan) + j * step, color=col[i], lw=1.3); a.text(q[-1, 0] + 1.5, j * step, next(r['name'] for r in S if r['id'] == i).split()[0], va='center', fontsize=10)
    a.set_title('Yearly mean height of the sea, seen from the shore', fontsize=12); a.set_yticks([]); a.spines[['top', 'right', 'left']].set_visible(False); x0 = a.get_xlim()[0]; a.set_xlim(x0, 2044); a.plot([x0 + 3] * 2, [0, 50], color='#e6edf3', lw=3); a.text(x0 + 5, 25, '50 cm', va='center')
f.supxlabel(f"Data: {s['attribution']}. Borders: Natural Earth.", fontsize=9, color='#9aa7b4'); f.savefig(C + 'map.png', dpi=100, facecolor=f.get_facecolor())
