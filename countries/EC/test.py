"""Ecuador: do the coast, the Galapagos Islands, or the big cities get a different amount of lightning from what is around them?
Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see wglc.py). Every test is run on it too, with the same controls.
The data is a count per day and cell of about 28 km (at Ecuador's latitudes 28 km both ways), so masts cannot be tested.
Things 30 km wide or more can.
Coast: mainland land cells whose centre is within 50 km of a sea cell's centre, against the land cells 50 to 150 km from the
sea, and against all land in Ecuador further in. North and south of 2 S are also taken apart, as in check.py.
Galapagos: the cells whose centre is on one of the islands, against the sea cells within 100 km of them. Sea cells that an
island's outline passes through are left out of the sea, as they hold some land.
Cities: the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away.
"Times the area around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only.
Controls decide the reading. Cities: the same test on 1,000 random places on Ecuador's mainland (points drawn evenly), on
1,000 random places in the coast strip for Guayaquil, and on 1,000 random places in the Andes (Sierra, the rough lines of
check.py) for Quito and Cuenca. Galapagos: made-up islands, the islands' own shape of cells moved by whole cells to 1,000
random places at sea where all its cells are at least 50 km from land, tested the same way; and for single islands, a patch
of sea (the sea cells within 25 km of a random place at least 50 km from land) against the sea within 100 km, as for Papua
New Guinea. The coast is one strip along the whole country, so it has no random copies: the check for it is the second network.
Land means cells whose centre is inside Ecuador, Colombia or Peru. Sea cells are never land."""
import os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = -95.0, -8.0, -72.0, 4.0   # wider than fetch.py's box: the land 150 km around Ecuador, and open sea around the Galapagos
RNG = np.random.default_rng(1)
np.set_printoptions(suppress=True)
CITIES = [('Quito', -0.22, -78.51, 'andes'), ('Guayaquil', -2.19, -79.89, 'coast'), ('Cuenca', -2.90, -79.00, 'andes')]

S, W, days, n = read(sys.argv[1], box=BOX)
yr = np.array([d.year for d in days])
GF = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)     # strokes per year and cell
del n
lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
GW = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(1, 3, 5))[2019 - months[0][0]:2026 - months[0][0]]
del w
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]


def inside(rings, pts=PTS):
    m = np.zeros(len(pts), bool)
    for r in rings:
        m |= Path(r).contains_points(pts)
    return m.reshape(-1)


def grid(m):
    return m.reshape(X.shape)


def touched(rings):
    """Cells of this 0.25 degree grid that a ring's line passes through (steps of 0.005 degrees along each edge)."""
    m = np.zeros(X.shape, bool)
    for r in rings:
        p = np.array(r, float)
        for (x1, y1), (x2, y2) in zip(p, np.roll(p, -1, 0)):
            t = np.linspace(0, 1, int(max(abs(x2 - x1), abs(y2 - y1)) / .005) + 2)
            i = np.floor((y1 + t * (y2 - y1) - S[0]) * 4).astype(int)
            j = np.floor((x1 + t * (x2 - x1) - W[0]) * 4).astype(int)
            ok = (i >= 0) & (i < len(S)) & (j >= 0) & (j < len(W))
            m[i[ok], j[ok]] = True
    return m


land = np.zeros(X.shape, bool)
for c in ('EC', 'CO', 'PE'):
    land |= grid(inside(BORDERS[c]['rings']))
gal_rings = [r for r in BORDERS['EC']['rings'] if np.mean(np.array(r)[:, 0]) < -85]
main_rings = [r for r in BORDERS['EC']['rings'] if np.mean(np.array(r)[:, 0]) >= -85]
gal = grid(inside(gal_rings))
ec = grid(inside(BORDERS['EC']['rings']))
mainland = ec & ~gal
sea = ~land & ~touched(gal_rings)        # sea cells holding a piece of an island's outline are not sea for the tests


def near(y, x, km):
    return np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km


def within(mask, km):
    out = np.zeros(mask.shape, bool)
    for y, x in zip(Y[mask], X[mask]):
        out |= near(y, x, km)
    return out


def ratio(g, a, b):
    return (g[:, a].sum() / KM2[a].sum()) / (g[:, b].sum() / KM2[b].sum())


def test(name, a, b, g):
    A, B = g[:, a].sum(1), g[:, b].sum(1)
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    yrs = (A / ka) / (B / kb)
    t = (A.sum() / ka) / (B.sum() / kb)
    print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:.3f} | {b.sum()} | {B.sum() / kb / 7:.3f} | {t:.3f} | {lo:.3f}-{hi:.3f} | {int((yrs > 1).sum())} of 7 |', flush=True)
    return t


# The coast (mainland only: the Galapagos are land, so the sea around them does not make their neighbours "coast").
sea_main = ~land & (X > -85)
from_sea = within(sea_main, 50)
coast = from_sea & mainland
slope = within(sea_main, 150) & ~from_sea & mainland
deep = mainland & ~from_sea
whole = np.ones(X.shape, bool)
for dx in (-.125, .125):
    for dy in (-.125, .125):
        lc = np.zeros(len(PTS), bool)
        for c in ('EC', 'CO', 'PE'):
            lc |= inside(BORDERS[c]['rings'], np.c_[X.ravel() + dx, Y.ravel() + dy])
        whole &= grid(lc)
north = Y > -2
COASTS = [('Coast (land within 50 km of the sea) against land 50-150 km from the sea', coast, slope),
          ('Coast against all land in Ecuador further in', coast, deep),
          ('Coast north of 2 S against land 50-150 km from the sea north of 2 S', coast & north, slope & north),
          ('Coast south of 2 S against land 50-150 km from the sea south of 2 S', coast & ~north, slope & ~north),
          ('Coast, cells wholly on land, against land 50-150 km from the sea', coast & whole, slope)]

