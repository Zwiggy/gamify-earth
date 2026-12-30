"""Draw aurora/XX/map.png: the stations on the country, and the hours when the field is active. usage: python3 aurora/draw.py XX   (needs matplotlib)"""
import csv, json, os, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); cc = sys.argv[1]; B = json.load(open(H + '/../data/borders.json', encoding='utf-8'))
R = lambda f: list(csv.DictReader(open(f'{H}/{cc}/{f}', encoding='utf-8'))); S = sorted(R('stations.csv'), key=lambda r: -float(r['lat'])); s = json.load(open(f'{H}/{cc}/source.json', encoding='utf-8'))
T = np.zeros((2, len(S), 12, 24)); I = {r['id']: i for i, r in enumerate(S)}
for r in R('hours.csv'):
    T[:, I[r['station']], int(r['month']) - 1, int(r['hour_utc'])] = int(r['hours']), int(r['active'])
plt.rcParams.update({'text.color': '#e6edf3', 'axes.labelcolor': '#e6edf3', 'xtick.color': '#b8c3ce', 'ytick.color': '#b8c3ce', 'font.size': 11})
f, (a, b) = plt.subplots(1, 2, figsize=(13, 7.5), facecolor='#0d1117', gridspec_kw=dict(width_ratios=[1, 1.35]))
for x in (a, b): x.set_facecolor('#0d1117')
for k, v in B.items():
    for r in v['rings']:
        r = np.array(r); a.fill(r[:, 0], r[:, 1], fc='#18202a' if k == cc else 'none', ec='#dbe2ea' if k == cc else '#3a4552', lw=1.2 if k == cc else .6)
P = np.array([p for r in B[cc]['rings'] for p in r]); X = np.array([float(r['lon']) for r in S]); Y = np.array([float(r['lat']) for r in S]); q = 100 * T[1].sum((1, 2)) / T[0].sum((1, 2))
a.scatter(X, Y, s=160, c=q, cmap='viridis', vmin=0, edgecolors='white', zorder=3)
for x, y, r, v in zip(X, Y, S, q): a.annotate(f"{r['name']}  {v:.1f} %", (x, y), (9, -4), textcoords='offset points', fontsize=10)
a.set_xlim(P[:, 0].min() - .5, P[:, 0].max() + 1.5); a.set_ylim(P[:, 1].min() - .3, P[:, 1].max() + .3); a.set_aspect(1 / np.cos(np.radians(Y.mean()))); a.set_xticks([]); a.set_yticks([])
a.set_title(f"{B[cc]['name']}: share of hours when the field\nswings by 100 nT or more", fontsize=13)
m = b.imshow(100 * T[1].sum(0) / np.maximum(1, T[0].sum(0)), aspect='auto', cmap='viridis', vmin=0); b.set_xticks(range(0, 24, 3)); b.set_yticks(range(12), 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()); b.set_xlabel('Hour of the day, UTC')
b.set_title('All stations together, by month and hour', fontsize=13); c = f.colorbar(m, ax=b, pad=.02); c.set_label('Active hours, %'); c.outline.set_visible(False)
f.text(.5, .015, f"Data: {s['attribution']}. {s['period']}. Borders: Natural Earth.", ha='center', fontsize=9, color='#9aa7b4'); f.tight_layout(rect=(0, .035, 1, 1)); f.savefig(f'{H}/{cc}/map.png', dpi=100, facecolor=f.get_facecolor())
