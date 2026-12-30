"""France: does lightning prefer the Massif Central, Pyrenees and Alps, the Atlantic or Mediterranean coast, Corsica, or the big lakes? Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the WGLC file that wglc.py keeps)
The data is a count per month and cell of about 9 km, so masts cannot be tested; the minimum
feature these cells can show is a mountain range, a coastline, a large island, a large lake
or a plain. Metropolitan France and Corsica only: the repo border outline as drawn also
holds overseas departments (French Guiana, Guadeloupe, Martinique, Mayotte, Reunion) far
outside the box, and those rings have no cells in this grid or test, stated plainly in
quality.md rather than hidden.
Questions, all picked before any figures were looked at, boxes and thresholds fixed in
advance from the map of the ranges, coasts, island, lakes and plains: the high ground
against the low land, with France's own bands (at least 1,500 m, then 1,000-1,500,
600-1,000 and 300-600 m, against the under-300 m land, pooled at least 1,000 m against
under 1,000 m); five named ranges separately and pooled against the rest of the country:
the Pyrenees (Pyrenees, cells centred 42.3-43.4 N, 1.9 W-3.3 E, mean elevation at least
1,000 m), the French Alps (Alpes, 43.9-46.5 N, 5.7-7.9 E, at least 1,000 m), the Massif
Central (43.4-46.9 N, 1.8-4.9 E, at least 600 m, its own lower threshold because much of
it stands between 600 and 1,000 m), the Jura (46.5-47.8 N, 5.0-6.9 E, at least 600 m) and
the Vosges (47.8-48.9 N, 6.6-7.6 E, at least 600 m); the coast cells against the inland,
split into the Mediterranean coast (mainland coast cells south of 43.9 N and east of
2.9 E), the Atlantic coast (the other mainland coast cells, Channel and North Sea coast
included and said so) and the Corsican coast, and paired land against sea, as in Italy,
Croatia, Slovenia and Australia; Corsica, taken from its own ring in the repo border
outline, against the mainland ring's cells; five big lakes against the rest of the
country, their cells fixed in advance by rectangles following each lake, shore and water
cells together, French land cells only: Lake Geneva (Lac Leman, 46.2-46.55 N, 6.05-6.95 E,
the French shore), Lake Annecy (Lac d'Annecy, 45.75-46.0 N, 6.1-6.35 E), Lake Bourget
(Lac du Bourget, 45.6-45.85 N, 5.8-6.0 E), Lake Der-Chantecoq (Lac du Der-Chantecoq,
48.5-48.65 N, 4.65-4.85 E) and Lake Serre-Poncon (Lac de Serre-Poncon, 44.45-44.65 N,
6.25-6.55 E), separately and pooled; two plains separately and pooled, the northern plain
(Plaine du Nord and Paris Basin, under 200 m, 48.0-50.6 N, 0.5 W-5.5 E) and the Landes
plain (Plaine des Landes, under 200 m, 43.4-45.6 N, 1.6 W-0.3 E), against the other
under-300 m land; and the north of the country (centres at or north of 46.5 N) against
the south, all heights together and within the high and low land separately. Coast cells
are land cells with a sea cell among their four neighbours, sea being cells inside no
country outline in the repo border file and connected to the edge of the box, fixed in
advance, so a sliver between simplified border rings inland does not make a coast. Land
against sea is paired: each coast cell is paired with the sea cell two cells away in the
first of the eight compass directions, in the fixed order north, north-east, east,
south-east, south, south-west, west, north-west, where that cell is sea, no sea cell
used twice, and chance is swapping the land and sea labels inside the pairs. The five
range boxes do not overlap and the five lake rectangles do not overlap.
Method: the 0.1 degree cells of the grid are grouped by their mean elevation
(elevation.csv, from the Copernicus DEM, see test.md; sampled points above sea level
count as land, so the lake surfaces count too and the sea surface is out), each band
shown separately. Each group is compared pooled and as a mean of yearly ratios, because
grouping can flip a result. The ranges (95 %) come from resampling whole years, and
separately whole months, 2,000 times: strokes arrive in storms, so single strokes are
not independent, and with monthly data the year and the month are the clusters that can
be resampled. That is the monthly-data adaptation of resampling whole storm days.
Chance: the pooled-range, pooled-lake, Corsica, pooled-plain, coast, Atlantic-coast and
Mediterranean-coast outlines are each moved to every other place they fit inside the
metropolitan outline (range and maximum reported separately); fake high grounds are
same-size sets drawn from the cells under 1,000 m; fake pooled ranges, fake pooled lakes
and fake Corsicas are same-size sets matched band by band on the real group's elevation
bands (1,000 m and over, 600-1,000, 300-600, under 300 m), the ranges and Corsica drawn
from all the land (they hold most of the highest cells, so a matched set cannot be drawn
from outside them alone) and the lakes from the non-lake land; fake pooled plains are
same-size sets drawn from the under-300 m land outside the plains, compared with the
remaining under-300 m land; fake coasts are same-size sets drawn from inland cells under
500 m, the coast cells' own low band. Each fake is compared in the same way as the real
group.
Sensitivity: the main ratios are also shown for the two period halves 2010-2017 and
2018-2025, the high ratio north and south of 46.5 N and on the mainland and Corsica
separately, the pooled-range ratio north and south of 46.5 N, and the coast ratio north
and south of 46.5 N and on the mainland and Corsica separately.
No two elevation bands overlap, so no stroke is counted twice within any grouping."""
import csv, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from wglc import read
from wglc_grid import keep, metro_rings, regrid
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
# outline in the repo border file. On this box that is the Atlantic, the Channel and
# the Mediterranean.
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
# ringed by land is a sliver between simplified border rings, not the sea.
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