# The Galapagos: all together, and the biggest island (Isabela, the ring with the most points) alone.
isabela = grid(inside([max(gal_rings, key=len)]))
gal_sea = within(gal, 100) & sea
ISLES = [('Galapagos, all islands, against sea within 100 km', gal, gal_sea),
         ('Isabela against sea within 100 km', isabela, within(isabela, 100) & sea),
         ('The other islands against sea within 100 km', gal & ~isabela, within(gal & ~isabela, 100) & sea)]

city = {name: (near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land) for name, y, x, _ in CITIES}
ca = np.any([a for a, b in city.values()], 0)
cb = np.any([b for a, b in city.values()], 0) & ~ca

# Random places for the controls, the same for both networks.
west = np.where(Y > -2, -79.2, -79.2 - .5 * np.clip((-2 - Y) / 1.5, 0, 1))
east = np.where(Y > .5, -77.6, -77.6 - 1.3 * (.5 - Y) / 5)
andes = mainland & (X >= west) & (X <= east)


def points(where, k=1000):
    out = []
    while len(out) < k:
        y, x = RNG.uniform(S[0], S[-1] + .25), RNG.uniform(W[0], W[-1] + .25)
        if where[int((y - S[0]) * 4), int((x - W[0]) * 4)] and inside(main_rings, np.array([[x, y]]))[0]:
            if (near(y, x, 25) & land).any():
                out.append((y, x))
    return out


rng_pts, coast_pts, andes_pts = points(mainland), points(coast), points(andes)
open_sea = sea & ~within(land, 50)
ii, jj = np.nonzero(gal)
ci, cj = int(round(ii.mean())), int(round(jj.mean()))
moved = []
cand = np.argwhere(open_sea)
while len(moved) < 1000:
    i0, j0 = cand[RNG.integers(len(cand))]
    i, j = ii - ci + i0, jj - cj + j0
    if i.min() < 0 or j.min() < 0 or i.max() >= X.shape[0] or j.max() >= X.shape[1]:
        continue
    a = np.zeros(X.shape, bool)
    a[i, j] = True
    if open_sea[a].all():
        moved.append(a)
patches = []
while len(patches) < 1000:
    y, x = RNG.uniform(S[0], S[-1] + .25), RNG.uniform(W[0], W[-1] + .25)
    if open_sea[int((y - S[0]) * 4), int((x - W[0]) * 4)]:
        a = near(y, x, 25) & sea
        if a.any():
            patches.append(a)
print('cells: mainland', int(mainland.sum()), '| Galapagos', int(gal.sum()), '| Isabela', int(isabela.sum()), '| sea in the box', int(sea.sum()),
      '| open sea (50 km or more from land)', int(open_sea.sum()), '| coast strip', int(coast.sum()), '| Andes', int(andes.sum()))


def side(c, v):
    return int((c >= v).sum()) if v >= 1 else int((c <= v).sum())


HEAD = '| Place | Cells | Strokes per km2 a year | Cells around | Strokes per km2 a year | Times the area around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
for label, g in (('FLASHMAP', GF), ('WGLC', GW)):
    print(f'\n{label}\n{HEAD}')
    got = {}
    for name, a, b in COASTS + ISLES:
        got[name] = test(name, a, b, g)
    for name, _, _, _ in CITIES:
        got[name] = test(name, *city[name], g)
    got['All three cities together'] = test('All three cities together', ca, cb, g)
    print(f'{label} sea in the box, 50 km or more from land: {g[:, open_sea].sum() / KM2[open_sea].sum() / 7:.3f} per km2 a year | all land cells in the box: {g[:, land].sum() / KM2[land].sum() / 7:.3f}')
    r = np.array([ratio(g, near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land) for y, x in rng_pts])
    rc = np.array([ratio(g, near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land) for y, x in coast_pts])
    ra = np.array([ratio(g, near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land) for y, x in andes_pts])
    mi = np.array([ratio(g, a, within(a, 100) & sea & ~a) for a in moved])
    pa = np.array([ratio(g, a, within(a, 100) & sea & ~a) for a in patches])
    for lab, c in (('city control, 1,000 random places on the mainland', r), ('city control, 1,000 random places in the coast strip', rc),
                   ('city control, 1,000 random places in the Andes', ra), (f'made-up islands, the Galapagos shape ({int(gal.sum())} cells) moved to 1,000 places at sea', mi),
                   ('made-up islands, 1,000 patches of sea within 25 km of a point', pa)):
        print(f'{label} {lab}: percentiles 2.5, 5, 50, 95, 97.5:', np.round(np.percentile(c, [2.5, 5, 50, 95, 97.5]), 3), '| lowest', round(float(c.min()), 3), '| highest', round(float(c.max()), 3))
    for name, v in got.items():
        words = 'at or above' if v >= 1 else 'at or below'
        if name.startswith('Galapagos'):
            print(f'{label} {name} ({v:.3f}): moved shapes {words}: {side(mi, v)} of 1000 | patches {words}: {side(pa, v)} of 1000')
        elif name.startswith(('Isabela', 'The other')):
            print(f'{label} {name} ({v:.3f}): patches {words}: {side(pa, v)} of 1000')
        elif name in city or name.startswith('All'):
            kind = dict((c[0], c[3]) for c in CITIES).get(name)
            extra = {'coast': f' | in the coast strip: {side(rc, v)} of 1000', 'andes': f' | in the Andes: {side(ra, v)} of 1000'}.get(kind, '')
            print(f'{label} {name} ({v:.3f}): random places on the mainland {words}: {side(r, v)} of 1000{extra}')
