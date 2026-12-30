"""Italy: does lightning prefer the Alps and Apennines, the coast, Sicily and Sardinia, or lakes Garda, Como and Maggiore? Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the WGLC file that fetch.py keeps)
The data is a count per month and cell of about 9 km, so masts cannot be tested; the minimum
feature these cells can show is a mountain range, a coastline, a large island, a large lake
or a plain.
Questions, all picked before any figures were looked at, boxes and thresholds fixed in
advance from the map of the ranges, coast, islands, lakes and plain: the high ground
against the low land, with Italy's own bands (at least 1,500 m, then 1,000-1,500,
600-1,000 and 300-600 m, against the under-300 m land, pooled at least 1,000 m against
under 1,000 m); six named ranges at least 1,000 m, the Western Alps (Alpi Occidentali,
cells centred 43.9-46.0 N, 6.6-8.2 E), the Central Alps (Alpi Centrali, 46.0-47.1 N,
8.2-11.0 E), the Eastern Alps (Alpi Orientali, 46.0-47.1 N, 11.0-13.9 E), the Northern
Apennines (Appennino Settentrionale, 43.8-45.0 N, 8.5-11.6 E), the Central Apennines
(Appennino Centrale, 41.5-43.8 N, 12.4-14.6 E) and the Southern Apennines (Appennino
Meridionale, 39.4-41.5 N, 15.0-16.6 E), separately and pooled against the rest of the
country; the coast cells against the inland, and paired land against sea, as in Croatia,
Bosnia and Herzegovina, Albania, Montenegro, Slovenia and Australia; Sicily and Sardinia,
taken from their own rings in the repo border outline, separately and pooled against the
mainland ring's cells; the three big northern lakes against the rest of the country, as
the big lakes are tested in Switzerland, Slovenia, North Macedonia, Albania, Armenia and
Tanzania, their cells fixed in advance by rectangles following each lake, shore and water
cells together: Lake Garda (Lago di Garda, 45.45-46.0 N, 10.55-11.0 E), Lake Como (Lago
di Como, 45.8-46.25 N, 9.15-9.45 E) and Lake Maggiore (Lago Maggiore, 45.7-46.25 N,
8.45-8.85 E), separately and pooled; the Po plain (Pianura Padana, under 200 m,
44.6-46.0 N, 7.5-12.5 E) against the other under-300 m land; and the north of the
country (centres at or north of 44.0 N) against the south, all heights together and
within the high and low land separately. Coast cells are land cells with a sea cell
among their four neighbours, sea being cells inside no country outline in the repo
border file and connected to the edge of the box, fixed in advance, so a sliver between
simplified border rings inland does not make a coast. Land against sea is paired: each
coast cell is paired with the sea cell two cells away in the first of the eight compass
directions, in the fixed order north, north-east, east, south-east, south, south-west,
west, north-west, where that cell is sea, no sea cell used twice, and chance is swapping
the land and sea labels inside the pairs. The six range boxes do not overlap and the
three lake rectangles do not overlap; the lake rectangles touch the range boxes on the
map, but the lake cells are low and the range cells at least 1,000 m, so no cell is in
both groups.
Method: the 0.1 degree cells of the grid are grouped by their mean elevation
(elevation.csv, from the Copernicus DEM, see test.md; sampled points above sea level
count as land, so the lake surfaces count too and the sea surface is out), each band
shown separately. Each group is compared pooled and as a mean of yearly ratios, because
grouping can flip a result. The ranges (95 %) come from resampling whole years, and
separately whole months, 2,000 times: strokes arrive in storms, so single strokes are
not independent, and with monthly data the year and the month are the clusters that can
be resampled. That is the monthly-data adaptation of resampling whole storm days.
Chance: the pooled-range, pooled-lake, pooled-island, Po plain and coast outlines are
each moved to every other place they fit inside the country outline (range and maximum
reported separately); fake high grounds are same-size sets drawn from the cells under
1,000 m; fake pooled ranges, fake pooled lakes and fake pooled islands are same-size
sets matched band by band on the real group's elevation bands (1,000 m and over,
600-1,000, 300-600, under 300 m), the ranges and islands drawn from all the land (they
hold most of the highest cells, so a matched set cannot be drawn from outside them
alone) and the lakes from the non-lake land; fake plains are same-size sets drawn from
the under-300 m land outside the plain; fake coasts are same-size sets drawn from
inland cells under 500 m, the coast cells' own low band. Each fake is compared in the
same way as the real group.
Sensitivity: the main ratios are also shown for the two period halves 2010-2017 and
2018-2025, the high ratio north and south of 44.0 N and on the mainland, Sicily and
Sardinia separately, the pooled-range ratio north and south of 44.0 N, and the coast
ratio north and south of 44.0 N and on the mainland and the two big islands separately.
No two elevation bands overlap, so no stroke is counted twice within any grouping."""
import csv, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
from grid import keep, regrid
RNG = np.random.default_rng(1)
E = 1e-6

