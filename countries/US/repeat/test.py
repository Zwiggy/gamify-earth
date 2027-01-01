"""Does lightning strike the same spot again? Plan: plan.md. Needs numpy, scipy, pandas, shapely, pyshp.
usage: python3 countries/US/repeat/test.py FOLDER OUT.json [COPIES]
FOLDER: all.pkl (strikes: t, lat, lon, ka, a = long half-axis of the error ellipse in km, net), geo/ (FAA DAILY_DOF_CSV.ZIP as dof.zip; Census TIGER 2024 county.zip and w*.zip)"""
import glob, io, json, sys, zipfile
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, scipy.fft as F
from scipy.ndimage import distance_transform_edt as away
from scipy.spatial import cKDTree
LAT, LON, KM = 28.55, -80.65, 30.7; MY = 111.2e3 / 3600; MX = MY * np.cos(np.radians(LAT))  # metres in one arc second
HY, HX = int(KM * 1e3 / MY) + 1, int(KM * 1e3 / MX) + 1; NY, NX = 2 * HY + 1, 2 * HX + 1; Y0, X0 = round(LAT * 3600) - HY, round(LON * 3600) - HX; R0 = 30e3  # the circle; the grid reaches 700 m further, so that strikes can be moved in from outside
SY, SX = (F.next_fast_len(n + 40, real=True) for n in (NY, NX))
ly, lx = np.fft.fftfreq(SY, 1 / SY)[:, None] * MY, np.arange(SX) * MX; lx = np.where(np.arange(SX) > SX // 2, np.arange(SX) - SX, np.arange(SX))[None] * MX; LAG = np.hypot(ly, lx); NEAR, RING = LAG <= 100, (LAG >= 300) & (LAG <= 600)


def auto(g): f = F.rfft2(g, (SY, SX)); return F.irfft2(f * f.conj(), (SY, SX))
def cross(g, h): return F.irfft2(F.rfft2(g, (SY, SX)) * F.rfft2(h, (SY, SX)).conj(), (SY, SX))
def grid(y, x): return np.bincount(y * NX + x, minlength=NY * NX).reshape(NY, NX).astype(float)


def same(y, x, d):
    """Pairs on the same day, both ways round and each strike with itself: within 100 m, and 300 to 600 m"""
    t = cKDTree(np.c_[y * MY, x * MX, d * 1e4]); c = t.count_neighbors(t, [100, 299.999, 600]); return c[0], c[2] - c[1]


def ratio(y, x, d, A):
    a = auto(grid(y, x)); s = same(y, x, d); n, r = a[NEAR].sum() - s[0], a[RING].sum() - s[1]; return n / A[0] / (r / A[1]), n / 2, r / 2


def moved(y, x, d, M, g):
    """Every day's pattern moved 300 to 600 m in its own direction, then cut to the ground M"""
    D = int(d.max()) + 1; r, a = np.sqrt(g.uniform(300 ** 2, 600 ** 2, D)), g.uniform(0, 2 * np.pi, D); y, x = y + np.rint(r * np.sin(a) / MY).astype(int)[d], x + np.rint(r * np.cos(a) / MX).astype(int)[d]
    k = (y >= 0) & (y < NY) & (x >= 0) & (x < NX); k[k] = M[y[k], x[k]]; return y[k], x[k], d[k]


def thin(y, x, tall, g):
    """Strikes to make the copies from: towers stand out, so strikes within 150 m of an obstacle are thinned to the density 300 to 600 m from it"""
    from scipy.ndimage import gaussian_filter
    n = grid(y, x); f = F.rfft2(n, (SY, SX)); D = []
    for m in (LAG <= 150, RING): D.append(F.irfft2(f * F.rfft2(m.astype(float)), (SY, SX))[:NY, :NX] / m.sum())
    k = tall[y, x] <= 150; w = np.where(k, np.minimum(1, D[1][y, x] / np.maximum(D[0][y, x], 1e-9)), 1); return g.random(len(y)) < w


def job(q):
    seed, n, y, x, d, M, A = q; g = np.random.default_rng(seed); return [ratio(*moved(y, x, d, M, g), A)[0] for _ in range(n)]


def made(q):
    seed, y, x, d, M, A = q; g = np.random.default_rng(seed); k = M[y, x]; c = np.array([ratio(*moved(y, x, d, M, g), A)[0] for _ in range(25)]); return (ratio(y[k], x[k], d[k], A)[0] - c.mean()) / c.std(ddof=1)


def ground(G):
    import shapefile, shapely
    from shapely.geometry import shape
    gy, gx = np.mgrid[0:NY, 0:NX]; lat, lon = (gy + Y0) / 3600, (gx + X0) / 3600; box = shapely.box(lon.min(), lat.min(), lon.max(), lat.max())
    def fill(files, keep=lambda r: True):
        m = np.zeros((NY, NX), bool)
        for f in files:
            z = zipfile.ZipFile(f); n = [q for q in z.namelist() if q.endswith('.shp')][0][:-4]; r = shapefile.Reader(shp=io.BytesIO(z.read(n + '.shp')), dbf=io.BytesIO(z.read(n + '.dbf')), shx=io.BytesIO(z.read(n + '.shx')))
            for q in r.iterShapeRecords():
                p = shape(q.shape.__geo_interface__)
                if not p.intersects(box): continue
                b = p.bounds; i0, i1 = np.clip([int(b[1] * 3600 - Y0) - 1, int(b[3] * 3600 - Y0) + 2], 0, NY); j0, j1 = np.clip([int(b[0] * 3600 - X0) - 1, int(b[2] * 3600 - X0) + 2], 0, NX)
                if i1 > i0 and j1 > j0: m[i0:i1, j0:j1] |= shapely.contains_xy(p, lon[i0:i1, j0:j1], lat[i0:i1, j0:j1])
        return m
    dry = fill([G + 'county.zip']) & ~fill(sorted(glob.glob(G + 'w*.zip'))); far = away(~dry, (MY, MX))
    o = pd.read_csv(zipfile.ZipFile(G + 'dof.zip').open([n for n in zipfile.ZipFile(G + 'dof.zip').namelist() if n.upper().endswith('.CSV')][0]), dtype=str, encoding='latin1', index_col=False); o['y'], o['x'] = np.rint(o.LATDEC.astype(float) * 3600).astype(int) - Y0, np.rint(o.LONDEC.astype(float) * 3600).astype(int) - X0
    o = o[(o.y >= 0) & (o.y < NY) & (o.x >= 0) & (o.x < NX)]; o['m'] = o.AGL.astype(float) * .3048
    def dist(q): m = np.ones((NY, NX), bool); m[q.y, q.x] = False; return away(m, (MY, MX))
    circle = np.hypot((gy - HY) * MY, (gx - HX) * MX) <= R0; near = dist(o); return dict(land=circle & dry & (near > 500), sea=circle & (far > 1000) & (gx + X0 > LON * 3600) & ~dry, tall=circle & (dist(o[o.m >= 100]) <= 500)), near, o


if __name__ == '__main__':
    P, out = sys.argv[1].rstrip('/') + '/', sys.argv[2]; N = int(sys.argv[3]) if len(sys.argv) > 3 else 1000
    d = pd.read_pickle(P + 'all.pkl'); G, near, o = ground(P + 'geo/'); print({k: round(float(m.sum()) * MX * MY / 1e6, 1) for k, m in G.items()}, 'km2;', len(o), 'obstacles,', int((o.m >= 100).sum()), 'of 100 m or more')
    d = d.drop_duplicates(['t', 'lat', 'lon', 'ka']); d['y'], d['x'] = np.rint(d.lat * 3600).astype(int) - Y0, np.rint(d.lon * 3600).astype(int) - X0; d = d[(d.y >= 0) & (d.y < NY) & (d.x >= 0) & (d.x < NX) & (d.a <= .2)]; d['d'] = (d.t.dt.normalize() - pd.Timestamp('2010-01-01')).dt.days
    sets = dict(merlin=d[d.net == 'Merli'], cglss=d[(d.net == 'CGLSS') & (d.a > 0)]); R = {}
    A = {k: [float(a[NEAR].sum()), float(a[RING].sum())] for k, a in ((k, auto(m.astype(float))) for k, m in G.items())}
    with ProcessPoolExecutor(6) as X:
        for name, s in sets.items():
            W = s[['y', 'x', 'd']].values.astype(int); W = W[thin(W[:, 0], W[:, 1], near, np.random.default_rng(5))]; W[:, 2] -= W[:, 2].min(); print(name, len(s), 'strikes,', len(W), 'to make copies from', flush=True)
            for k, M in G.items():
                q = s[M[s.y.values, s.x.values]]; y, x, dd = (q[c].values.astype(int) for c in ('y', 'x', 'd')); t, n, r = ratio(y, x, dd, A[k])
                c = sum(X.map(job, [(1000 + i, N // 20, *W.T, M, A[k]) for i in range(20)]), []); c = np.array(c)
                R[f'{name}-{k}'] = dict(strikes=len(q), days=int(q.d.nunique()), pairs=int(round(n)), ratio=round(t, 4), copies_middle=round(float(np.median(c)), 4), copies_95=[round(float(v), 4) for v in np.percentile(c, [2.5, 97.5])], chance=round(float((1 + (c >= t).sum()) / (1 + len(c))), 5)); print(f'{name}-{k}', R[f'{name}-{k}'], flush=True)
        # made-up data: one copy stands in for the truth, and is judged against copies of itself
        W = sets['merlin'][['y', 'x', 'd']].values.astype(int); W = W[thin(W[:, 0], W[:, 1], near, np.random.default_rng(5))]; W[:, 2] -= W[:, 2].min(); J = []; g = np.random.default_rng(9); everywhere = np.ones_like(G['land'])
        for i in range(40): J.append((i, *moved(*W.T, everywhere, g), G['land'], A['land']))
        z = np.array(list(X.map(made, J))); R['made-up data'] = dict(tries=len(z), said_yes=int((z > 1.645).sum()), middle=round(float(np.median(z)), 2), spread=round(float(z.std()), 2)); print(R['made-up data'], flush=True)
    json.dump(R, open(out, 'w'), indent=1)
