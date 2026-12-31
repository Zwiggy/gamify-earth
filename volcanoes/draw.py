"""Draw volcanoes/XX/map.png from volcanoes.csv and eruptions.csv. usage: python3 volcanoes/draw.py volcanoes/IS     needs matplotlib"""
import csv, json, os, sys
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
d = sys.argv[1].rstrip('/'); cc = os.path.basename(d); R = lambda f: list(csv.DictReader(open(f'{d}/{f}', encoding='utf-8'))); V = R('volcanoes.csv'); n, last = {}, {}
for e in R('eruptions.csv'):
    if 'nconfirmed' not in e['type']: n[e['volcano']] = n.get(e['volcano'], 0) + 1; last[e['volcano']] = max(last.get(e['volcano'], -99999), int(e['year']))
B = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'borders.json'), encoding='utf-8')); f, a = plt.subplots(figsize=(11, 8), facecolor='#0d1117'); a.set_facecolor('#0d1117')
x, y = np.array([float(v['lon']) for v in V]), np.array([float(v['lat']) for v in V]); g = B[cc]; g = g.get('geometry', g) if isinstance(g, dict) else g
def rings(q):
    if isinstance(q, dict): [rings(v) for v in q.values()]
    elif isinstance(q, list) and q:
        if isinstance(q[0], list) and q[0] and isinstance(q[0][0], (int, float)): a.fill(*np.array(q)[:, :2].T, facecolor='#1b232d', edgecolor='#4a5a6c', lw=.8)
        else: [rings(v) for v in q]
rings(g); N = np.array([n.get(v['id'], 0) for v in V]); a.scatter(x, y, s=60 + 14 * N, marker='^', c=np.where(N > 0, '#ff7a4a', '#7d8a98'), edgecolors='#0d1117', zorder=3)
a.set_xlim(x.min() - 1.2, x.max() + 3); a.set_ylim(y.min() - .5, y.max() + 1.1); a.set_aspect(1 / np.cos(np.radians(y.mean()))); a.axis('off'); f.canvas.draw(); put = []
for i in np.argsort(-N, kind='stable'):                                    # the volcano with the most eruptions gets its label first; the others move until they fit
    v = V[i]
    if N[i]:
        for dx, dy, ha in ((10, -3, 'left'), (-10, -3, 'right'), (10, 11, 'left'), (10, -17, 'left'), (-10, 11, 'right'), (-10, -17, 'right'), (0, 16, 'center'), (0, -26, 'center'), (10, 25, 'left'), (10, -31, 'left')):
            t = a.annotate(f"{v['name']}: {n[v['id']]}, last {last[v['id']]}", (x[i], y[i]), xytext=(dx, dy), textcoords='offset points', ha=ha, color='#e6edf3', fontsize=9, zorder=4); b = t.get_window_extent().expanded(1.02, 1.05)
            if not any(b.overlaps(q) for q in put): put.append(b); break
            t.remove()
a.set_title(f'Volcanoes, {cc}: eruptions on our list and the year of the latest (grey: none on the list yet)', color='#e6edf3', fontsize=13)
f.text(.5, .02, json.load(open(d + '/source.json'))['attribution'] if os.path.exists(d + '/source.json') else '', ha='center', fontsize=9, color='#9aa7b4'); f.savefig(d + '/map.png', dpi=110, facecolor='#0d1117', bbox_inches='tight')