lat, lon, months, n, _ = read(sys.argv[1])
years = sorted({y for y, m in months})
G = np.array([regrid(lat, lon, n[k])[0] for k in range(len(months))])
_, S, W = regrid(lat, lon, n[0])
land = keep(S, W)
X, Y = np.meshgrid(W + .05, S + .05)
KM2 = 111.19 ** 2 * .01 * np.cos(np.radians(Y))

elev = np.full(land.shape, np.nan); share = np.zeros(land.shape)
for r in csv.DictReader(open(HERE + '/elevation.csv')):
    i = int(round((float(r['lat_south']) - S[0]) * 10)); j = int(round((float(r['lon_west']) - W[0]) * 10))
    elev[i, j] = float(r['mean_elev_m']); share[i, j] = float(r['land_share'])
assert np.isfinite(elev[land]).all(), 'elevation.csv must cover every centre-inside cell'
GY = G.reshape(len(years), 12, *land.shape)

# Sea, fixed before looking at any figures: cells whose centre is inside no country
# outline in the repo border file. On this box that is the Mediterranean and its seas.
any_land = np.zeros(len(X.ravel()), bool)
pts = np.c_[X.ravel(), Y.ravel()]
for b in BORDERS.values():
    for r in b['rings']:
        r = np.array(r)
        if r[:, 0].max() < W[0] or r[:, 0].min() > W[-1] + .1 or r[:, 1].max() < S[0] or r[:, 1].min() > S[-1] + .1:
            continue
        any_land |= Path(r).contains_points(pts)
sea = ~any_land.reshape(X.shape)
# Only the sea connected to the edge of the box counts: a cell inside no outline but
# ringed by land is a sliver between simplified border rings, not the Mediterranean.
reach = np.zeros(sea.shape, bool)
stack = [(i, j) for i in range(sea.shape[0]) for j in (0, sea.shape[1] - 1) if sea[i, j]]
stack += [(i, j) for j in range(sea.shape[1]) for i in (0, sea.shape[0] - 1) if sea[i, j]]
for i, j in stack:
    reach[i, j] = True
while stack:
    i, j = stack.pop()
    for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        a, b = i + di, j + dj
        if 0 <= a < sea.shape[0] and 0 <= b < sea.shape[1] and sea[a, b] and not reach[a, b]:
            reach[a, b] = True; stack.append((a, b))
print('cells inside no outline', int(sea.sum()), '| of those, sea connected to the box edge', int(reach.sum()))
sea = reach
near_sea = np.zeros(land.shape, bool)
near_sea[1:, :] |= sea[:-1, :]; near_sea[:-1, :] |= sea[1:, :]
near_sea[:, 1:] |= sea[:, :-1]; near_sea[:, :-1] |= sea[:, 1:]
coast = land & near_sea
inland = land & ~coast

