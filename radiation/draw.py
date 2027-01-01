"""Draw radiation/XX/map.png. usage: python3 radiation/draw.py radiation/XX     (needs matplotlib; volunteers.csv and snow.csv are drawn if they are there)"""
import csv, json, os, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); cc = sys.argv[1].strip('/')[-2:]; C = f'{H}/{cc}/'; B = json.load(open(H + '/../data/borders.json', encoding='utf-8')); R = lambda f: list(csv.DictReader(open(C + f, encoding='utf-8'))) if os.path.exists(C + f) else []; s = json.load(open(C + 'source.json', encoding='utf-8'))
S, V, N = R('stations.csv'), R('volunteers.csv'), R('snow.csv'); K = dict(cmap='inferno', vmin=.04, vmax=.24, linewidths=0)
plt.rcParams.update({'text.color': '#e6edf3', 'axes.labelcolor': '#e6edf3', 'xtick.color': '#b8c3ce', 'ytick.color': '#b8c3ce', 'axes.edgecolor': '#2b3442', 'font.size': 11})
f, A = plt.subplots(1, 3 if N else 2, figsize=(16 if N else 11, 8), facecolor='#0d1117', gridspec_kw=dict(width_ratios=[1, 1, .9][:3 if N else 2])); X, Y = (np.array([float(r[k]) for r in S]) for k in ('lon', 'lat'))
for a in A: a.set_facecolor('#0d1117')
def land(a, t):
    for k, v in B.items():
        for r in v['rings']: r = np.array(r); a.fill(r[:, 0], r[:, 1], fc='#18202a', ec='#5b6875' if k == cc else '#2b3643', lw=.7, zorder=0)
    a.set_xlim(X.min() - .6, X.max() + .6); a.set_ylim(Y.min() - .4, Y.max() + .4); a.set_aspect(1 / np.cos(np.radians(Y.mean()))); a.set_xticks([]); a.set_yticks([]); a.set_title(t, fontsize=12)
land(A[0], f'{len(S)} official stations, usual dose rate'); q = A[0].scatter(X, Y, s=46, c=[float(r['usual']) for r in S], **K); land(A[1], f'{len(V)} squares measured by volunteers'); A[1].scatter([float(r['lon']) for r in V], [float(r['lat']) for r in V], s=7, c=[float(r['counts_a_minute']) / 334 for r in V], marker='s', **K)
c = f.colorbar(q, ax=list(A[:2]), orientation='horizontal', pad=.02, shrink=.5, extend='max'); c.set_label('Microsieverts an hour (volunteers: counts a minute / 334)'); c.outline.set_visible(False)
if N:
    a = A[2]; v = [float(r['percent_of_bare_ground']) for r in N]; a.bar(range(len(N)), v, color='#9fc6ee', width=.8); a.set_ylim(0, 110); a.axhline(100, color='#5b6875', lw=1, ls='--'); a.set_xticks(range(len(N)), ['none'] + [f"{r['from_cm']}-{r['to_cm']}" if int(r['to_cm']) < 200 else f"over {r['from_cm']}" for r in N[1:]], rotation=45); a.set_xlabel('Snow on the ground, cm'); a.set_title('Snow hides the ground: percent of bare ground', fontsize=12); a.spines[['top', 'right']].set_visible(False); [a.text(i, y + 1.5, f'{y:.0f}', ha='center', fontsize=10) for i, y in enumerate(v)]
f.text(.5, -.03, f"Data: {s['attribution']}. Borders: Natural Earth.", ha='center', fontsize=9, color='#9aa7b4'); f.savefig(C + 'map.png', dpi=100, facecolor=f.get_facecolor(), bbox_inches='tight')
