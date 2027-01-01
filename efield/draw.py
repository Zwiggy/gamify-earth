"""Draw efield/XX/map.png. usage: python3 efield/draw.py efield/XX     (needs matplotlib)"""
import csv, json, os, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); cc = sys.argv[1].strip('/')[-2:]; C = f'{H}/{cc}/'; B = json.load(open(H + '/../data/borders.json', encoding='utf-8')); R = lambda f: list(csv.DictReader(open(C + f, encoding='utf-8'))); s = json.load(open(C + 'source.json', encoding='utf-8'))
S = R('stations.csv'); one = S[0]['id']; h = [r for r in R('hours.csv') if r['station'] == one]
plt.rcParams.update({'text.color': '#e6edf3', 'axes.labelcolor': '#e6edf3', 'xtick.color': '#b8c3ce', 'ytick.color': '#b8c3ce', 'axes.edgecolor': '#2b3442', 'font.size': 11})
f = plt.figure(figsize=(13, 8), facecolor='#0d1117'); G = f.add_gridspec(2, 2, width_ratios=[1, 1.9], hspace=.34, wspace=.16); a, b, c = f.add_subplot(G[:, 0]), f.add_subplot(G[0, 1]), f.add_subplot(G[1, 1])
for q in (a, b, c): q.set_facecolor('#0d1117'); q.spines[['top', 'right']].set_visible(False)
for k, v in B.items():
    for r in v['rings']: r = np.array(r); a.fill(r[:, 0], r[:, 1], fc='#18202a', ec='#5b6875' if k == cc else '#2b3643', lw=.7)
P = np.concatenate([np.array(r) for r in B[cc]['rings']]); X, Y = ([float(r[k]) for r in S] for k in ('lon', 'lat')); a.scatter(X, Y, s=90, c='#ffd866', edgecolors='white', zorder=3)
for r in S: a.annotate(r['name'], (float(r['lon']), float(r['lat'])), xytext=(0, 10), textcoords='offset points', ha='center')
a.set_xlim(P[:, 0].min() - .8, P[:, 0].max() + .8); a.set_ylim(P[:, 1].min() - .4, P[:, 1].max() + .4); a.set_aspect(1 / np.cos(np.radians(P[:, 1].mean()))); a.set_xticks([]); a.set_yticks([]); a.set_title(f"{B[cc]['name']}: where the field is measured", fontsize=12)
t = np.arange(24) + .5; b.axhline(0, color='#2b3442'); b.plot(t, [100 * float(r['ships_winter']) - 100 for r in h], color='#7cc0ff', lw=2, ls='--', label='Ships on the open oceans, 1928-1929, winter'); b.plot(t, [100 * float(r['polar_night']) - 100 for r in h], color='#ffd866', lw=2.4, label=f"{S[0]['name']}, in the dark of winter")
b.set_xlim(0, 24); b.set_xticks(range(0, 25, 3)); b.set_xlabel('Hour, UTC'); b.set_ylabel('% from the usual'); b.set_title('In quiet weather the field keeps one clock all over the Earth', fontsize=12); b.grid(color='#1e2732'); b.legend(frameon=False, loc='upper left', fontsize=10)
w = [r for r in R('storm.csv') if r['station'] == one]; u = np.array([int(r['time_utc'][11:13]) + int(r['time_utc'][14:16]) / 60 for r in w]); c.fill_between(u, [float(r['lowest']) / 1000 for r in w], [float(r['highest']) / 1000 for r in w], step='post', color='#ffd866', lw=.6)
k = u[[int(r['strokes_10km']) > 0 for r in w]]; c.plot(k, np.full(len(k), max(float(r['highest']) for r in w) / 1000 * 1.12), 'v', color='#ff6b5e', ms=6, label='Lightning within 10 km'); c.set_xlim(0, 24); c.set_xticks(range(0, 25, 3)); c.set_xlabel('Hour, UTC'); c.set_ylabel('Thousand volts per metre'); c.set_title(f"A day of thunder: {w[0]['time_utc'][:10]}", fontsize=12); c.grid(color='#1e2732'); c.legend(frameon=False, loc='lower left', fontsize=10)
f.text(.5, .012, f"Data: {s['attribution']}. Ships' curve: Harrison 2013. Borders: Natural Earth.", ha='center', fontsize=9, color='#9aa7b4'); f.subplots_adjust(left=.03, right=.98, top=.95, bottom=.1); f.savefig(C + 'map.png', dpi=100, facecolor=f.get_facecolor())