# Islands from their own border rings, fixed in advance: the mainland is the largest
# ring, Sicily the ring lying wholly south of 38.4 N and east of 12 E, Sardinia the
# ring lying wholly between 38.8 and 41.4 N and west of 10 E. Small islands are
# neither mainland nor pooled-island cells; they stay in "the rest of the country".
ring_masks = []
for r in BORDERS['IT']['rings']:
    ring_masks.append(Path(r).contains_points(pts).reshape(X.shape) & land)
mainland = ring_masks[int(np.argmax([len(r) for r in BORDERS['IT']['rings']]))]
sicily = np.zeros(land.shape, bool); sardinia = np.zeros(land.shape, bool)
for r, m in zip(BORDERS['IT']['rings'], ring_masks):
    r = np.array(r)
    if r[:, 1].max() < 38.4 and r[:, 0].min() > 12.0:
        sicily |= m
    if 38.8 < r[:, 1].min() and r[:, 1].max() < 41.4 and r[:, 0].max() < 10.0 and len(r) > 20:
        sardinia |= m
islands = sicily | sardinia

# Groups fixed in advance; see the docstring. E keeps a centre that is meant to sit
# exactly on a box edge from falling outside it through binary rounding.
def box(la0, la1, lo0, lo1):
    return land & (Y >= la0 - E) & (Y <= la1 + E) & (X >= lo0 - E) & (X <= lo1 + E)

western = box(43.9, 46.0, 6.6, 8.2) & (elev >= 1000)
central_alps = box(46.0, 47.1, 8.2, 11.0) & (elev >= 1000)
eastern = box(46.0, 47.1, 11.0, 13.9) & (elev >= 1000)
n_apennines = box(43.8, 45.0, 8.5, 11.6) & (elev >= 1000)
c_apennines = box(41.5, 43.8, 12.4, 14.6) & (elev >= 1000)
s_apennines = box(39.4, 41.5, 15.0, 16.6) & (elev >= 1000)
ranges = western | central_alps | eastern | n_apennines | c_apennines | s_apennines
garda = box(45.45, 46.0, 10.55, 11.0)
como = box(45.8, 46.25, 9.15, 9.45)
maggiore = box(45.7, 46.25, 8.45, 8.85)
lakes = garda | como | maggiore
low = land & (elev < 300)
plain = box(44.6, 46.0, 7.5, 12.5) & (elev < 200)
north = land & (Y >= 44.0)
high = land & (elev >= 1000)
print('land cells', int(land.sum()), '| Western Alps cells', int(western.sum()),
      '| Central Alps cells', int(central_alps.sum()), '| Eastern Alps cells', int(eastern.sum()),
      '| Northern Apennines cells', int(n_apennines.sum()),
      '| Central Apennines cells', int(c_apennines.sum()),
      '| Southern Apennines cells', int(s_apennines.sum()),
      '| pooled range cells', int(ranges.sum()), '| coast cells', int(coast.sum()),
      '| Sicily cells', int(sicily.sum()), '| Sardinia cells', int(sardinia.sum()),
      '| pooled island cells', int(islands.sum()), '| mainland cells', int(mainland.sum()),
      '| Lake Garda cells', int(garda.sum()), '| Lake Como cells', int(como.sum()),
      '| Lake Maggiore cells', int(maggiore.sum()), '| pooled lake cells', int(lakes.sum()),
      '| Po plain cells', int(plain.sum()), '| north cells', int(north.sum()),
      '| high cells', int(high.sum()),
      '| mean elevation ranges/coast/islands/lakes/plain/north',
      [round(float(elev[m].mean())) for m in (ranges, coast, islands, lakes, plain, north)])


