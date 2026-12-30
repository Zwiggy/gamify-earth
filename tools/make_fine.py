"""Make the sharp map of a country that has single strikes: docs/fine/CC.png and countries/CC/fine.json. Needs numpy, matplotlib.
usage: python3 tools/make_fine.py CC KM "Period, as people read it" YEARS MONTHS strokes.csv [more.csv ...]
The files are .csv or .csv.gz with the columns in AGENTS.md. MONTHS is 1-12 for all, or 5-9 for May to September: use the same as grid.csv.
--box W,S,E,N keeps to a part of the country, and --where Alaska names that part on the site. --why "text" is for error_km values that are our own estimate: it says where they come from.
KM is the size of the squares, 1 to 3. Only strikes marked ground whose stated position error is at most KM are counted: a worse one
would light the wrong square. fine.json says how many were left out. How many are left out changes from place to place (in southern
Lithuania there is a round patch 30 km wide where hardly any position is good to 1 km), and on the raw count such places look dark
although lightning is as common there. So each square is divided by the share kept within about 10 km of it. Where under a third is kept,
no sharp squares are drawn: the site shows the ordinary 0.1 degree squares there (listed in fine.json under cells_left_coarse). If the network states no error at all, every ground strike is
counted and fine.json says so: do that only where quality.md shows the positions are good.
Rules: at least 3 counted strikes per square on average, or take bigger squares; and whole years or whole seasons only.
Squares are KM wide in the middle of the country, a little wider towards the equator and narrower towards the pole; the colour is
strikes per km2, so that does not change it. Run tools/build_board.py afterwards; the site then shows the sharp map when you zoom in."""
import csv, gzip, json, math, os, sys
import numpy as np
from matplotlib.path import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.image
from common import BORDERS, ROOT, folder
# the site's own five colours, dark to bright
STOPS = np.array([[36, 14, 60], [110, 30, 96], [190, 60, 70], [238, 130, 45], [252, 222, 120]], float)


def inside(cc, lat, lon):
    m = np.zeros(len(lat), bool)
    for r in BORDERS[cc]['rings']:
        r = np.array(r)
        q = np.where((lon >= r[:, 0].min()) & (lon <= r[:, 0].max()) & (lat >= r[:, 1].min()) & (lat <= r[:, 1].max()) & ~m)[0]
        m[q] = Path(r).contains_points(np.c_[lon[q], lat[q]])
    return m


def strikes(files, m1, m2):
    out = []
    for p in files:
        with (gzip.open if p.endswith('.gz') else open)(p, 'rt') as f:
            head = next(csv.reader(f))
            if head[:1] == ['lat']:                                        # the older Finnish files: lat, lon, ..., cloud, error
                a = np.loadtxt(f, delimiter=',', ndmin=2)
                mo = a[:, 2].astype('datetime64[s]').astype('datetime64[M]').astype(int) % 12 + 1
                out.append(a[(a[:, 5] == 0) & (mo >= m1) & (mo <= m2)][:, [0, 1, 6]])
            else:
                k = [head.index(c) for c in ('lat', 'lon', 'error_km', 'kind', 'time_utc')]
                out.append(np.array([(r[k[0]], r[k[1]], r[k[2]] or 'nan') for r in csv.reader(f)
                                     if r[k[3]] == 'ground' and m1 <= int(r[k[4]][5:7]) <= m2], float).reshape(-1, 3))
    return np.vstack(out)


