"""Venezuela: does lightning prefer Lake Maracaibo? And is that because it is water? Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE lakes.geojson
  FILE           the WGLC file that fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
The data is a count per month and cell of about 9 km, so masts cannot be tested. Water can.
Method: add up the strokes on the 0.1 degree cells of a water body, per km2. Do the same for the land cells whose centre is
within a stated distance of that water. The ratio is "times the land around". The range (95 %) comes from resampling the
16 years 2,000 times. The lake is defined as in grid.py; the Guri reservoir is Natural Earth's outline."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fetch import read
from grid import keep, regrid
RNG = np.random.default_rng(1)

lat, lon, months, n, _ = read(sys.argv[1])
years = sorted({y for y, m in months})
G = []                                             # year, month of year, lat, lon on the 0.1 degree grid
for k in range(len(months)):
    g, S, W = regrid(lat, lon, n[k])
    G.append(g)
G = np.array(G).reshape(len(years), 12, len(S), len(W))
land, lake = keep(S, W)
X, Y = np.meshgrid(W + .05, S + .05)
KM2 = 111.19 ** 2 * .01 * np.cos(np.radians(Y))    # area of each cell


def within(mask, km):
    """Cells whose centre is within km of the centre of a cell in mask."""
    out = np.zeros(mask.shape, bool)
    for y, x in zip(Y[mask], X[mask]):
        out |= np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km
    return out


def test(name, a, b, sel=slice(None)):
    """Strokes per km2 in cells a against cells b. sel picks months of the year."""
    A, B = G[:, sel][..., a].sum(axis=(1, 2)), G[:, sel][..., b].sum(axis=(1, 2))      # per year
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(len(years), np.full(len(years), 1 / len(years)), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    print(f'| {name} | {a.sum()} | {A.sum() / ka / len(years):.1f} | {b.sum()} | {B.sum() / kb / len(years):.1f} | {(A.sum() / ka) / (B.sum() / kb):.2f} | {lo:.2f}-{hi:.2f} |')


guri = np.zeros(land.shape, bool)
for f in json.load(open(sys.argv[2]))['features']:
    if f['properties'].get('name') == 'Embalse de Guri':
        guri = Path(f['geometry']['coordinates'][0]).contains_points(np.c_[X.ravel(), Y.ravel()]).reshape(X.shape)
water = lake | guri
print('| Water | Cells | Strokes per km2 a year | Land cells | Strokes per km2 a year | Times the land around | Range |\n|---|---|---|---|---|---|---|')
ring = within(lake, 100) & land & ~water
test('Lake Maracaibo, against land within 100 km', lake, ring)
south, north = lake & (Y < 9.8), lake & (Y >= 9.8)
test('The south of the lake (south of 9.8 N), against the same land', south, ring)
test('The north of the lake, against the same land', north, ring)
for label, sel in (('January to March', slice(0, 3)), ('April to June', slice(3, 6)), ('July to September', slice(6, 9)), ('October to December', slice(9, 12))):
    test(f'Lake Maracaibo, {label}', lake, ring, sel)
shore = within(lake, 15) & land
far = within(lake, 100) & ~within(lake, 50) & land & ~water
test('Land within 15 km of the lake, against land 50 to 100 km away', shore, far)
test('Guri reservoir, against land within 50 km', guri, within(guri, 50) & land & ~water)
test('Guri reservoir, against land within 100 km', guri, within(guri, 100) & land & ~water)
t = G.sum(axis=(0, 1)) / KM2 / len(years)
k = np.unravel_index(np.where(land | lake, t, 0).argmax(), t.shape)
print(f'busiest cell: {S[k[0]]:.1f} N, {-W[k[1]]:.1f} W, {t[k]:.1f} strokes per km2 a year, on the lake: {bool(lake[k])}')
print('share of all strokes in the grid that fall on the lake:', round(float(G[..., lake].sum() / G[..., land | lake].sum()), 3), '| lake share of the area:', round(float(KM2[lake].sum() / KM2[land | lake].sum()), 4))