def ratio_range(a, b, sel=slice(None)):
    """Strokes per km2 in cells a against cells b, with year- and month-resampled ranges."""
    A = GY[:, sel][..., a].sum(axis=(1, 2)); B = GY[:, sel][..., b].sum(axis=(1, 2))
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(len(years), np.full(len(years), 1 / len(years)), 2000)
    r = (pick @ A / ka) / (pick @ B / kb); r = r[np.isfinite(r)]
    lo, hi = np.percentile(r, [2.5, 97.5])
    ks = [k for k, (y, m) in enumerate(months) if isinstance(sel, slice) or (m - 1) in sel]
    Am = G[ks][:, a].sum(1); Bm = G[ks][:, b].sum(1)
    pick = RNG.multinomial(len(ks), np.full(len(ks), 1 / len(ks)), 2000)
    r = (pick @ Am / ka) / (pick @ Bm / kb); r = r[np.isfinite(r)]
    mlo, mhi = np.percentile(r, [2.5, 97.5])
    return (A.sum() / ka / len(years), B.sum() / kb / len(years),
            (A.sum() / ka) / (B.sum() / kb), lo, hi, mlo, mhi)


def show(name, a, b, sel=slice(None)):
    da, db, r, lo, hi, mlo, mhi = ratio_range(a, b, sel)
    print(f'| {name} | {a.sum()} | {da:.2f} | {b.sum()} | {db:.2f} | {r:.2f} | {lo:.2f}-{hi:.2f} | {mlo:.2f}-{mhi:.2f} |')
    return r


SEASONS = (('June to August', [5, 6, 7]), ('September to November', [8, 9, 10]),
           ('December to February', [11, 0, 1]), ('March to May', [2, 3, 4]))
bands = [('At least 1,500 m', land & (elev >= 1500)),
         ('1,000 to 1,500 m', land & (elev >= 1000) & (elev < 1500)),
         ('600 to 1,000 m', land & (elev >= 600) & (elev < 1000)),
         ('300 to 600 m', land & (elev >= 300) & (elev < 600)),
         ('Under 300 m', low)]
print('| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |')
print('|---|---|---|---|---|---|---|---|')
for name, m in bands[:-1]:
    show(name, m, low)
show('**At least 1,000 m, pooled, against under 1,000 m**', high, land & ~high)
for label, sel in SEASONS:
    show(f'At least 1,000 m, {label}', high, land & ~high, sel)

for nm, m in (('Western Alps', western), ('Central Alps', central_alps), ('Eastern Alps', eastern),
              ('Northern Apennines', n_apennines), ('Central Apennines', c_apennines),
              ('Southern Apennines', s_apennines)):
    show(f'{nm} (at least 1,000 m in its box) against the under-300 m land', m, low)
show('**Named ranges pooled, against under 1,000 m**', ranges, land & (elev < 1000))
show('Named ranges pooled, against the rest of the country', ranges, land & ~ranges)
for label, sel in SEASONS:
    show(f'Named ranges pooled, {label}', ranges, land & ~ranges, sel)
show('Named ranges pooled against the Po plain', ranges, plain)

show('**Coast cells against the inland**', coast, inland)
for label, sel in SEASONS:
    show(f'Coast against the inland, {label}', coast, inland, sel)
show('Mainland coast against mainland inland', coast & mainland, inland & mainland)
show('Sicily and Sardinia coast against their inland', coast & islands, inland & islands)

show('Sicily against the mainland', sicily, mainland)
show('Sardinia against the mainland', sardinia, mainland)
show('**Sicily and Sardinia pooled, against the mainland**', islands, mainland)
show('Sicily and Sardinia pooled, against the rest of the country', islands, land & ~islands)
for label, sel in SEASONS:
    show(f'Pooled islands against the mainland, {label}', islands, mainland, sel)
    show(f'Sicily against the mainland, {label}', sicily, mainland, sel)
    show(f'Sardinia against the mainland, {label}', sardinia, mainland, sel)

for nm, m in (('Lake Garda', garda), ('Lake Como', como), ('Lake Maggiore', maggiore)):
    show(f'{nm} cells against the rest of the country', m, land & ~m)
show('**Pooled big lakes against the rest of the country**', lakes, land & ~lakes)
for label, sel in SEASONS:
    show(f'Pooled big lakes against the rest, {label}', lakes, land & ~lakes, sel)

show('**Po plain against the other under-300 m land**', plain, low & ~plain)
show('Po plain against the rest of the country', plain, land & ~plain)
for label, sel in SEASONS:
    show(f'Po plain against the other low land, {label}', plain, low & ~plain, sel)