# Mainland and Corsica from their own metropolitan border rings, fixed in advance: the
# mainland is the largest metropolitan ring, Corsica the ring lying wholly south of
# 43.2 N and east of 8 E. Ile d'Oleron is neither; it stays in "the rest of the country".
rings = metro_rings()
ring_masks = [Path(r).contains_points(pts).reshape(X.shape) & land for r in rings]
mainland = ring_masks[int(np.argmax([len(r) for r in rings]))]
corsica = np.zeros(land.shape, bool)
for r, m in zip(rings, ring_masks):
    r = np.array(r)
    if r[:, 1].max() < 43.2 and r[:, 0].min() > 8.0:
        corsica |= m
med_coast = coast & mainland & (Y < 43.9) & (X > 2.9)
atl_coast = coast & mainland & ~med_coast
cor_coast = coast & corsica

# Groups fixed in advance; see the docstring. E keeps a centre that is meant to sit
# exactly on a box edge from falling outside it through binary rounding.
def box(la0, la1, lo0, lo1):
    return land & (Y >= la0 - E) & (Y <= la1 + E) & (X >= lo0 - E) & (X <= lo1 + E)

pyrenees = box(42.3, 43.4, -1.9, 3.3) & (elev >= 1000)
alps = box(43.9, 46.5, 5.7, 7.9) & (elev >= 1000)
massif = box(43.4, 46.9, 1.8, 4.9) & (elev >= 600)
jura = box(46.5, 47.8, 5.0, 6.9) & (elev >= 600)
vosges = box(47.8, 48.9, 6.6, 7.6) & (elev >= 600)
ranges = pyrenees | alps | massif | jura | vosges
geneva = box(46.2, 46.55, 6.05, 6.95)
annecy = box(45.75, 46.0, 6.1, 6.35)
bourget = box(45.6, 45.85, 5.8, 6.0)
der = box(48.5, 48.65, 4.65, 4.85)
serre = box(44.45, 44.65, 6.25, 6.55)
lakes = geneva | annecy | bourget | der | serre
low = land & (elev < 300)
n_plain = box(48.0, 50.6, -0.5, 5.5) & (elev < 200)
landes = box(43.4, 45.6, -1.6, 0.3) & (elev < 200)
plains = n_plain | landes
north = land & (Y >= 46.5)
high = land & (elev >= 1000)
print('land cells', int(land.sum()), '| Pyrenees cells', int(pyrenees.sum()),
      '| French Alps cells', int(alps.sum()), '| Massif Central cells', int(massif.sum()),
      '| Jura cells', int(jura.sum()), '| Vosges cells', int(vosges.sum()),
      '| pooled range cells', int(ranges.sum()), '| coast cells', int(coast.sum()),
      '| Atlantic coast cells', int(atl_coast.sum()),
      '| Mediterranean coast cells', int(med_coast.sum()),
      '| Corsican coast cells', int(cor_coast.sum()),
      '| Corsica cells', int(corsica.sum()), '| mainland cells', int(mainland.sum()),
      '| Lake Geneva cells', int(geneva.sum()), '| Lake Annecy cells', int(annecy.sum()),
      '| Lake Bourget cells', int(bourget.sum()), '| Lake Der-Chantecoq cells', int(der.sum()),
      '| Lake Serre-Poncon cells', int(serre.sum()), '| pooled lake cells', int(lakes.sum()),
      '| northern plain cells', int(n_plain.sum()), '| Landes plain cells', int(landes.sum()),
      '| pooled plain cells', int(plains.sum()), '| north cells', int(north.sum()),
      '| high cells', int(high.sum()),
      '| mean elevation ranges/coast/atlantic/mediterranean/corsica/lakes/plains/north',
      [round(float(elev[m].mean())) for m in (ranges, coast, atl_coast, med_coast, corsica, lakes, plains, north)])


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

