"""Laos: do towns, a reservoir and the Mekong lowland get a different amount of lightning from the land around them? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see check.py), used only to run the Mekong test in a second network
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can.
Towns: the cells whose centre is within 25 km of the town centre, against the land cells 50 to 150 km away.
Waters: the cells whose centre is on the water, against the land cells within 100 km. Nam Ngum is narrow, so it is also
tested with the cells at least a quarter covered by it.
The Mekong lowland: between 14 N and 17.5 N the border with Thailand runs north to south, mostly along the Mekong, with Thailand
to the west. There the cells in Laos whose centre is within 30 km of Thailand are compared with the land cells in Laos, Vietnam
or Cambodia 60 to 150 km from Thailand, in the same rows of cells (same latitude) and east of the strip. The Thai bank is done the
same way: cells in Thailand within 30 km of Laos, against the same land to the east. Then strokes per km2 are shown by distance
from Thailand in steps of 30 km, to see whether the lowland is a step or part of a steady slope. All of it is run in WGLC too.
"Times the land around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. How much a place with no town differs
from the land around it is shown by the control: the same town test on 1,000 random places in Laos. For each row the control
then says how many random places are as far from 1 on the same side. Land means cells whose centre is inside Laos, Thailand,
Vietnam, Cambodia, China or Myanmar and not on a lake: the land around a border town lies partly in the next country."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = 98.0, 12.25, 109.5, 24.25   # wider than fetch.py's box, so that the land 150 km around every place in Laos is read
RNG = np.random.default_rng(1)
TOWNS = [('Vientiane', 17.97, 102.61), ('Luang Prabang', 19.89, 102.13), ('Savannakhet', 16.56, 104.75), ('Pakse', 15.12, 105.80)]
WATERS = ['Nam Ngum Reservoir']

S, W, days, n = read(sys.argv[1], box=BOX)
yr = np.array([d.year for d in days])
G = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)     # strokes per year and cell
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]


def inside(rings):
    m = np.zeros(len(PTS), bool)
    for r in rings:
        m |= Path(r).contains_points(PTS)
    return m.reshape(X.shape)


la = inside(BORDERS['LA']['rings'])
th = inside(BORDERS['TH']['rings'])
land = np.zeros(X.shape, bool)
for c in ('LA', 'TH', 'VN', 'KH', 'CN', 'MM'):
    land |= inside(BORDERS[c]['rings'])
shape, water = {}, np.zeros(X.shape, bool)
for f in json.load(open(sys.argv[2]))['features']:
    geo = f['geometry']
    polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
    if any(W[0] < p[0][0][0] < W[-1] and S[0] < p[0][0][1] < S[-1] for p in polys):
        m = inside([p[0] for p in polys])
        water |= m
        (w, s), (e, n_) = np.vstack([p[0] for p in polys]).min(0), np.vstack([p[0] for p in polys]).max(0)
        key = f['properties'].get('name') or f'Unnamed lake, {s:.1f}-{n_:.1f} N {w:.1f}-{e:.1f} E'
        shape[key] = shape.get(key, np.zeros(X.shape, bool)) | m
land &= ~water


def near(y, x, km):
    return np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km


def within(mask, km):
    out = np.zeros(mask.shape, bool)
    for y, x in zip(Y[mask], X[mask]):
        out |= near(y, x, km)
    return out


RES = []


def test(name, a, b, g=G, keep=True):
    if not a.any():
        print(f'| {name} | 0 | - | - | - | - | - | - |')
        return a, b
    A, B = g[:, a].sum(1), g[:, b].sum(1)
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    yrs = (A / ka) / (B / kb)
    if keep:
        RES.append((name, (A.sum() / ka) / (B.sum() / kb)))
    print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:.2f} | {b.sum()} | {B.sum() / kb / 7:.2f} | {(A.sum() / ka) / (B.sum() / kb):.2f} | {lo:.2f}-{hi:.2f} | {int((yrs > 1).sum())} of 7 |', flush=True)
    return a, b


HEAD = '| Place | Cells | Strokes per km2 a year | Land cells around | Strokes per km2 a year | Times the land around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
print(HEAD)
ca, cb = np.zeros(X.shape, bool), np.zeros(X.shape, bool)
for name, y, x in TOWNS:
    a, b = test(name, near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land)
    ca |= a
    cb |= b
test('All four towns together', ca, cb & ~ca)
for name in WATERS:
    L = shape[name]
    print(f'({name}: {int(L.sum())} cells have their centre on it)')
    test(name, L, within(L, 100) & land)
    # A narrow water can miss every cell centre. Then take the cells at least a quarter covered by it, measured on 10 x 10
    # points in each cell, against the land cells within 100 km that are not on it.
    poly = [Path(p[0]) for f in json.load(open(sys.argv[2]))['features'] if f['properties'].get('name') == name
            for p in ([f['geometry']['coordinates']] if f['geometry']['type'] == 'Polygon' else f['geometry']['coordinates'])]
    cover = np.zeros(X.shape)
    for dy in (np.arange(10) + .5) / 40 - .125:
        for dx in (np.arange(10) + .5) / 40 - .125:
            q = np.c_[X.ravel() + dx, Y.ravel() + dy]
            cover += sum(p.contains_points(q) for p in poly).reshape(X.shape) > 0
    Q = cover / 100 >= .25
    print(f'({name}: {int(Q.sum())} cells are at least a quarter on it; the most covered is {cover.max():.0f} % water)')
    test(name + ', cells at least a quarter water', Q, within(Q, 100) & land & ~Q)

# The Mekong lowland. Distance of each cell centre from the border between Laos and Thailand, taken as the points of Thailand's
# outline that lie within 2 km of Laos's outline, filled in every 1 km or so.
def outline(rings):
    out = []
    for r in rings:
        r = np.array(r, float)
        for (x1, y1), (x2, y2) in zip(r[:-1], r[1:]):
            k = max(1, int(np.hypot(x2 - x1, y2 - y1) / .01))
            out.append(np.c_[np.linspace(x1, x2, k, endpoint=False), np.linspace(y1, y2, k, endpoint=False)])
    return np.vstack(out)


def km(a, b):
    """Distance in km from each point in a to the nearest point in b (both lon, lat)."""
    d = np.full(len(a), np.inf)
    for k in range(0, len(b), 2000):
        q = b[k:k + 2000]
        d = np.minimum(d, np.hypot((a[:, None, 1] - q[None, :, 1]) * 111.19,
                                   (a[:, None, 0] - q[None, :, 0]) * 111.19 * np.cos(np.radians(a[:, None, 1]))).min(1))
    return d


oth, ola = outline(BORDERS['TH']['rings']), outline(BORDERS['LA']['rings'])
border = oth[km(oth, ola) < 2]
D = km(PTS, border).reshape(X.shape)                      # km from the Laos-Thailand border
rows = (Y > 14) & (Y < 17.5)
strip = la & (D <= 30) & rows
tbank = th & (D <= 30) & rows
west = np.full(X.shape, np.inf)                           # in each row, the west edge of the Lao strip
for i in range(X.shape[0]):
    if strip[i].any():
        west[i] = X[i][strip[i]].min()
east = (land & ~th) & (D >= 60) & (D <= 150) & rows & (X > west)
east_la = east & la
print(f'\nThe Mekong lowland, rows between 14 N and 17.5 N ({int(rows[:, 0].sum())} rows of cells). FLASHMAP:')
print(HEAD)
test('Lao bank: Laos within 30 km of Thailand, against land 60-150 km east', strip, east, keep=False)
test('The same, land to the east in Laos only', strip, east_la, keep=False)
test('Thai bank: Thailand within 30 km of Laos, against the same land to the east', tbank, east, keep=False)

lat, lon, months, w, _ = wglc.read(sys.argv[3], box=BOX)
first = months[0][0]
WG = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(1, 3, 5))[2019 - first:2026 - first]   # year, lat, lon
print('\nThe same in WGLC (WWLLN network), on the same cells and years:')
print(HEAD)
test('Lao bank: Laos within 30 km of Thailand, against land 60-150 km east', strip, east, WG, keep=False)
test('The same, land to the east in Laos only', strip, east_la, WG, keep=False)
test('Thai bank: Thailand within 30 km of Laos, against the same land to the east', tbank, east, WG, keep=False)

print('\nStrokes per km2 a year by distance from the border, rows 14-17.5 N, in Laos (and Vietnam or Cambodia beyond it) and in Thailand:')
print('| Side | Distance from the border, km | Cells | FLASHMAP | WGLC | WGLC share |\n|---|---|---|---|---|---|')
for side, m0 in (('Thailand', th & rows), ('Laos and beyond', (land & ~th) & rows & (X >= west))):
    for d0 in range(0, 210, 30):
        m = m0 & (D >= d0) & (D < d0 + 30)
        if m.any():
            print(f'| {side} | {d0}-{d0 + 30} | {int(m.sum())} | {G[:, m].sum() / 7 / KM2[m].sum():.2f} | {WG[:, m].sum() / 7 / KM2[m].sum():.2f} | {WG[:, m].sum() / G[:, m].sum():.3f} |')

# Control: the same town test on 1,000 random places inside Laos. It shows how much a place differs from the land around
# it when there is no town: the ranges above only cover the difference between years, not this.
# The places are points drawn evenly over the country, not cell centres.
rings = [Path(p) for p in BORDERS['LA']['rings']]
r = []
while len(r) < 1000:
    x, y = RNG.uniform(100.0, 107.75), RNG.uniform(13.75, 22.75)
    if not any(p.contains_point((x, y)) for p in rings):
        continue
    a, b = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
    if a.any():
        r.append((G[:, a].sum() / KM2[a].sum()) / (G[:, b].sum() / KM2[b].sum()))
r = np.array(r)
print('\ncontrol, 1,000 random places: percentiles 2.5, 5, 25, 50, 75, 95, 97.5 of "times the land around":', np.round(np.percentile(r, [2.5, 5, 25, 50, 75, 95, 97.5]), 2))
for name, v in RES:
    if v >= 1:
        print(f'{name} ({v:.2f}): random places at or above: {int((r >= v).sum())} of 1000')
    else:
        print(f'{name} ({v:.2f}): random places at or below: {int((r <= v).sum())} of 1000')