show('**North of 44.0 N against the south**', north, land & ~north)
show('North against south, high land only (at least 1,000 m)', north & high, high & ~north)
show('North against south, low land only (under 300 m)', north & low, low & ~north)
show('North against south, mainland only', north & mainland, mainland & ~north)
for label, sel in SEASONS:
    show(f'North against south, {label}', north, land & ~north, sel)

MAIN = (('high', high, land & ~high), ('Western Alps', western, low),
        ('Central Alps', central_alps, low), ('Eastern Alps', eastern, low),
        ('Northern Apennines', n_apennines, low), ('Central Apennines', c_apennines, low),
        ('Southern Apennines', s_apennines, low),
        ('pooled ranges', ranges, land & ~ranges), ('coast', coast, inland),
        ('Sicily', sicily, mainland), ('Sardinia', sardinia, mainland),
        ('pooled islands', islands, mainland),
        ('Lake Garda', garda, land & ~garda), ('Lake Como', como, land & ~como),
        ('Lake Maggiore', maggiore, land & ~maggiore),
        ('pooled lakes', lakes, land & ~lakes),
        ('Po plain', plain, low & ~plain), ('north against south', north, land & ~north))
# Sensitivity splits: period halves and geography, pooled ratios only.
for nm, a, b in MAIN:
    for lab, ys in (('2010-2017', range(0, 8)), ('2018-2025', range(8, 16))):
        A = GY[list(ys)][..., a].sum() / KM2[a].sum(); B = GY[list(ys)][..., b].sum() / KM2[b].sum()
        print(f'sensitivity {nm} {lab}: pooled {A / B:.2f}')
for nm, a, b, regs in (('high', high, land & ~high, (('north of 44.0 N', Y >= 44.0), ('south of 44.0 N', Y < 44.0),
                                                     ('mainland', mainland), ('Sicily', sicily), ('Sardinia', sardinia))),
                       ('pooled ranges', ranges, land & ~ranges, (('north of 44.0 N', Y >= 44.0), ('south of 44.0 N', Y < 44.0))),
                       ('coast', coast, inland, (('north of 44.0 N', Y >= 44.0), ('south of 44.0 N', Y < 44.0),
                                                 ('mainland', mainland), ('Sicily and Sardinia', islands))),
                       ('north against south', north, land & ~north, (('mainland', mainland),))):
    for lab, reg in regs:
        aa, bb = a & reg, b & reg
        if aa.sum() and bb.sum():
            A = GY[..., aa].sum() / KM2[aa].sum(); B = GY[..., bb].sum() / KM2[bb].sum()
            print(f'sensitivity {nm} {lab}: pooled {A / B:.2f} | cells {int(aa.sum())} against {int(bb.sum())}')
# Pooled against mean of yearly ratios, and years above 1.
for nm, a, b in MAIN:
    A = GY[..., a].sum(axis=(1, 2)) / KM2[a].sum()
    B = GY[..., b].sum(axis=(1, 2)) / KM2[b].sum()
    yr = A / B
    print(f'{nm} cells {int(a.sum())} | pooled {A.sum() / B.sum():.2f} | mean of yearly ratios {yr.mean():.2f} '
          f'| years above 1: {(yr > 1).sum()} of {len(years)} | yearly ratios ' + ' '.join(f'{v:.2f}' for v in yr))

total = G.sum(0)


def dens(m):
    return total[m].sum() / KM2[m].sum()


# Paired land against sea: coast cell with the sea cell two cells away in the first
# compass direction that is sea, in the fixed order in the docstring, no sea cell twice.
pairs, used = [], set()
for i, j in zip(*np.where(coast)):
    for di, dj in ((2, 0), (2, 2), (0, 2), (-2, 2), (-2, 0), (-2, -2), (0, -2), (2, -2)):
        a, b = i + di, j + dj
        if 0 <= a < sea.shape[0] and 0 <= b < sea.shape[1] and sea[a, b] and (a, b) not in used:
            pairs.append(((i, j), (a, b))); used.add((a, b)); break