for nm, m in (('Pyrenees', pyrenees), ('French Alps', alps), ('Massif Central', massif),
              ('Jura', jura), ('Vosges', vosges)):
    show(f'{nm} (in its box, at its threshold) against the under-300 m land', m, low)
show('**Named ranges pooled, against under 1,000 m**', ranges, land & (elev < 1000))
show('Named ranges pooled, against the rest of the country', ranges, land & ~ranges)
for label, sel in SEASONS:
    show(f'Named ranges pooled, {label}', ranges, land & ~ranges, sel)
show('Named ranges pooled against the pooled plains', ranges, plains)

show('**Coast cells against the inland**', coast, inland)
for label, sel in SEASONS:
    show(f'Coast against the inland, {label}', coast, inland, sel)
show('Atlantic coast against the inland', atl_coast, inland)
show('Mediterranean coast against the inland', med_coast, inland)
show('Corsican coast against the Corsican inland', cor_coast, inland & corsica)
show('Mainland coast against mainland inland', coast & mainland, inland & mainland)
for nm, m in (('Atlantic coast', atl_coast), ('Mediterranean coast', med_coast)):
    for label, sel in SEASONS:
        show(f'{nm} against the inland, {label}', m, inland, sel)

show('**Corsica against the mainland**', corsica, mainland)
show('Corsica against the rest of the country', corsica, land & ~corsica)
for label, sel in SEASONS:
    show(f'Corsica against the mainland, {label}', corsica, mainland, sel)
show('Corsica high ground (at least 1,000 m) against Corsica low land (under 300 m)',
     corsica & high, corsica & low)

for nm, m in (('Lake Geneva', geneva), ('Lake Annecy', annecy), ('Lake Bourget', bourget),
              ('Lake Der-Chantecoq', der), ('Lake Serre-Poncon', serre)):
    show(f'{nm} cells against the rest of the country', m, land & ~m)
show('**Pooled big lakes against the rest of the country**', lakes, land & ~lakes)
for label, sel in SEASONS:
    show(f'Pooled big lakes against the rest, {label}', lakes, land & ~lakes, sel)

show('Northern plain against the other under-300 m land', n_plain, low & ~n_plain)
show('Landes plain against the other under-300 m land', landes, low & ~landes)
show('**Pooled plains against the other under-300 m land**', plains, low & ~plains)
show('Pooled plains against the rest of the country', plains, land & ~plains)
for label, sel in SEASONS:
    show(f'Pooled plains against the other low land, {label}', plains, low & ~plains, sel)

show('**North of 46.5 N against the south**', north, land & ~north)
show('North against south, high land only (at least 1,000 m)', north & high, high & ~north)
show('North against south, low land only (under 300 m)', north & low, low & ~north)
show('North against south, mainland only', north & mainland, mainland & ~north)
for label, sel in SEASONS:
    show(f'North against south, {label}', north, land & ~north, sel)

MAIN = (('high', high, land & ~high), ('Pyrenees', pyrenees, low),
        ('French Alps', alps, low), ('Massif Central', massif, low),
        ('Jura', jura, low), ('Vosges', vosges, low),
        ('pooled ranges', ranges, land & ~ranges), ('coast', coast, inland),
        ('Atlantic coast', atl_coast, inland), ('Mediterranean coast', med_coast, inland),
        ('Corsica', corsica, mainland),
        ('Lake Geneva', geneva, land & ~geneva), ('Lake Annecy', annecy, land & ~annecy),
        ('Lake Bourget', bourget, land & ~bourget), ('Lake Der-Chantecoq', der, land & ~der),
        ('Lake Serre-Poncon', serre, land & ~serre),
        ('pooled lakes', lakes, land & ~lakes),
        ('northern plain', n_plain, low & ~n_plain), ('Landes plain', landes, low & ~landes),
        ('pooled plains', plains, low & ~plains), ('north against south', north, land & ~north))
