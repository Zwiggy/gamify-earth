"""Guatemala: does the Pacific slope get more lightning than the highlands and Peten? Do Lake Izabal, the place of Lake Atitlan
and the biggest cities get a different amount from the land around them? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see wglc.py); everything is run in it too, as a second opinion
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can.
Land is a cell whose centre is inside the project's border of Guatemala, Mexico, Belize, El Salvador or Honduras and not on a
lake. Sea is every other cell that is not on a lake. Sea cells are never land.
Pacific sea: sea cells south of 16.3 N, leaving out the corner east of 89.5 W and north of 15 N (the Gulf of Honduras, which
is Caribbean). The line is drawn by hand, as straight lines; test.py prints the Pacific cells nearest to the Caribbean so it
can be seen that it does not cut through the wrong sea.
Bands: Guatemalan land cells by the distance of their centre from the nearest Pacific sea cell's centre.
Set before looking: the Pacific side (Guatemalan land within 50 km of the Pacific) against the land 50 to 150 km away.
Set AFTER looking at the bands, which show the brightest land 50 to 100 km from the sea and the darkest 100 to 150 km: the
Pacific slope (land within 100 km of the Pacific) against the land 100 to 200 km away (the highlands and the Verapaces), and
against Peten (land 250 km or more from the Pacific, which is the lowland north of about 16 N).
Lake Izabal (in Natural Earth) is about 730 km2, less than one cell, and no cell centre falls on it. So the lake cells are
those whose area is at least a quarter lake (counted on 20 by 20 points in each cell), against the land cells within 100 km.
These cells are mostly land, so the test is weak.
Cities, and the place of Lake Atitlan (not in Natural Earth's lakes, so it cannot be tested as a water): the land cells whose
centre is within 25 km of the centre, against the land cells 50 to 150 km away.
"Times the area around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. The controls decide the reading:
  for the cities and Atitlan, the city test on 1,000 random places in Guatemala (points drawn evenly over the country);
  for Lake Izabal, its own outline moved to 1,000 random places in Guatemala, with the same lake rule and test;
  for the Pacific bands, made-up Pacific coasts: the Pacific sea cells moved together by whole cells, every move of at least
  100 km that leaves both sets with cells, and the same band test measured from the moved sea (only Guatemalan land not under
  the moved sea counts). A second, weaker control: 1,000 round patches of Guatemalan land as large as the strip, centred on
  random places in Guatemala, each against the same comparison cells outside the patch."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = -94.0, 12.0, -86.5, 19.5   # wider than fetch.py's box, so that the land 150 km around every place in Guatemala is read
RNG = np.random.default_rng(1)
CITIES = [('Guatemala City', 14.63, -90.51), ('Quetzaltenango', 14.84, -91.52), ('Escuintla', 14.30, -90.79),
          ('Coban', 15.47, -90.37), ('Puerto Barrios', 15.73, -88.59), ('Flores', 16.93, -89.89)]
ATITLAN = 14.69, -91.20

S, W, days, n = read(sys.argv[1], box=BOX)
yr = np.array([d.year for d in days])
FL = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)     # strokes per year and cell
del n
lat, lon, months, w, _ = wglc.read(sys.argv[3], box=BOX)
assert abs(lat[0] - S[0] - 1 / 24) < 1e-6 and abs(lon[0] - W[0] - 1 / 24) < 1e-6   # three by three WGLC cells make one cell here
first = months[0][0]
WG = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(1, 3, 5))[2019 - first:2026 - first]
del w
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]


def inside(rings, pts=PTS):
    m = np.zeros(len(pts), bool)
    for r in rings:
        m |= Path(r).contains_points(pts)
    return m.reshape(X.shape) if pts is PTS else m


GTR = BORDERS['GT']['rings']
gt = inside(GTR)
land = gt.copy()
for c in ('MX', 'BZ', 'SV', 'HN'):
    land |= inside(BORDERS[c]['rings'])
water, izabal, izabal_ring = np.zeros(X.shape, bool), None, None
for f in json.load(open(sys.argv[2]))['features']:
    geo = f['geometry']
    polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
    if any(W[0] < p[0][0][0] < W[-1] + .25 and S[0] < p[0][0][1] < S[-1] + .25 for p in polys):
        m = inside([p[0] for p in polys])
        water |= m
        if f['properties'].get('name') == 'Lago de Izabal':
            izabal, izabal_ring = m, [np.array(p[0], float) for p in polys]
sea = ~land & ~water
land &= ~water
gt &= ~water
pacific = sea & (Y < 16.3) & ~((X > -89.5) & (Y > 15.0))


def near(y, x, km):
    return np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km


def within(mask, km):
    out = np.zeros(mask.shape, bool)
    for y, x in zip(Y[mask], X[mask]):
        out |= near(y, x, km)
    return out


def distance(sea_cells):
    d = np.full(X.shape, 1e9)
    for y, x in zip(Y[sea_cells], X[sea_cells]):
        d = np.minimum(d, np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))))
    return d


dist = distance(pacific)
print('Pacific sea cells:', int(pacific.sum()), '| the most northerly of them (centre):', sorted({(round(float(a), 3), round(float(b), 3)) for a, b in zip(Y[pacific], X[pacific])}, key=lambda t: -t[0])[:3],
      '| the Caribbean sea cell nearest to the Pacific, of those within 60 km of Guatemala, is this many km from it:', round(float(dist[sea & ~pacific & within(gt, 60)].min())))


def ratio(G, a, b):
    return (G[:, a].sum() / KM2[a].sum()) / (G[:, b].sum() / KM2[b].sum())


def test(name, a, b, G=FL):
    if not a.any():
        print(f'| {name} | 0 | - | - | - | - | - | - |')
        return None
    A, B = G[:, a].sum(1), G[:, b].sum(1)
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    yrs = (A / ka) / (B / kb)
    t = (A.sum() / ka) / (B.sum() / kb)
    print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:.2f} | {b.sum()} | {B.sum() / kb / 7:.2f} | {t:.2f} | {lo:.2f}-{hi:.2f} | {int((yrs > 1).sum())} of 7 |', flush=True)
    return t


# Bands by distance from the Pacific, in both networks.
print('\n| Distance from the Pacific | Cells | FLASHMAP per km2 a year | WGLC per km2 a year | WGLC share | FLASHMAP 2019, 2025 | WGLC 2019, 2025 |\n|---|---|---|---|---|---|---|')
for lo_, hi_ in ((0, 50), (50, 100), (100, 150), (150, 200), (200, 250), (250, 1e8)):
    m = gt & (dist > lo_) & (dist <= hi_) if lo_ else gt & (dist <= hi_)
    a = KM2[m].sum()
    print(f'| {lo_:.0f} to {hi_:.0f} km | {int(m.sum())} | {FL[:, m].sum() / 7 / a:.2f} | {WG[:, m].sum() / 7 / a:.2f} | {WG[:, m].sum() / FL[:, m].sum():.3f} | {FL[0, m].sum() / a:.2f}, {FL[6, m].sum() / a:.2f} | {WG[0, m].sum() / a:.2f}, {WG[6, m].sum() / a:.2f} |'.replace('to 100000000 km', 'km or more'))

whole = np.ones(X.shape, bool)
for dx in (-.125, .125):
    for dy in (-.125, .125):
        whole &= inside(GTR, np.c_[PTS[:, 0] + dx, PTS[:, 1] + dy]).reshape(X.shape)


def bands(d, ok):
    """The sets of the band tests, for distances d from a (real or made-up) Pacific; ok = Guatemalan land that counts."""
    return {'pac50': ok & (d <= 50), 'mid': ok & (d > 50) & (d <= 150), 'slope': ok & (d <= 100), 'high': ok & (d > 100) & (d <= 200), 'far': ok & (d >= 250)}


B0 = bands(dist, gt)
print('cells: Pacific side (50 km)', int(B0['pac50'].sum()), '(wholly on land', int((B0['pac50'] & whole).sum()), ') | land 50-150 km', int(B0['mid'].sum()),
      '| Pacific slope (100 km)', int(B0['slope'].sum()), '(wholly on land', int((B0['slope'] & whole).sum()), ') | land 100-200 km', int(B0['high'].sum()),
      '| Peten (250 km or more)', int(B0['far'].sum()), 'southern edge of its cell centres', round(float(Y[B0['far']].min()), 3), 'N | Guatemalan cells north of 16 N not in it:', int((gt & (Y >= 16) & ~B0['far']).sum()),
      '| its cells south of 16 N:', [(round(float(a), 3), round(float(b), 3)) for a, b in zip(Y[B0['far'] & (Y < 16)], X[B0['far'] & (Y < 16)])])
PAIRS = {'Pacific side (within 50 km) against the land 50-150 km away (set before looking)': ('pac50', 'mid'),
         'Pacific slope (within 100 km) against the land 100-200 km away (set after looking)': ('slope', 'high'),
         'Pacific slope (within 100 km) against Peten (250 km or more away)': ('slope', 'far'),
         'Peten against the land 100-200 km from the Pacific': ('far', 'high')}
SETS = {name: (B0[a], B0[b], 'band') for name, (a, b) in PAIRS.items()}
SETS['Pacific side, cells wholly on land, against the land 50-150 km away'] = B0['pac50'] & whole, B0['mid'], 'none'
SETS['Pacific slope, cells wholly on land, against the land 100-200 km away'] = B0['slope'] & whole, B0['high'], 'none'
ca, cb = np.zeros(X.shape, bool), np.zeros(X.shape, bool)
for name, y, x in CITIES:
    SETS[name] = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land, 'city'
    ca |= SETS[name][0]
    cb |= SETS[name][1]
SETS['All six cities together'] = ca, cb & ~ca, 'city'
SETS['The place of Lake Atitlan (not a water in Natural Earth)'] = near(*ATITLAN, 25) & land, near(*ATITLAN, 150) & ~near(*ATITLAN, 50) & land, 'city'
SUB = (np.arange(20) + .5) / 80 - .125                                         # 20 by 20 points inside a cell, from its centre


def lake_cells(rings):
    """Land cells whose area is at least a quarter inside the outline."""
    allp = np.vstack(rings)
    near_ = (X > allp[:, 0].min() - .3) & (X < allp[:, 0].max() + .3) & (Y > allp[:, 1].min() - .3) & (Y < allp[:, 1].max() + .3)
    out = np.zeros(X.shape, bool)
    for i, j in zip(*near_.nonzero()):
        px, py = np.meshgrid(X[i, j] + SUB, Y[i, j] + SUB)
        q = np.c_[px.ravel(), py.ravel()]
        out[i, j] = np.mean(np.any([Path(r).contains_points(q) for r in rings], 0)) >= .25
    return out & (land | water)


iz = lake_cells(izabal_ring)
SETS['Lake Izabal (cells at least a quarter lake)'] = iz, within(iz, 100) & land & ~iz, 'lake'
print('Lake Izabal cells (at least a quarter lake):', [(round(float(a), 3), round(float(b), 3)) for a, b in zip(Y[iz], X[iz])], '| cells with their centre on the lake:', int(izabal.sum()))

HEAD = '| Place | Cells | Strokes per km2 a year | Cells around | Strokes per km2 a year | Times the area around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
got = {}
for title, G in (('FLASHMAP, ground strokes 2019-2025', FL), ('WGLC (WWLLN network), strokes 2019-2025, same cells', WG)):
    print('\n' + title + '\n' + HEAD)
    for name, (a, b, kind) in SETS.items():
        got[name, title[:4]] = test(name, a, b, G)

# Controls. The ranges above only cover the difference between years, not how much any place differs from what is around it.
gtp = [Path(r) for r in GTR]


def control(make):
    """1,000 random places in Guatemala, each turned into (place cells, cells around) by make(y, x); places with no cell in
    either set are drawn again. Returns the "times the area around" of each place, in FLASHMAP and in WGLC."""
    out = []
    while len(out) < 1000:
        x, y = RNG.uniform(-92.25, -88.25), RNG.uniform(13.75, 17.75)
        if not any(p.contains_point((x, y)) for p in gtp):
            continue
        a, b = make(y, x)
        if a.any() and b.any():
            out.append((ratio(FL, a, b), ratio(WG, a, b)))
    return np.array(out).T


mid = np.vstack(izabal_ring).mean(0)


def moved_lake(y, x):
    a = lake_cells([r + [x - mid[0], y - mid[1]] for r in izabal_ring])
    return a, within(a, 100) & land & ~a


P = [2.5, 5, 25, 50, 75, 95, 97.5]
CTRL = {'city': control(lambda y, x: (near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land)),
        'lake': control(moved_lake)}
print('\ncity control, 1,000 random places in Guatemala: percentiles', P, 'FLASHMAP', np.round(np.percentile(CTRL['city'][0], P), 2), '| WGLC', np.round(np.percentile(CTRL['city'][1], P), 2))
print('lake control, the outline of Lake Izabal moved to 1,000 random places in Guatemala: FLASHMAP', np.round(np.percentile(CTRL['lake'][0], P), 2), '| WGLC', np.round(np.percentile(CTRL['lake'][1], P), 2))
# Band control 1: made-up Pacific coasts. The Pacific sea cells are moved together by (di, dj) whole cells; moves shorter than
# 100 km are left out, as they give nearly the real coast. Moves where a set has fewer than 5 cells are left out too.
ny, nx = X.shape
moved = {k: [] for k in PAIRS}
used = 0
for di in range(-ny + 1, ny):
    for dj in range(-nx + 1, nx):
        if np.hypot(di * 27.8, dj * 27.8 * np.cos(np.radians(15.5))) < 100:
            continue
        fake = np.zeros(X.shape, bool)
        fake[max(di, 0):ny + min(di, 0), max(dj, 0):nx + min(dj, 0)] = pacific[max(-di, 0):ny - max(di, 0), max(-dj, 0):nx - max(dj, 0)]
        if not fake.any():
            continue
        Bm = bands(distance(fake), gt & ~fake)
        if any(Bm[a].sum() < 5 or Bm[b].sum() < 5 for a, b in PAIRS.values()):
            continue
        used += 1
        for k, (a, b) in PAIRS.items():
            moved[k].append((ratio(FL, Bm[a], Bm[b]), ratio(WG, Bm[a], Bm[b])))
print('made-up Pacific coasts used:', used)
for k in PAIRS:
    c = np.array(moved[k]).T
    out = []
    for z, tag in enumerate(('FLAS', 'WGLC')):
        v = got[k, tag]
        out.append(f'{v:.2f}, made-up coasts as far on the same side: {int((c[z] >= v).sum()) if v >= 1 else int((c[z] <= v).sum())} of {c.shape[1]}, percentiles {P}: {np.round(np.percentile(c[z], P), 2)}')
    print(f'band control 1, {k}: FLASHMAP {out[0]} | WGLC {out[1]}')
# Band control 2 (weaker): round patches of Guatemalan land as large as the first set, against the second set outside the patch.
for k, (a, b) in PAIRS.items():
    if a == 'far':
        continue
    km = np.sqrt(KM2[B0[a]].sum() / np.pi)
    c = control(lambda y, x: (near(y, x, km) & gt, B0[b] & ~near(y, x, km)))
    out = []
    for z, tag in enumerate(('FLAS', 'WGLC')):
        v = got[k, tag]
        out.append(f'{v:.2f}, patches as far on the same side: {int((c[z] >= v).sum()) if v >= 1 else int((c[z] <= v).sum())} of 1000, percentiles 2.5, 50, 97.5: {np.round(np.percentile(c[z], [2.5, 50, 97.5]), 2)}')
    print(f'band control 2, {k}, round patches of radius {km:.0f} km: FLASHMAP {out[0]} | WGLC {out[1]}')
for name, (a, b, kind) in SETS.items():
    if kind not in ('city', 'lake') or got[name, 'FLAS'] is None:
        continue
    out = []
    for z, tag in enumerate(('FLAS', 'WGLC')):
        v, c = got[name, tag], CTRL[kind][z]
        out.append(f'{v:.2f}, control as far on the same side: {int((c >= v).sum()) if v >= 1 else int((c <= v).sum())} of 1000')
    print(f'{name} ({kind} control): FLASHMAP {out[0]} | WGLC {out[1]}')