la = np.array([total[p[0]] / KM2[p[0]] for p in pairs])
se = np.array([total[p[1]] / KM2[p[1]] for p in pairs])
real_ls = la.sum() / se.sum()
swap = []
for _ in range(2000):
    flip = RNG.random(len(pairs)) < .5
    swap.append(np.where(flip, se, la).sum() / np.where(flip, la, se).sum())
swap = np.array(swap)
print(f'land-sea pairs {len(pairs)} of {int(coast.sum())} coast cells | land {la.sum() / len(years):.2f} against sea '
      f'{se.sum() / len(years):.2f} strokes per km2 a year summed over pairs | pooled land/sea {real_ls:.2f} | '
      f'mean pair ratio {(la / se).mean():.2f} | pairs land ahead {(la > se).sum()} of {len(pairs)} | '
      f'swapped labels: middle {np.median(swap):.2f}, 95 % range {np.percentile(swap, 2.5):.2f} to '
      f'{np.percentile(swap, 97.5):.2f}, maximum {swap.max():.2f} | as high as the real one: {(swap >= real_ls).sum()} of 2000')
for label, sel in SEASONS:
    tt = GY[:, sel].sum(axis=(0, 1))
    print(f'land/sea {label}: pooled {sum(tt[p[0]] / KM2[p[0]] for p in pairs) / sum(tt[p[1]] / KM2[p[1]] for p in pairs):.2f}')


def chance(name, feat):
    real = dens(feat) / dens(land & ~feat)
    P = np.argwhere(feat); P = P - P.min(0)
    land_total, land_km2 = total[land].sum(), KM2[land].sum()
    R = []
    for a in range(land.shape[0] - P[:, 0].max()):
        for b in range(land.shape[1] - P[:, 1].max()):
            i, j = P[:, 0] + a, P[:, 1] + b
            if land[i, j].all():
                t, k = total[i, j].sum(), KM2[i, j].sum()
                if not (i == np.argwhere(feat)[:, 0]).all() or not (j == np.argwhere(feat)[:, 1]).all():
                    R.append((t / k) / ((land_total - t) / (land_km2 - k)))
    R = np.array(R)
    if len(R) == 0:
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside Italy'); return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % range {np.percentile(R, 2.5):.2f} to {np.percentile(R, 97.5):.2f}, maximum {R.max():.2f} | '
          f'as high as the real one: {(R >= real).sum()}')


chance('pooled range cells', ranges)
chance('pooled lake cells', lakes)
chance('pooled island cells', islands)
chance('Po plain cells', plain)
chance('coast cells', coast)
# Fake controls on land-cell indices, so each draw sums only its own cells.
land_idx = np.argwhere(land)
pos = {tuple(p): k for k, p in enumerate(land_idx)}
total_l, km2_l = total[land], KM2[land]
land_total, land_km2 = total_l.sum(), km2_l.sum()


def fake_ratio(sel):
    t, k = total_l[sel].sum(), km2_l[sel].sum()
    return (t / k) / ((land_total - t) / (land_km2 - k))


def pool_of(m):
    return np.array([pos[tuple(p)] for p in np.argwhere(m)])


# Fake high grounds: same number of cells, drawn from the cells under 1,000 m,
# compared with the rest of the country.
pool = pool_of(land & (elev < 1000))
real_h = dens(high) / dens(land & ~high)
F = np.array([fake_ratio(RNG.choice(pool, int(high.sum()), replace=False)) for _ in range(2000)])
print(f'fake high grounds: real {real_h:.2f} | 2000 same-size sets from cells under 1,000 m: '
      f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
      f'maximum {F.max():.2f} | as high as the real one: {(F >= real_h).sum()}')
