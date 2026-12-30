"""Austria: does high ground get more hours with lightning than low ground? By season and by time of day.
usage: python3 test.py [FLASHMAP_FILE]      Needs pandas, pyarrow, numpy, matplotlib, Pillow (and netCDF4 for the second network).
The highest quarter of the 163 squares whose middle is in Austria against the lowest quarter. Chance: the country's outline takes its
heights from 1,000 places 100 to 500 km away, where at least 90 % is land, and the same sum is done with Austria's own lightning.
Range: the 33 years resampled 1,000 times. Heights: open terrain tiles on AWS, zoom 7, 54 small pictures kept in $ALDIS."""
import math, os, sys, urllib.request
import numpy as np
from matplotlib.path import Path
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, HERE + '/../../tools']
from common import BORDERS
from fetch import AGENT, CACHE, read
S, N, W, E = 41., 54., 2., 25.                                                # the area heights are taken from


def heights():
    Z = 7; f = lambda a: int((1 - math.asinh(math.tan(math.radians(a))) / math.pi) / 2 * 2 ** Z)
    x0, x1, y0, y1 = int((W + 180) / 360 * 2 ** Z), int((E + 180) / 360 * 2 ** Z), f(N), f(S)
    os.makedirs(CACHE + '/tiles', exist_ok=True)

    def tile(x, y):
        p = f'{CACHE}/tiles/{Z}-{x}-{y}.png'
        if not os.path.exists(p):
            b = urllib.request.urlopen(urllib.request.Request(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{x}/{y}.png', headers={'User-Agent': AGENT}), timeout=60).read()
            open(p, 'wb').write(b)
        a = np.asarray(Image.open(p).convert('RGB')).astype(float)
        return a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
    A = np.vstack([np.hstack([tile(x, y) for x in range(x0, x1 + 1)]) for y in range(y0, y1 + 1)])
    lon = (x0 + (np.arange(A.shape[1]) + .5) / 256) / 2 ** Z * 360 - 180
    lat = np.degrees(np.arctan(np.sinh(math.pi * (1 - 2 * (y0 + (np.arange(A.shape[0]) + .5) / 256) / 2 ** Z))))
    ny, nx = int((N - S) * 4), int((E - W) * 4)                               # squares with middles on whole quarters, like the lightning
    i, j = np.floor((lat - S + .125) * 4).astype(int), np.floor((lon - W + .125) * 4).astype(int)
    a, b = (i >= 0) & (i < ny), (j >= 0) & (j < nx)
    k = (i[a][:, None] * nx + j[b][None]).ravel(); B = A[a][:, b].ravel(); n = np.bincount(k, minlength=ny * nx)
    return tuple((np.bincount(k, v, ny * nx) / np.maximum(n, 1)).reshape(ny, nx) for v in (np.maximum(B, 0), (B > 0).astype(float)))


H, L = heights()
d = read()
c = d.drop_duplicates(['latitude', 'longitude'])[['latitude', 'longitude']].to_numpy()
m = np.zeros(len(c), bool)
for r in BORDERS['AT']['rings']:
    m |= Path(r).contains_points(c[:, ::-1])
c = c[m]; c = c[np.lexsort((c[:, 1], c[:, 0]))]
no = {tuple(q): k for k, q in enumerate(c)}
d = d[[tuple(q) in no for q in d[['latitude', 'longitude']].to_numpy()]]
sq = np.array([no[tuple(q)] for q in d[['latitude', 'longitude']].to_numpy()])
yr, mo, hr = d.time.dt.year.to_numpy() - 1992, d.time.dt.month.to_numpy(), (d.time.dt.hour.to_numpy() + 1) % 24       # local solar time, about
area = np.cos(np.radians(c[:, 0]))
i, j = ((c[:, 0] - S) * 4).round().astype(int), ((c[:, 1] - W) * 4).round().astype(int)
h = H[i, j]
print('squares', len(c), 'heights', h.min().round(), np.median(h).round(), h.max().round(), 'low under %.0f m, high over %.0f m' % tuple(np.percentile(h, [25, 75])))
rng = np.random.default_rng(1)
SH = []
for a, b in rng.integers(-24, 25, (60000, 2)):
    u, v = i + a, j + b
    if 100 <= math.hypot(a * 27.8, b * 27.8 * math.cos(math.radians(47.5))) <= 500 and u.min() >= 0 and v.min() >= 0 and u.max() < H.shape[0] and v.max() < H.shape[1] and (L[u, v] > .5).mean() >= .9:
        SH.append((a, b))
SH = sorted(set(SH)); print('places tried', len(SH))
pick = rng.integers(0, 33, (1000, 33))


def ratio(h, t):
    lo, hi = np.percentile(h, [25, 75]); U, D = h >= hi, h <= lo
    return (t[..., U].sum(-1) / area[U].sum()) / (t[..., D].sum(-1) / area[D].sum())


def show(name, use):
    T = np.zeros((33, len(c))); np.add.at(T, (yr[use], sq[use]), 1); t = T.sum(0)
    r = ratio(h, t); b = ratio(h, T[pick].sum(1)); s = np.array([ratio(H[i + a, j + q], t) for a, q in SH])
    far = (s >= r).mean() if r >= 1 else (s <= r).mean()
    with np.errstate(divide='ignore', invalid='ignore'):
        up = (ratio(h, T) > 1).sum()
    print(f'| {name} | {use.sum():,} | {r:.2f} | {np.percentile(b, 2.5):.2f}-{np.percentile(b, 97.5):.2f} | {up} of 33 | {np.median(s):.2f} ({np.percentile(s, 2.5):.2f}-{np.percentile(s, 97.5):.2f}) | {100 * far:.1f} % |')


show('All hours', yr >= 0)
show('June to August', (mo >= 6) & (mo <= 8)); show('April, May', (mo == 4) | (mo == 5)); show('September, October', (mo == 9) | (mo == 10)); show('November to March', (mo >= 11) | (mo <= 3))
for a, b in ((9, 12), (12, 15), (15, 18), (18, 21), (21, 24), (0, 9)):
    show(f'May to September, {a:02}-{b:02} by the sun', (mo >= 5) & (mo <= 9) & (hr >= a) & (hr < b))
T = np.zeros((24, len(c))); s_ = (mo >= 5) & (mo <= 9); np.add.at(T, (hr[s_], sq[s_]), 1); q = np.percentile(h, [25, 75])
print('busiest hour by the sun: high', T[:, h >= q[1]].sum(1).argmax(), 'low', T[:, h <= q[0]].sum(1).argmax())
if len(sys.argv) > 1:
    sys.path.insert(0, HERE + '/../NL/world'); del sys.modules['fetch']
    import fetch as world
    s, w, days, n = world.read(sys.argv[1], box=(9., 46., 17.75, 49.5)); mm = np.array([k.month for k in days])
    for nm, k in (('all months', mm > 0), ('June to August', (mm >= 6) & (mm <= 8))):
        F = n[k].sum(0); t = np.array([F[np.ix_(np.abs(s + .125 - a) < .13, np.abs(w + .125 - b) < .13)].mean() for a, b in c])
        sh = np.array([ratio(H[i + a, j + b], t) for a, b in SH]); r = ratio(h, t)
        print(f'second network, FLASHMAP strokes 2019-2025, {nm}: {r:.2f}, by chance {np.median(sh):.2f} ({np.percentile(sh, 2.5):.2f}-{np.percentile(sh, 97.5):.2f})')
