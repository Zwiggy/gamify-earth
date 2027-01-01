"""Draw magnetic/XX/map.png. usage: python3 magnetic/draw.py magnetic/XX     (needs matplotlib and numpy; spectrum.csv is drawn if it is there)"""
import csv, importlib.util, json, os, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); cc = sys.argv[1].strip('/')[-2:]; C = f'{H}/{cc}/'; B = json.load(open(H + '/../data/borders.json', encoding='utf-8')); R = lambda f: list(csv.DictReader(open(C + f, encoding='utf-8'))) if os.path.exists(C + f) else []; s = json.load(open(C + 'source.json', encoding='utf-8'))
_s = importlib.util.spec_from_file_location('magtest', H + '/FI/test.py'); T = importlib.util.module_from_spec(_s); _s.loader.exec_module(T); G = T.igrf(H + '/igrf14coeffs.txt'); S, N, Q = R('stations.csv'), R('normals.csv'), R('spectrum.csv')
plt.rcParams.update({'text.color': '#e6edf3', 'axes.labelcolor': '#e6edf3', 'xtick.color': '#b8c3ce', 'ytick.color': '#b8c3ce', 'axes.edgecolor': '#2b3442', 'font.size': 11})
f = plt.figure(figsize=(15, 8), facecolor='#0d1117', layout='constrained'); g = f.add_gridspec(2 if Q else 1, 2, width_ratios=[.8, 1.2]); a = f.add_subplot(g[:, 0], facecolor='#0d1117'); X, Y = (np.array([float(r[k]) for r in S]) for k in ('lon', 'lat'))
for k, v in B.items():
    for r in v['rings']: r = np.array(r); a.fill(r[:, 0], r[:, 1], fc='#18202a', ec='#5b6875' if k == cc else '#2b3643', lw=.7, zorder=0)
x0, x1, y0, y1 = X.min() - 2, X.max() + 2.5, Y.min() - 1, Y.max() + .9; lo, la = np.linspace(x0, x1, 25), np.linspace(y0, y1, 25); Z = np.array([[np.degrees(np.arctan2(*G(p, q, 2027.0)[1::-1])) for q in lo] for p in la])
k = a.contour(lo, la, Z, levels=np.arange(-180, 181, 1), colors='#e0a44a', linewidths=1, alpha=.8)
for L, sg in zip(k.levels, k.allsegs):
    for q in sg:
        if len(q): i = np.argmin(abs(q[:, 1] - (y0 + .975 * (y1 - y0)))) if q[:, 1].max() > y0 + .975 * (y1 - y0) else np.argmin(abs(q[:, 1] - q[:, 1].mean())); a.text(*q[i], f'{L:.0f}°', color='#e0a44a', fontsize=10, ha='center', va='center', bbox=dict(fc='#0d1117', ec='none', pad=1.5), clip_on=True)
a.set_facecolor('#0d1117'); a.scatter(X, Y, s=60, c='#8fc4f5', edgecolors='#0d1117', zorder=3)
for r in S: a.annotate(r['name'], (float(r['lon']), float(r['lat'])), xytext=(7, 4), textcoords='offset points', fontsize=10)
a.set_xlim(x0, x1); a.set_ylim(y0, y1); a.set_aspect(1 / np.cos(np.radians(Y.mean()))); a.set_xticks([]); a.set_yticks([]); a.set_title('How far east of true north a compass points, 2027', fontsize=12)
a = f.add_subplot(g[0, 1], facecolor='#0d1117'); i = min(S, key=lambda r: float(r['lat']))
for m, n, c in ((6, 'June', '#ffb454'), (3, 'March', '#8fc4f5'), (12, 'December', '#8d97a3')): v = [float(r['sixtieths']) / 60 for r in N if r['station'] == i['id'] and int(r['month']) == m]; a.plot(np.arange(24) + .5, v, color=c, lw=2); k = 12 if m != 3 else 7; a.annotate(n, (k + .5, v[k]), xytext=(4, {6: -14, 3: 8, 12: 8}[m]), textcoords='offset points', color=c)
a.set_xlim(0, 24); a.set_xticks(range(0, 25, 3)); a.set_xlabel('Hour of the day, UTC'); a.set_ylabel('Degrees, east is up'); a.axhline(0, color='#2b3442', lw=1, zorder=0); a.spines[['top', 'right']].set_visible(False); a.set_title(f"The needle's calm day at {i['name']}", fontsize=12)
if Q:
    a = f.add_subplot(g[1, 1], facecolor='#0d1117'); h, v = (np.array([float(r[k]) for r in Q]) for k in ('hours', 'nT')); j = len(h) // 2; a.plot(h, v, color='#6b7887', lw=1); a.plot(h[j - 2:j + 3], v[j - 2:j + 3], color='#ffe08a', lw=2.5); a.annotate("the Moon's tide, 12.42 hours", (h[j], v[j]), xytext=(25, 2), textcoords='offset points', color='#ffe08a', va='center'); 
    for e, t in ((1, 'the same wave,\nchanging with the year'), (-1, '')): u = 24 / (24 / 12.4206 + e / 365.25); n = np.argmin(abs(h - u)); a.plot(h[n], v[n - 1:n + 2].max(), 'o', ms=9, mfc='none', mec='#ffb454'); t and a.annotate(t, (h[n], v[n - 1:n + 2].max()), xytext=(-12, -4), textcoords='offset points', ha='right', color='#ffb454', fontsize=10)
    a.set_ylim(0, v.max() * 1.15); a.spines[['top', 'right']].set_visible(False); a.set_xlabel('Length of the wave, hours'); a.set_ylabel('Strength, nT'); a.set_title('Does the Moon move the needle? Waves found in the four southern stations', fontsize=12)
f.supxlabel(f"Data: {s['attribution']}. Lines: IGRF-14. Borders: Natural Earth.", fontsize=9, color='#9aa7b4'); f.savefig(C + 'map.png', dpi=100, facecolor=f.get_facecolor())