# Fake pooled ranges, lakes and islands: same size, matched band by band on the real
# group's elevation bands, compared with the rest. Fake ranges and islands are drawn
# from all the land, because they hold most of Italy's highest cells and a matched set
# cannot be drawn from outside them alone; fake lakes from the non-lake land.
band_edges = [(1000, 1e9), (600, 1000), (300, 600), (0, 300)]
for nm, feat, outside in (('fake pooled ranges', ranges, False), ('fake pooled lakes', lakes, True),
                          ('fake pooled islands', islands, False)):
    real_f = dens(feat) / dens(land & ~feat)
    wants, pools = [], []
    for lo_e, hi_e in band_edges:
        wants.append(int((feat & (elev >= lo_e) & (elev < hi_e)).sum()))
        pools.append(pool_of(land & (~feat if outside else True) & (elev >= lo_e) & (elev < hi_e)))
    F = []
    for _ in range(2000):
        sel = np.concatenate([RNG.choice(p, w, replace=False) for p, w in zip(pools, wants) if w])
        F.append(fake_ratio(sel))
    F = np.array(F)
    print(f'{nm}: real {real_f:.2f} | 2000 elevation-band-matched sets from {"the land outside the group" if outside else "all the land"}: '
          f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
          f'maximum {F.max():.2f} | as high as the real one: {(F >= real_f).sum()}')
# Fake plains: same number of cells, drawn from the under-300 m land outside the
# plain, compared with the remaining under-300 m land.
pool_f = pool_of(low & ~plain)
real_l = dens(plain) / dens(low & ~plain)
low_total, low_km2 = total[low].sum(), KM2[low].sum()
F = []
for _ in range(2000):
    sel = RNG.choice(pool_f, int(plain.sum()), replace=False)
    t, k = total_l[sel].sum(), km2_l[sel].sum()
    F.append((t / k) / ((low_total - t) / (low_km2 - k)))
F = np.array(F)
print(f'fake plains: real {real_l:.2f} | 2000 same-size sets from the under-300 m land outside the plain: '
      f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
      f'maximum {F.max():.2f} | as high as the real one: {(F >= real_l).sum()}')
# Fake coasts: same number of cells, drawn from inland cells under 500 m, the coast
# cells' own low band, compared with the rest of the country.
pool_c = pool_of(inland & (elev < 500))
real_c = dens(coast) / dens(inland)
F = np.array([fake_ratio(RNG.choice(pool_c, int(coast.sum()), replace=False)) for _ in range(2000)])
print(f'fake coasts: real {real_c:.2f} | 2000 same-size sets from inland cells under 500 m: '
      f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
      f'maximum {F.max():.2f} | as high as the real one: {(F >= real_c).sum()}')
