"""Democratic Republic of the Congo: do the great lakes get more lightning than the land around them? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FILE lakes.geojson
  FILE           the WGLC file that fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
The data is a count per month and cell of about 9 km, so masts cannot be tested. Water can.
Method: add up the strokes on the 0.1 degree cells whose centre is on a lake, per km2. Do the same for the land cells whose
centre is within 100 km of that lake. The ratio is "times the land around". The range (95 %) comes from resampling the 16
years 2,000 times. A lake is taken whole, and so is the land around it, also the parts in neighbouring countries."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fetch import read
from grid import inside, regrid
RNG = np.random.default_rng(1)
LAKES = ['Lake Tanganyika', 'Lake Albert', 'Lac Moeru', 'Lake Kivu', 'Lake Edward', 'Lac Mai-Ndombe', 'Lac Tumba', 'Lac Upemba']

lat, lon, months, n, _ = read(sys.argv[1])
years = sorted({y for y, m in months})
g, S, W = regrid(lat, lon, n[0])
G = np.zeros((len(years), len(S), len(W)))        # strokes per year on the 0.1 degree grid
for k, (y, m) in enumerate(months):
    G[years.index(y)] += regrid(lat, lon, n[k])[0]
X, Y = np.meshgrid(W + .05, S + .05)
KM2 = 111.19 ** 2 * .01 * np.cos(np.radians(Y))    # area of each cell
shape, water = {}, np.zeros(X.shape, bool)
for f in json.load(open(sys.argv[2]))['features']:
    geo = f['geometry']
    polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
    if any(11 < p[0][0][0] < 33 and -15 < p[0][0][1] < 7 for p in polys):
        m = inside(S, W, [p[0] for p in polys])
        water |= m
        shape[f['properties'].get('name')] = m


def within(mask, km):
    """Cells whose centre is within km of the centre of a cell in mask."""
    out = np.zeros(mask.shape, bool)
    for y, x in zip(Y[mask], X[mask]):
        out |= np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km
    return out


def test(name, a, b):
    """Strokes per km2 in cells a against cells b."""
    A, B = G[:, a].sum(1), G[:, b].sum(1)                                              # per year
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(len(years), np.full(len(years), 1 / len(years)), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    print(f'| {name} | {a.sum()} | {A.sum() / ka / len(years):.2f} | {b.sum()} | {B.sum() / kb / len(years):.2f} | {(A.sum() / ka) / (B.sum() / kb):.2f} | {lo:.2f}-{hi:.2f} |', flush=True)


print('| Water | Cells | Strokes per km2 a year | Land cells | Strokes per km2 a year | Times the land around | Range |\n|---|---|---|---|---|---|---|')
for name in LAKES:
    test(name, shape[name], within(shape[name], 100) & ~water)
T = shape['Lake Tanganyika']
test('Lake Tanganyika, north of 6 S', T & (Y > -6), within(T & (Y > -6), 100) & ~water)
test('Lake Tanganyika, south of 6 S', T & (Y <= -6), within(T & (Y <= -6), 100) & ~water)
test('Land within 15 km of Lake Tanganyika, against land 50 to 100 km away', within(T, 15) & ~water, within(T, 100) & ~within(T, 50) & ~water)
west = within(T, 100) & ~water & (X < np.where(T, X, np.nan).min(axis=1, initial=99, where=T)[:, None])
east = within(T, 100) & ~water & (X > np.where(T, X, np.nan).max(axis=1, initial=-99, where=T)[:, None])
test('Land west of Lake Tanganyika (Congo side), against land east of it', west, east)
