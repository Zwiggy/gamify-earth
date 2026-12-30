"""Fetch the satellite lightning for plan.md from NOAA's open buckets. Keeps only time, place and size of each good flash. Resumable.
usage: python3 sky/fetch.py OUT_FOLDER     needs h5py, numpy, astronomy-engine"""
import datetime as D, io, os, re, sys, time, urllib.request, collections
from concurrent.futures import ThreadPoolExecutor
import h5py, numpy as np, astronomy as A
from sky import look
O = sys.argv[1]; os.makedirs(O, exist_ok=True); Z = D.timezone.utc; got = [0, 0]
U = lambda t: t.replace(tzinfo=Z).timestamp(); dt = lambda s: D.datetime.fromtimestamp(s, Z)
SOLAR = '2019-07-02 2020-12-14 2021-06-10 2023-10-14 2024-04-08 2024-10-02 2026-08-12'.split()
LUNAR = '2019-01-21 2021-05-26 2022-05-16 2022-11-08 2025-03-14 2026-03-03'.split()


def web(u):
    for k in range(6):
        try:
            b = urllib.request.urlopen(u, timeout=60).read(); got[1] += len(b); return b
        except Exception:
            if k == 5: raise
            time.sleep(3 * 2 ** k)


def hour(sat, h):
    """Start second -> name of the files of one hour."""
    x = web(f'https://noaa-goes{sat}.s3.amazonaws.com/?list-type=2&prefix=GLM-L2-LCFA/{h:%Y/%j/%H}/').decode(); out = {}
    for k in re.findall(r'<Key>([^<]+\.nc)</Key>', x):
        m = re.search(r'_s(\d{4})(\d{3})(\d\d)(\d\d)(\d\d)', k); out[U(D.datetime(int(m[1]), 1, 1)) + (int(m[2]) - 1) * 86400 + int(m[3]) * 3600 + int(m[4]) * 60 + int(m[5])] = k
    return out


def one(sat, s, k):
    h = h5py.File(io.BytesIO(web(f'https://noaa-goes{sat}.s3.amazonaws.com/{k}'))); g = h['flash_quality_flag'][:] == 0; got[0] += 1
    a = h['flash_time_offset_of_first_event'][:].astype('u2') * .00038147560553625226 - 5
    return np.c_[np.full(g.sum(), s), a[g], h['flash_lat'][:][g], h['flash_lon'][:][g], (h['flash_area'][:].astype('u2') * .1526019)[g]]


def job(name, want):
    """want: the moments to sample. Writes flashes [file start, offset s, lat, lon, km2] and the starts of the files really found."""
    p = f'{O}/{name}.npz'
    if os.path.exists(p): return
    sat = 19 if max(want) > U(D.datetime(2025, 4, 1)) else 16; H = collections.defaultdict(list)
    for w in want: H[int(w // 3600)].append(w)
    L = {}
    for h in X.map(lambda h: hour(sat, dt(h * 3600)), sorted(H)): L.update(h)
    ks = np.array(sorted(L)) if L else np.array([]); pick = sorted({float(ks[np.argmin(abs(ks - w))]) for w in want if len(ks) and abs(ks - w).min() <= 40}); R = list(X.map(lambda s: one(sat, s, L[s]), pick))
    np.savez_compressed(p, f=np.concatenate(R) if R else np.zeros((0, 5)), start=np.array(pick), wanted=len(want)); print(time.strftime('%H:%M:%S'), name, len(pick), 'of', len(want), 'files', sum(map(len, R)), 'flashes |', round(got[1] / 1e6), 'MB', flush=True)


la, lo = [v.ravel() for v in np.meshgrid(np.arange(-52, 53, 2.), np.arange(-130, -20, 2.))]
X = ThreadPoolExecutor(4)
for d in SOLAR:
    t0 = U(D.datetime.fromisoformat(d)); m = [t for t in np.arange(t0 + 6 * 3600, t0 + 30 * 3600, 120.) if (look(t, la, lo)[2] >= .5).any()]; m += [m[-1] + 120 * i for i in range(1, 31)]
    print(d, 'half shadow in view', dt(m[0]).strftime('%H:%M'), 'to', dt(m[-31]).strftime('%H:%M'), len(m), flush=True)
    for k in sorted(range(-5, 6), key=abs): job(f'solar-{d}-{k:+d}', [t + k * 86400 for t in m])
for d in LUNAR:
    y, mo, da = map(int, d.split('-')); e = A.SearchLunarEclipse(A.Time.Make(y, mo, da, 0, 0, 0).AddDays(-2)); c, w = U(e.peak.Utc()), e.sd_partial * 60; print(d, e.kind, dt(c), round(w / 60), 'min each side', flush=True)
    for k in sorted(range(-5, 6), key=abs): job(f'lunar-{d}-{k:+d}', [t + k * 86400 for t in np.arange(c - w, c + w, 360.)])
g = np.random.default_rng(2024)
for i in range(0, 366, 3):
    t = U(D.datetime(2024, 1, 1)) + i * 86400; job(f'year-{dt(t):%Y-%m-%d}', [t + h * 3600 + int(g.integers(0, 180)) * 20 for h in range(24)])
print('done', got[0], 'files', round(got[1] / 1e6), 'MB')