t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: {S[k[0]]:.1f} N, {W[k[1]]:.1f} E, {t[k]:.2f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
k = np.unravel_index(np.where(land, t, 1e9).argmin(), t.shape)
print(f'quietest cell: {S[k[0]]:.1f} N, {W[k[1]]:.1f} E, {t[k]:.2f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
for nm, m in (('at least 1,000 m', high), ('named ranges pooled', ranges), ('coast', coast),
              ('Sicily', sicily), ('Sardinia', sardinia), ('pooled islands', islands),
              ('mainland', mainland), ('pooled lakes', lakes), ('Po plain', plain),
              ('north of 44.0 N', north),
              ('inside the DWD grid (centre west of 15 E and north of 46 N)', land & (X < 15.0) & (Y > 46.0)),
              ('outside the DWD grid', land & ~((X < 15.0) & (Y > 46.0)))):
    print(f'{nm}: counted strokes {round(float(total[m].sum()))} | stroke share {float(total[m].sum() / total[land].sum()):.3f} '
          f'| area share {float(KM2[m].sum() / KM2[land].sum()):.3f} | cells {int(m.sum())} '
          f'| density {dens(m) / len(years):.2f} per km2 a year')
print('grid cells', int(land.sum()), 'strokes', round(float(total[land].sum())), 'years', len(years),
      '| sea cells in box', int(sea.sum()))
print('strokes by calendar month %', [round(100 * float(G[[k for k, (y, m) in enumerate(months) if m == mm]][:, land].sum() / total[land].sum()), 1) for mm in range(1, 13)])
print('strokes by year', [(y, round(float(G[[k for k, (yy, m) in enumerate(months) if yy == y]][:, land].sum()))) for y in years])
# Power framing, recomputed from the counted strokes above: what the high ground would
# hold at parity and at Slovenia's, Switzerland's, Croatia's and Austria's high-ground
# ratios, what the pooled island cells would hold at parity and at Croatia's island
# ratio, what the pooled lake cells would hold at parity and at Switzerland's and
# Slovenia's pooled-lakes ratios, what the coast cells would hold at parity and at
# Croatia's and Slovenia's coast ratio, and what the plain would hold at parity and at
# Slovenia's Pannonian plain ratio.
print(f'power high ground: counted {round(float(total[high].sum()))} | at parity with the lower land '
      f'{round(float(total[high].sum()) / real_h)} | at 0.96 times the lower land (Switzerland high ground) '
      f'{round(float(total[high].sum()) * 0.96 / real_h)} | at 1.10 times the lower land (Slovenia high ground) '
      f'{round(float(total[high].sum()) * 1.10 / real_h)} | at 1.22 times the lower land (Croatia high ground) '
      f'{round(float(total[high].sum()) * 1.22 / real_h)} | at 1.42 times the lower land (Austria high ground, hours) '
      f'{round(float(total[high].sum()) * 1.42 / real_h)}')
real_i = dens(islands) / dens(mainland)
print(f'power pooled islands: counted {round(float(total[islands].sum()))} | at parity with the mainland '
      f'{round(float(total[islands].sum()) / real_i)} | at 1.19 times the mainland (Croatia islands against its mainland coast) '
      f'{round(float(total[islands].sum()) * 1.19 / real_i)}')
real_r = dens(lakes) / dens(land & ~lakes)
print(f'power pooled lakes: counted {round(float(total[lakes].sum()))} | at parity with the rest '
      f'{round(float(total[lakes].sum()) / real_r)} | at 0.86 times the rest (Switzerland pooled lakes) '
      f'{round(float(total[lakes].sum()) * 0.86 / real_r)} | at 0.98 times the rest (Slovenia pooled lakes) '
      f'{round(float(total[lakes].sum()) * 0.98 / real_r)}')
print(f'power coast: counted {round(float(total[coast].sum()))} | at parity with the inland '
      f'{round(float(total[coast].sum()) / real_c)} | at 1.68 times the inland (Croatia and Slovenia coast) '
      f'{round(float(total[coast].sum()) * 1.68 / real_c)}')
print(f'power Po plain: counted {round(float(total[plain].sum()))} | at parity with the other low land '
      f'{round(float(total[plain].sum()) / real_l)} | at 0.57 times the other low land (Slovenia Pannonian plain) '
      f'{round(float(total[plain].sum()) * 0.57 / real_l)}')
# Quality forensics: source cell-months in the box, months present, grid cell extremes,
# and the repo border outline as drawn.
rings = BORDERS['IT']['rings']
allpts = np.concatenate([np.array(r) for r in rings])
print(f'forensics: months {len(months)} from {months[0]} to {months[-1]} | largest source cell-month in box '
      f'{round(float(n.max()))} counted strokes | centre-inside cells {int(land.sum())} | '
      f'grid cell strokes min {round(float(total[land].min()))} max {round(float(total[land].max()))} | '
      f'empty centre-inside cells {int((land & (total <= 0)).sum())} | '
      f'border rings {len(rings)} points {[len(r) for r in rings]} | '
      f'outline span {allpts[:, 0].min():.2f}-{allpts[:, 0].max():.2f} E, {allpts[:, 1].min():.2f}-{allpts[:, 1].max():.2f} N | '
      f'land-share under 0.99 cells {int((land & (share < 0.99)).sum())} | '
      f'land-share under 0.5 cells {int((land & (share < 0.5)).sum())} | '
      f'highest cell mean {float(elev[land].max()):.0f} m')