def blur(a, s):
    """Gaussian blur with standard deviation s, in squares."""
    k = np.exp(-.5 * (np.arange(-int(3 * s), int(3 * s) + 1) / s) ** 2)
    k /= k.sum()
    for ax in (0, 1):
        a = np.apply_along_axis(lambda v: np.convolve(v, k, 'full')[len(k) // 2:len(k) // 2 + len(v)], ax, a)
    return a


def main(cc, km, period, years, months, files, box=None, why=None, where=None):
    a = strikes(files, *map(int, months.split('-')))
    if box:
        a = a[(a[:, 1] >= box[0]) & (a[:, 1] < box[2]) & (a[:, 0] >= box[1]) & (a[:, 0] < box[3])]
    a = a[inside(cc, a[:, 0], a[:, 1])]
    stated = np.isfinite(a[:, 2]).any()
    use = a[a[:, 2] <= km] if stated else a
    R = np.array([box[:2], box[2:]]) if box else np.vstack([np.array(r) for r in BORDERS[cc]['rings']])
    # squares line up with whole tenths of a degree north-south, so the site can lay them over the 0.1 degree map
    n = max(1, round(.1 * 111.19 / km))                                    # rows in 0.1 degree
    y0, y1 = math.floor(R[:, 1].min() * 10) / 10, math.ceil(R[:, 1].max() * 10) / 10
    x0, x1 = math.floor(R[:, 0].min() * 10) / 10, math.ceil(R[:, 0].max() * 10) / 10
    ny = round((y1 - y0) * 10) * n
    nx = math.ceil((x1 - x0) * 111.19 * math.cos(math.radians((y0 + y1) / 2)) / km)
    edges = [np.linspace(y0, y1, ny + 1), np.linspace(x0, x1, nx + 1)]
    H, A = (np.histogram2d(q[:, 0], q[:, 1], edges)[0] for q in (use, a))
    few = .02                                                              # with next to no strikes around, lean on the country's own share
    share = (blur(H, 5 / km) + few * H.sum() / A.sum()) / (blur(A, 5 / km) + few)     # the share kept, within about 10 km
    lat = np.linspace(y0, y1, ny + 1)[:-1] + (y1 - y0) / ny / 2
    area = (y1 - y0) / ny * (x1 - x0) / nx * 111.19 ** 2 * np.cos(np.radians(lat))[:, None]
    X, Y = np.meshgrid(np.linspace(x0, x1, nx + 1)[:-1] + (x1 - x0) / nx / 2, lat)
    land = inside(cc, Y.ravel(), X.ravel()).reshape(X.shape)
    # 0.1 degree cells where too few positions are good enough
    cy, cx = np.floor((Y - y0) * 10 + 1e-9).astype(int), np.floor((X - x0) * 10 + 1e-9).astype(int)
    coarse = []
    for i, j in sorted(set(zip(cy[land], cx[land]))):
        m = (cy == i) & (cx == j)
        if np.median(share[m & land]) < 1 / 3:
            coarse.append([round(x0 * 10) + int(j), round(y0 * 10) + int(i)])
            H[m] = 0
    D = H / area / years / np.maximum(share, 1 / 3)
    v = np.log(D[H > 0])
    lo, hi = np.percentile(v, 2), np.percentile(v, 99.5)
    t = np.clip((np.log(np.maximum(D, 1e-9)) - lo) / (hi - lo), 0, 1)
    t = (t * 99).round() / 99 * 4                                          # the site's own 100 steps
    i = np.minimum(t.astype(int), 3)
    rgb = STOPS[i] + (STOPS[i + 1] - STOPS[i]) * (t - i)[..., None]
    img = np.zeros(H.shape + (4,), np.uint8)
    img[..., :3] = rgb.round()
    img[..., 3] = np.where(H > 0, 255, 0)
    img[H == 0] = 0
    os.makedirs(ROOT + '/docs/fine', exist_ok=True)
    matplotlib.image.imsave(f'{ROOT}/docs/fine/{cc}.png', img[::-1])       # north on top
    e = a[:, 2][np.isfinite(a[:, 2])]
    d = dict(country=cc, **({'where': where} if where else {}), square_km=km, period=period, years=years, strikes_counted=len(use), strikes_left_out=len(a) - len(use),
             left_out_because=why if why else f'stated position error over {km:g} km' if stated else 'nothing left out: the network states no position error',
             middle_error_km=round(float(np.median(e)), 2) if stated and not why else None,
             strikes_per_square=round(float(len(use) / land.sum()), 1), empty_squares_percent=round(100 * float((H[land] == 0).mean()), 1),
             cells_left_coarse=coarse,
             box=[round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1)], pixels=[nx, ny])
    t = json.dumps({**d, 'cells_left_coarse': 0}, indent=1, ensure_ascii=False)
    open(folder(cc) + '/fine.json', 'w').write(t.replace('"cells_left_coarse": 0', '"cells_left_coarse": ' + json.dumps(coarse)))
    print({**d, 'cells_left_coarse': len(coarse)}, os.path.getsize(f'{ROOT}/docs/fine/{cc}.png'))


if __name__ == '__main__':
    if len(sys.argv) < 7:
        sys.exit(__doc__)
    v, opt = sys.argv, {}
    for k in ('box', 'why', 'where'):
        if '--' + k in v:
            i = v.index('--' + k); opt[k] = v[i + 1]; del v[i:i + 2]
    if 'box' in opt:
        opt['box'] = [float(q) for q in opt['box'].split(',')]
    main(sys.argv[1], float(sys.argv[2]), sys.argv[3], float(sys.argv[4]), sys.argv[5], sys.argv[6:], **opt)