# Sensitivity splits: period halves and geography, pooled ratios only.
for nm, a, b in MAIN:
    for lab, ys in (('2010-2017', range(0, 8)), ('2018-2025', range(8, 16))):
        A = GY[list(ys)][..., a].sum() / KM2[a].sum(); B = GY[list(ys)][..., b].sum() / KM2[b].sum()
        print(f'sensitivity {nm} {lab}: pooled {A / B:.2f}')
for nm, a, b, regs in (('high', high, land & ~high, (('north of 46.5 N', Y >= 46.5), ('south of 46.5 N', Y < 46.5),
                                                     ('mainland', mainland), ('Corsica', corsica))),
                       ('pooled ranges', ranges, land & ~ranges, (('north of 46.5 N', Y >= 46.5), ('south of 46.5 N', Y < 46.5))),
                       ('coast', coast, inland, (('north of 46.5 N', Y >= 46.5), ('south of 46.5 N', Y < 46.5),
                                                 ('mainland', mainland), ('Corsica', corsica))),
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
for nm, m in (('Atlantic', atl_coast), ('Mediterranean', med_coast), ('Corsican', cor_coast)):
    sub = [p for p in pairs if m[p[0]]]
    if sub:
        print(f'land/sea {nm} pairs {len(sub)}: pooled '
              f'{sum(total[p[0]] / KM2[p[0]] for p in sub) / sum(total[p[1]] / KM2[p[1]] for p in sub):.2f}')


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
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside metropolitan France'); return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % range {np.percentile(R, 2.5):.2f} to {np.percentile(R, 97.5):.2f}, maximum {R.max():.2f} | '
          f'as high as the real one: {(R >= real).sum()}')


chance('pooled range cells', ranges)
chance('pooled lake cells', lakes)
chance('Corsica cells', corsica)
chance('pooled plain cells', plains)
chance('coast cells', coast)
chance('Atlantic coast cells', atl_coast)
chance('Mediterranean coast cells', med_coast)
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
# Fake pooled ranges, lakes and Corsicas: same size, matched band by band on the real
# group's elevation bands, compared with the rest. Fake ranges and Corsicas are drawn
# from all the land, because they hold most of the highest cells and a matched set
# cannot be drawn from outside them alone; fake lakes from the non-lake land.
band_edges = [(1000, 1e9), (600, 1000), (300, 600), (0, 300)]
for nm, feat, outside in (('fake pooled ranges', ranges, False), ('fake pooled lakes', lakes, True),
                          ('fake Corsicas', corsica, False)):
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
# Fake pooled plains: same number of cells, drawn from the under-300 m land outside the
# plains, compared with the remaining under-300 m land.
pool_f = pool_of(low & ~plains)
real_l = dens(plains) / dens(low & ~plains)
low_total, low_km2 = total[low].sum(), KM2[low].sum()
F = []
for _ in range(2000):
    sel = RNG.choice(pool_f, int(plains.sum()), replace=False)
    t, k = total_l[sel].sum(), km2_l[sel].sum()
    F.append((t / k) / ((low_total - t) / (low_km2 - k)))
F = np.array(F)
print(f'fake pooled plains: real {real_l:.2f} | 2000 same-size sets from the under-300 m land outside the plains: '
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
              ('Atlantic coast', atl_coast), ('Mediterranean coast', med_coast),
              ('Corsica', corsica), ('mainland', mainland), ('pooled lakes', lakes),
              ('pooled plains', plains), ('north of 46.5 N', north),
              ('inside the DWD grid (centre east of 5 E and north of 46 N)', land & (X > 5.0) & (Y > 46.0)),
              ('outside the DWD grid', land & ~((X > 5.0) & (Y > 46.0)))):
    print(f'{nm}: counted strokes {round(float(total[m].sum()))} | stroke share {float(total[m].sum() / total[land].sum()):.3f} '
          f'| area share {float(KM2[m].sum() / KM2[land].sum()):.3f} | cells {int(m.sum())} '
          f'| density {dens(m) / len(years):.2f} per km2 a year')
print('grid cells', int(land.sum()), 'strokes', round(float(total[land].sum())), 'years', len(years),
      '| sea cells in box', int(sea.sum()))
