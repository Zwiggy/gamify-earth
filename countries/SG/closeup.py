"""Singapore: a closer picture than the shared 0.1 degree map, which gives the country three cells. Needs numpy and matplotlib.
usage: python3 closeup.py strokes.csv [more.csv ...]      (what fetch.py writes) -> closeup.png
Ground strokes on cells of 0.02 degrees (about 2.2 km), over the whole rectangle the service covers."""
import csv, datetime as D, os, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS

la, lo, days = [], [], set()
for p in sys.argv[1:]:
    for r in csv.DictReader(open(p)):
        days.add(r['time_utc'][:10])
        if r['kind'] == 'ground':
            la.append(float(r['lat'])); lo.append(float(r['lon']))
ye, xe = np.arange(0.95, 1.6501, 0.02), np.arange(103.25, 104.5001, 0.02)
h = np.histogram2d(la, lo, [ye, xe])[0]
km2 = (0.02 * 111.19) ** 2 * np.cos(np.radians(1.3))
span = (D.date.fromisoformat(max(days)) - D.date.fromisoformat(min(days))).days + 1   # days from the first event to the last
d = h / km2 / (span / 365.25)
print('ground strokes', len(la), '| days from first to last event', span, '| cells', d.size, '| empty', int((h == 0).sum()), '| per km2 a year: median', round(float(np.median(d)), 1), 'highest', round(float(d.max()), 1))
fig, ax = plt.subplots(figsize=(11, 6.6), facecolor='#0d1117')
m = ax.pcolormesh(xe, ye, np.where(d > 0, d, np.nan), cmap='inferno', norm=LogNorm(max(1, np.percentile(d, 5)), d.max()))
for r in BORDERS['SG']['rings']:
    ax.plot(*np.array(r).T, color='white', lw=1.2)
ax.set_aspect(1 / np.cos(np.radians(1.3))); ax.set_facecolor('#0d1117'); ax.tick_params(colors='white')
ax.set_title('Singapore and the rectangle its lightning service covers: ground strokes, 2.2 km cells', color='white')
c = fig.colorbar(m, ax=ax, shrink=.8); c.set_label('Strokes to ground per km² per year', color='white'); c.ax.tick_params(colors='white')
fig.text(.5, .02, 'Data: NEA Lightning Observation, data.gov.sg, Singapore Open Data Licence 1.0. White line: the project\'s outline of Singapore.', color='#9aa4af', ha='center', fontsize=8)
fig.savefig(HERE + '/closeup.png', dpi=110, facecolor=fig.get_facecolor())