print('strokes by calendar month %', [round(100 * float(G[[k for k, (y, m) in enumerate(months) if m == mm]][:, land].sum() / total[land].sum()), 1) for mm in range(1, 13)])
print('strokes by year', [(y, round(float(G[[k for k, (yy, m) in enumerate(months) if yy == y]][:, land].sum()))) for y in years])
# Power framing, recomputed from the counted strokes above: what the high ground would
# hold at parity and at Italy's, Switzerland's and Spain's high-ground and peak ratios,
# what Corsica would hold at parity and at Italy's Sicily and Sardinia ratios, what the
# pooled lake cells would hold at parity and at Switzerland's and Italy's pooled-lakes
# ratios, what the coast cells would hold at parity and at Italy's coast ratio, and what
# the pooled plains would hold at parity and at Italy's Po plain ratio.
print(f'power high ground: counted {round(float(total[high].sum()))} | at parity with the lower land '
      f'{round(float(total[high].sum()) / real_h)} | at 0.76 times the lower land (Italy high ground) '
      f'{round(float(total[high].sum()) * 0.76 / real_h)} | at 0.96 times the lower land (Switzerland high ground, at least 1,500 m) '
      f'{round(float(total[high].sum()) * 0.96 / real_h)} | at 1.26 times the lower land (Spain six peaks pooled, WGLC) '
      f'{round(float(total[high].sum()) * 1.26 / real_h)}')
real_i = dens(corsica) / dens(mainland)
print(f'power Corsica: counted {round(float(total[corsica].sum()))} | at parity with the mainland '
      f'{round(float(total[corsica].sum()) / real_i)} | at 1.58 times the mainland (Italy Sicily) '
      f'{round(float(total[corsica].sum()) * 1.58 / real_i)} | at 0.61 times the mainland (Italy Sardinia) '
      f'{round(float(total[corsica].sum()) * 0.61 / real_i)}')
real_r = dens(lakes) / dens(land & ~lakes)
print(f'power pooled lakes: counted {round(float(total[lakes].sum()))} | at parity with the rest '
      f'{round(float(total[lakes].sum()) / real_r)} | at 0.86 times the rest (Switzerland pooled lakes) '
      f'{round(float(total[lakes].sum()) * 0.86 / real_r)} | at 0.98 times the rest (Italy pooled lakes) '
      f'{round(float(total[lakes].sum()) * 0.98 / real_r)}')
print(f'power coast: counted {round(float(total[coast].sum()))} | at parity with the inland '
      f'{round(float(total[coast].sum()) / real_c)} | at 1.29 times the inland (Italy coast) '
      f'{round(float(total[coast].sum()) * 1.29 / real_c)}')
print(f'power pooled plains: counted {round(float(total[plains].sum()))} | at parity with the other low land '
      f'{round(float(total[plains].sum()) / real_l)} | at 0.68 times the other low land (Italy Po plain) '
      f'{round(float(total[plains].sum()) * 0.68 / real_l)}')
# Quality forensics: source cell-months in the box, months present, grid cell extremes,
# and the repo border outline as drawn, metropolitan and overseas rings alike.
allrings = BORDERS['FR']['rings']
allpts = np.concatenate([np.array(r) for r in allrings])
metropts = np.concatenate([np.array(r) for r in rings])
print(f'forensics: months {len(months)} from {months[0]} to {months[-1]} | largest source cell-month in box '
      f'{round(float(n.max()))} counted strokes | centre-inside cells {int(land.sum())} | '
      f'grid cell strokes min {round(float(total[land].min()))} max {round(float(total[land].max()))} | '
      f'empty centre-inside cells {int((land & (total <= 0)).sum())} | '
      f'border rings {len(allrings)} points {[len(r) for r in allrings]} | '
      f'metropolitan rings {len(rings)} points {[len(r) for r in rings]} | '
      f'outline span {allpts[:, 0].min():.2f}-{allpts[:, 0].max():.2f} E, {allpts[:, 1].min():.2f}-{allpts[:, 1].max():.2f} N | '
      f'metropolitan span {metropts[:, 0].min():.2f}-{metropts[:, 0].max():.2f} E, {metropts[:, 1].min():.2f}-{metropts[:, 1].max():.2f} N | '
      f'land-share under 0.99 cells {int((land & (share < 0.99)).sum())} | '
      f'land-share under 0.5 cells {int((land & (share < 0.5)).sum())} | '
      f'highest cell mean {float(elev[land].max()):.0f} m')
