"""Western Sahara: does lightning prefer the Atlantic coast, the north, or the desert interior and its higher ground?
Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the FLASHMAP file that fetch.py keeps)
The map data is FLASHMAP ground strokes per day on 0.25 degree cells (about 28 km
north-south and 25 to 26 km east-west over Western Sahara), 2019-2025, lat/lon
read as south-west cell corners. The test runs on those native quarter-degree
cells, not on the finer 0.1 degree grid.csv, whose blocks only share the same
counts out: nothing here can see a mast, a peak or a town, and the minimum feature
these cells can show is a coast or a desert region tens of kilometres wide. This
is sparse desert: counts are small beside the Atlas countries, and every ratio
below carries its counted strokes and a power framing so a quiet group is not
read as an empty one. A cell counts as Western Sahara if its centre is inside the
repo border outline, taken exactly as drawn: that outline is one ring of 227
points, 20.81 to 27.66 N, 17.1 W to 8.68 W. It is the inland and eastern part
only: the repo Morocco outline as drawn includes most of Western Sahara,
including nearly all its Atlantic coast, and the two rings do not overlap (no
0.1 degree cell centre is inside both); together they partition the ground.
Both outlines are taken exactly as drawn, no cell was added by hand, and none
of this says anything about who should govern anywhere. Its height is the mean of the 0.1 degree cells of elevation.csv
whose centres lie in it (cells with fewer than three such cells are left out of
height groups).
Four questions, all picked from the geography before any Western Sahara group
figures were looked at, boxes and thresholds fixed in advance:
(1) The coast against the inland, and against the sea beside it. The outline as
drawn barely reaches the sea - one quarter-degree coast cell, in the south, and
one adjacent sea cell - because the repo Morocco outline covers the coastal
ground west of it, so the coast rows are shown for completeness and marked not
settled: one cell cannot carry a coast claim, and the weight of the test is on
questions (2) and (3). A coast cell is a
land cell with a sea cell among its four neighbours (sea is inside no country
outline that reaches this box - Western Sahara, Morocco, Mauritania, Algeria and
Mali - and connected to the edge of the box, so a sliver between simplified rings
is not sea); that one coast cell is in the south, so there is no northern
coast to split out. Each coast cell is paired with its first sea neighbour to the north, east,
south or west, in that order; the swap control flips each pair's land-minus-sea
difference at random. The pooled coast is also compared with all the adjacent sea
cells, each once.
(2) North against south: land cells with centre at least 25.0 N, the centre
23.0-25.0 N, the south under 23.0 N and the deep south under 22.0 N, the eastern
interior (inland, centre at least 12.0 W) against the western inland, the desert
interior (inland, mean elevation under 300 m) and the southern plain (south of
23.0 N, not coast, under 300 m). The coast is also compared with the desert
interior, as in Tunisia, Algeria, Libya, Egypt and Morocco.
(3) The higher ground by elevation band, each band separate so a pooled figure
cannot hide where an effect lives - 300-600 m and under 100 m, each against the
100-300 m band (under 100 m holds only two cells, so it cannot be the base) -
pooled at least 300 m against under 300 m and at least 600 m against under
600 m, and the north-east higher ground in a box fixed in
advance (at least 25.0 N, at least 12.0 W, at least 300 m) against the lower
land. Elevation here is sparse and low: most cells are under 300 m, so these
bands are read that way; no cell's mean elevation reaches 600 m (the highest
sampled DEM point is about 616 m), so there is no at-least-600 m band to show
and the pooled at-least-600 m row is empty by construction, stated not hidden.
(4) The southern plain against the rest, and the deep south against the rest of
the south, so the far southern desert is read separately from the centre.
Method: each comparison is pooled and as a mean of yearly ratios, because grouping
can flip a result, with the years above 1 counted. The ranges (95 %) come from
resampling whole storm days (the daily data's own clusters: strokes arrive in
storms, so single strokes are not independent), and separately whole years and
whole months, 2,000 times each. Seasonal, period-half (2019-2022 against
2023-2025) and regional splits are shown for the main comparisons. Chance: the
north, south, coast, north-east higher ground and southern plain outlines are
moved to every other place they fit inside the outline as drawn (95 % range and
maximum reported separately); fake coast sets are same-size sets drawn from the
inland land (unmatched: the one coast cell has no height group), fake higher-ground sets from the
cells under 300 m, fake north-east sets from all the land matched on elevation
(they hold many of the highest cells), and fake southern-plain sets from all the land matched on elevation (no fake
desert-interior sets: the desert interior is exactly the under-300 m land, so
elevation-matched fakes would be the same set). Each fake is compared with the rest
in the same way as the real group. An outline too large to fit anywhere else is
stated rather than a range invented, and the fake sets carry that control.
Groups overlap each other (north-east cells are high and north cells, plain cells
are south cells); no two elevation bands overlap, so no stroke is counted twice
there, and the overlaps are printed. Power framing at the end recomputes, from the
counted strokes, what each group would hold at parity and at the matching ratio
measured in Tunisia, Algeria, Libya, Egypt or Morocco. Quality forensics (busiest
days, empty cells, odd against even years, duplicates and truncation in the daily
counts) are printed last."""
import csv, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
RNG = np.random.default_rng(1)
CC = 'EH'

S, W, days, n = read(sys.argv[1])
X, Y = np.meshgrid(W + .125, S + .125)
pts = np.c_[X.ravel(), Y.ravel()]
land = np.zeros(X.shape, bool)
for r in BORDERS[CC]['rings']:
    land |= Path(r).contains_points(pts).reshape(X.shape)
KM2 = 27.8 ** 2 * np.cos(np.radians(Y))
years = sorted({d.year for d in days})
yr = np.array([d.year for d in days]); mo = np.array([d.month for d in days])
# (year, month, lat, lon) and per-day group sums are built from the daily cube n.
GY = np.zeros((len(years), 12, *land.shape))
for k, d in enumerate(days):
    GY[d.year - years[0], d.month - 1] += n[k]
total = n.sum(0)

el, sh, c = np.zeros(X.shape), np.zeros(X.shape), np.zeros(X.shape)
for r in csv.DictReader(open(HERE + '/elevation.csv')):
    a, b = int((float(r['lat_south']) + .05 - S[0]) * 4), int((float(r['lon_west']) + .05 - W[0]) * 4)
    if 0 <= a < X.shape[0] and 0 <= b < X.shape[1]:
        el[a, b] += float(r['mean_elev_m']); sh[a, b] += float(r['land_share']); c[a, b] += 1
ok = land & (c >= 3)
elev = el / np.maximum(c, 1)

anyland = np.zeros(land.shape, bool)
for cc in ('EH', 'MA', 'MR', 'DZ', 'ML'):
    for r in BORDERS[cc]['rings']:
        anyland |= Path(r).contains_points(pts).reshape(X.shape)
sea0 = ~anyland
reach = np.zeros(sea0.shape, bool)
stack = [(i, j) for i in range(sea0.shape[0]) for j in (0, sea0.shape[1] - 1) if sea0[i, j]]
stack += [(i, j) for j in range(sea0.shape[1]) for i in (0, sea0.shape[0] - 1) if sea0[i, j]]
for i, j in stack:
    reach[i, j] = True
while stack:
    i, j = stack.pop()
    for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        a, b = i + di, j + dj
        if 0 <= a < sea0.shape[0] and 0 <= b < sea0.shape[1] and sea0[a, b] and not reach[a, b]:
            reach[a, b] = True; stack.append((a, b))
sea = reach
print('cells inside no outline', int(sea0.sum()), '| of those, sea connected to the box edge', int(sea.sum()))
near_sea = np.zeros(land.shape, bool); near_land = np.zeros(land.shape, bool)
near_sea[1:] |= sea[:-1]; near_sea[:-1] |= sea[1:]; near_sea[:, 1:] |= sea[:, :-1]; near_sea[:, :-1] |= sea[:, 1:]
near_land[1:] |= land[:-1]; near_land[:-1] |= land[1:]; near_land[:, 1:] |= land[:, :-1]; near_land[:, :-1] |= land[:, 1:]
coast = land & near_sea
coast_north = coast & (Y >= 25.0); coast_south = coast & ~coast_north
adj_sea = sea & near_land
sea_north = adj_sea & (Y >= 25.0); sea_south = adj_sea & ~sea_north
inland = land & ~coast
north = land & (Y >= 25.0); centre = land & (Y >= 23.0) & (Y < 25.0); south = land & (Y < 23.0)
deep = land & (Y < 22.0)
east_interior = inland & (X >= -12.0); west_inland = inland & (X < -12.0)
desert = inland & ok & (elev < 300)
plain = south & ~coast & ok & (elev < 300)
high = ok & (elev >= 300); high600 = ok & (elev >= 600)
lower = ok & (elev < 300)
ne_high = ok & (Y >= 25.0) & (X >= -12.0) & (elev >= 300)
print('land cells', int(land.sum()), '| with height known', int(ok.sum()), '| coast', int(coast.sum()),
      '(north', int(coast_north.sum()), 'south', int(coast_south.sum()), ') | adjacent sea', int(adj_sea.sum()),
      '| north of 25.0', int(north.sum()), '| centre', int(centre.sum()), '| south of 23.0', int(south.sum()),
      '| deep south', int(deep.sum()), '| eastern interior', int(east_interior.sum()),
      '| desert interior', int(desert.sum()), '| southern plain', int(plain.sum()))
print('high >=300 m', int(high.sum()), '| >=600 m', int(high600.sum()), '| north-east higher ground', int(ne_high.sum()))
print('overlap: coast and high', int((coast & high).sum()), '| north-east and high', int((ne_high & high).sum()),
      '| south and coast', int((south & coast).sum()), '| plain and desert', int((plain & desert).sum()),
      '| deep south and coast', int((deep & coast).sum()), '| north-east and north', int((ne_high & north).sum()))


def ratio_range(a, b, months=None):
    """Strokes per km2 in cells a against cells b: pooled ratio with storm-day, year and month ranges."""
    ka, kb = KM2[a].sum(), KM2[b].sum()
    sel = np.ones(len(days), bool) if months is None else np.isin(mo, list(months))
    A = n[sel][:, a].sum(1); B = n[sel][:, b].sum(1)
    da, db = A.sum() / ka / len(years), B.sum() / kb / len(years)
    r = (A.sum() / ka) / (B.sum() / kb) if B.sum() else float('nan')
    pick = RNG.multinomial(sel.sum(), np.full(sel.sum(), 1 / sel.sum()), 2000)
    den = pick @ B / kb; rr = (pick @ A / ka)[den > 0] / den[den > 0]
    dlo, dhi = np.percentile(rr, [2.5, 97.5]) if len(rr) else (float('nan'), float('nan'))
    ms = list(range(1, 13)) if months is None else list(months)
    Ay = GY[:, [m - 1 for m in ms]][..., a].sum(axis=(1, 2)); By = GY[:, [m - 1 for m in ms]][..., b].sum(axis=(1, 2))
    pick = RNG.multinomial(len(years), np.full(len(years), 1 / len(years)), 2000)
    den = pick @ By / kb; rr = (pick @ Ay / ka)[den > 0] / den[den > 0]
    ylo, yhi = np.percentile(rr, [2.5, 97.5]) if len(rr) else (float('nan'), float('nan'))
    Am = GY[:, [m - 1 for m in ms]][..., a].sum(axis=2).ravel(); Bm = GY[:, [m - 1 for m in ms]][..., b].sum(axis=2).ravel()
    pick = RNG.multinomial(len(Am), np.full(len(Am), 1 / len(Am)), 2000)
    den = pick @ Bm / kb; rr = (pick @ Am / ka)[den > 0] / den[den > 0]
    mlo, mhi = np.percentile(rr, [2.5, 97.5]) if len(rr) else (float('nan'), float('nan'))
    return da, db, r, dlo, dhi, ylo, yhi, mlo, mhi


def show(name, a, b, months=None):
    if not a.sum() or not b.sum():
        print(f'| {name} | {a.sum()} | - | {b.sum()} | - | - | - | - | - |'); return float('nan')
    da, db, r, dlo, dhi, ylo, yhi, mlo, mhi = ratio_range(a, b, months)
    print(f'| {name} | {a.sum()} | {da:.3f} | {b.sum()} | {db:.3f} | {r:.2f} | {dlo:.2f}-{dhi:.2f} | {ylo:.2f}-{yhi:.2f} | {mlo:.2f}-{mhi:.2f} |')
    return r


SEASONS = (('December to February', (12, 1, 2)), ('March to May', (3, 4, 5)),
           ('June to August', (6, 7, 8)), ('September to November', (9, 10, 11)))
print('| Cells | Cells | Strokes per km2 a year | Other cells | Strokes per km2 a year | Times the other cells | Range, storm days resampled | Range, years resampled | Range, months resampled |')
print('|---|---|---|---|---|---|---|---|---|')
show('**Coast, against the inland**', coast, inland)
show('Southern coast, against the inland', coast_south, inland)
show('**Coast land cells, against the adjacent sea**', coast, adj_sea)
show('Southern coast, against its adjacent sea', coast_south, sea_south)
for label, ms in SEASONS:
    show(f'Coast against inland, {label}', coast, inland, ms)
    show(f'Coast against adjacent sea, {label}', coast, adj_sea, ms)
    show(f'Southern coast against adjacent sea, {label}', coast_south, sea_south, ms)
show('**North, at least 25.0 N, against the rest**', north, land & ~north)
show('Centre, 23.0 to 25.0 N, against the rest', centre, land & ~centre)
show('South, under 23.0 N, against the rest', south, land & ~south)
show('Deep south, under 22.0 N, against the rest', deep, land & ~deep)
show('Deep south, against the rest of the south', deep, south & ~deep)
show('North against centre', north, centre)
show('Centre against south', centre, south)
show('North against south', north, south)
show('Eastern interior, against the western inland', east_interior, west_inland)
show('**Coast, against the desert interior**', coast, desert)
show('Southern coast, against the desert interior', coast_south, desert)
for label, ms in SEASONS:
    show(f'North against rest, {label}', north, land & ~north, ms)
    show(f'South against rest, {label}', south, land & ~south, ms)
    show(f'Coast against desert interior, {label}', coast, desert, ms)
bands = [('300 to 600 m', ok & (elev >= 300) & (elev < 600)),
         ('Under 100 m', ok & (elev < 100))]
low = ok & (elev >= 100) & (elev < 300)
for name, m in bands:
    show(f'{name}, against 100 to 300 m', m, low)
show('**At least 300 m, pooled, against under 300 m**', high, lower)
show('At least 600 m, pooled, against under 600 m', high600, ok & ~high600)
show('North-east higher ground, against the lower land', ne_high, lower)
show('North-east higher ground, against all the rest', ne_high, land & ~ne_high)
for label, ms in SEASONS:
    show(f'At least 300 m against lower, {label}', high, lower, ms)
    show(f'North-east higher ground against lower land, {label}', ne_high, lower, ms)
show('Southern plain, against the rest', plain, land & ~plain)
for label, ms in SEASONS:
    show(f'Southern plain against rest, {label}', plain, land & ~plain, ms)
    show(f'Deep south against rest of south, {label}', deep, south & ~deep, ms)

# Paired land-sea swap: each coast cell with its first sea neighbour, north, east, south, west.
def pairs(cells):
    out = []
    for i, j in zip(*cells.nonzero()):
        for di, dj in ((-1, 0), (0, 1), (1, 0), (0, -1)):
            a, b = i + di, j + dj
            if 0 <= a < sea.shape[0] and 0 <= b < sea.shape[1] and sea[a, b]:
                out.append(((i, j), (a, b))); break
    return out


for nm, cells in (('coast pooled', coast), ('southern coast', coast_south)):
    pr = pairs(cells)
    dl = np.array([total[i, j] / KM2[i, j] for (i, j), _ in pr]) / len(years)
    ds = np.array([total[i, j] / KM2[i, j] for _, (i, j) in pr]) / len(years)
    diff = dl - ds
    flips = (RNG.choice([-1, 1], size=(2000, len(pr))) * diff).mean(1)
    print(f'paired swap {nm}: {len(pr)} pairs | land busier in {(dl > ds).sum()}, sea busier in {(ds > dl).sum()}, '
          f'level in {(dl == ds).sum()} | mean land {dl.mean():.3f}, mean paired sea {ds.mean():.3f} strokes per km2 a year, '
          f'ratio of means {dl.mean() / ds.mean():.2f} | random-swap 95 % range of the mean difference '
          f'{np.percentile(flips, 2.5):.3f} to {np.percentile(flips, 97.5):.3f}, observed {diff.mean():.3f}, '
          f'swaps as large: {(np.abs(flips) >= abs(diff.mean())).sum()} of 2000')

# Sensitivity: period halves and regions, pooled ratios only.
MAIN = (('coast against inland', coast, inland), ('coast against sea', coast, adj_sea),
        ('southern coast against sea', coast_south, sea_south),
        ('north against rest', north, land & ~north), ('south against rest', south, land & ~south),
        ('coast against desert', coast, desert), ('high against lower', high, lower),
        ('north-east higher ground against lower', ne_high, lower),
        ('southern plain against rest', plain, land & ~plain),
        ('eastern interior against western inland', east_interior, west_inland))
for nm, a, b in MAIN:
    for lab, ys in (('2019-2022', range(0, 4)), ('2023-2025', range(4, 7))):
        A = GY[list(ys)][..., a].sum() / KM2[a].sum(); B = GY[list(ys)][..., b].sum() / KM2[b].sum()
        print(f'sensitivity {nm} {lab}: pooled {A / B:.2f}')
for nm, a, b in MAIN[:9]:
    for lab, reg in (('north, centre at least 25.0 N', Y >= 25.0), ('centre, 23.0 to 25.0 N', (Y >= 23.0) & (Y < 25.0)),
                     ('south, centre under 23.0 N', Y < 23.0), ('west, centre under 12.0 W', X < -12.0),
                     ('east, centre at least 12.0 W', X >= -12.0)):
        aa, bb = a & reg, b & reg
        if aa.sum() and bb.sum() and total[bb].sum():
            A = total[aa].sum() / KM2[aa].sum(); B = total[bb].sum() / KM2[bb].sum()
            print(f'sensitivity {nm} {lab}: pooled {A / B:.2f} | cells {int(aa.sum())} against {int(bb.sum())}')
# Pooled against mean of yearly ratios, and years above 1.
for nm, a, b in MAIN + (('southern coast against inland', coast_south, inland),
                        ('deep south against rest', deep, land & ~deep), ('deep south against rest of south', deep, south & ~deep),
                        ('centre against rest', centre, land & ~centre), ('north against south', north, south)):
    A = GY[..., a].sum(axis=(1, 2)) / KM2[a].sum()
    B = GY[..., b].sum(axis=(1, 2)) / KM2[b].sum()
    yr_ = A / np.maximum(B, 1e-12)
    print(f'{nm} cells {int(a.sum())} | pooled {A.sum() / B.sum():.2f} | mean of yearly ratios {yr_.mean():.2f} '
          f'| years above 1: {(yr_ > 1).sum()} of {len(years)} | yearly ratios ' + ' '.join(f'{v:.2f}' for v in yr_))


def dens(m):
    return total[m].sum() / KM2[m].sum()


def chance(name, feat):
    """Move the outline to every place it fits inside the country; sums by correlation."""
    real = dens(feat) / dens(land & ~feat)
    P = np.argwhere(feat); p0 = P.min(0); P = P - p0
    shape = np.zeros((P[:, 0].max() + 1, P[:, 1].max() + 1)); shape[P[:, 0], P[:, 1]] = 1

    def corr(A):
        full = (A.shape[0] + shape.shape[0], A.shape[1] + shape.shape[1])
        cc = np.fft.irfft2(np.fft.rfft2(A, s=full) * np.fft.rfft2(shape[::-1, ::-1], s=full), s=full)
        return cc[shape.shape[0] - 1:shape.shape[0] - 1 + A.shape[0] - shape.shape[0] + 1,
                  shape.shape[1] - 1:shape.shape[1] - 1 + A.shape[1] - shape.shape[1] + 1]
    strokes, area, inside = corr(total), corr(KM2), corr(land.astype(float))
    fits = inside > shape.sum() - 0.5
    fits[p0[0], p0[1]] = False
    rest = (total[land].sum() - strokes) / (KM2[land].sum() - area)
    R = (strokes[fits] / area[fits]) / rest[fits]
    if len(R) == 0:
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside Western Sahara'); return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % range {np.percentile(R, 2.5):.2f} to {np.percentile(R, 97.5):.2f}, maximum {R.max():.2f} | '
          f'as high as the real one: {(R >= real).sum()} | as low: {(R <= real).sum()}')


chance('north outline against the rest', north)
chance('south outline against the rest', south)
chance('coast outline against the rest', coast)
chance('north-east higher ground outline against the rest', ne_high)
chance('southern plain outline against the rest', plain)

ELEV_BANDS = [(2000, 1e9), (1500, 2000), (1000, 1500), (600, 1000), (300, 600), (100, 300), (0, 100), (-1e9, 0)]


def fake(name, feat, pool_mask, matched):
    real = dens(feat) / dens(land & ~feat)
    strata = []
    if matched in ('elevation', 'broad'):
        for lo_e, hi_e in (ELEV_BANDS if matched == 'elevation' else [(600, 1e9), (300, 600), (-1e9, 300)]):
            want = int((feat & ok & (elev >= lo_e) & (elev < hi_e)).sum())
            pool = np.argwhere(pool_mask & ok & (elev >= lo_e) & (elev < hi_e))
            if want:
                strata.append((want, pool[:, 0] * land.shape[1] + pool[:, 1]))
    else:
        pool = np.argwhere(pool_mask)
        strata = [(int(feat.sum()), pool[:, 0] * land.shape[1] + pool[:, 1])]
    tf, kf = total.ravel(), KM2.ravel()
    tot_land, area_land = total[land].sum(), KM2[land].sum()
    F = []
    for _ in range(2000):
        sel = np.concatenate([RNG.choice(pool, want, replace=False) for want, pool in strata])
        s, a = tf[sel].sum(), kf[sel].sum()
        F.append((s / a) / ((tot_land - s) / (area_land - a)))
    F = np.array(F)
    print(f'fake {name}: real {real:.2f} | 2000 sets: middle {np.median(F):.2f}, '
          f'95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
          f'maximum {F.max():.2f} | as high as the real one: {(F >= real).sum()} | as low: {(F <= real).sum()}')


fake('coast sets, from the inland land (the one coast cell has no height group, so unmatched)', coast, inland, None)
fake('higher grounds, from the cells under 300 m', high, lower, None)
fake('north-east higher ground sets, elevation matched, from all the land (they hold many of the highest cells)', ne_high, land, 'elevation')
fake('southern plain sets, elevation matched, from all the land', plain, land, 'elevation')

t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: centre {Y[k]:.3f} N, {X[k]:.3f} E, {t[k]:.3f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
k = np.unravel_index(np.where(land, t, 1e9).argmin(), t.shape)
print(f'quietest cell: centre {Y[k]:.3f} N, {X[k]:.3f} E, {t[k]:.3f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
for nm, m in (('coast', coast), ('southern coast', coast_south), ('inland', inland),
              ('adjacent sea', adj_sea), ('north', north), ('centre', centre), ('south', south),
              ('deep south', deep), ('eastern interior', east_interior), ('western inland', west_inland),
              ('desert interior', desert), ('southern plain', plain), ('high', high), ('north-east higher ground', ne_high), ('land', land)):
    cells = total[m]
    print(nm, 'cells', int(m.sum()), 'counted strokes', round(float(cells.sum())),
          'area km2', round(float(KM2[m].sum())), 'area share of land', round(float(KM2[m].sum() / KM2[land].sum()), 3),
          'strokes per km2 a year', round(float(cells.sum() / KM2[m].sum() / len(years)), 3),
          'mean elevation', round(float(elev[m].mean())) if m.sum() and m is not adj_sea else '-',
          'zero cells', int((cells < 0.5).sum()), 'cells under 100 strokes in 7 years', int((cells < 100).sum()),
          'median cell strokes', round(float(np.median(cells)), 1))
print('quarter-degree land cells', int(land.sum()), 'strokes', round(float(total[land].sum())), 'years', len(years),
      'days', len(days), days[0], 'to', days[-1])
print('strokes by calendar month %', [round(100 * float(n[mo == mm][:, land].sum() / total[land].sum()), 1) for mm in range(1, 13)])
print('strokes by year', [(y, round(float(n[yr == y][:, land].sum()))) for y in years])
print('strokes by latitude band %', [(f'{a}-{a + 1} N', round(100 * float(total[land & (Y >= a) & (Y < a + 1)].sum() / total[land].sum()), 1)) for a in range(20, 28)])
print('strokes by longitude band %', [(f'{a} to {a + 2}', round(100 * float(total[land & (X >= a) & (X < a + 2)].sum() / total[land].sum()), 1)) for a in range(-18, -8, 2)])
# Power framing, recomputed from the counted strokes above: what each group would hold
# at parity with its comparison ground, and at the matching ratio measured in a
# neighbour (Tunisia coast/desert 8.51 and high 2.69, Algeria coast/desert 5.66 and
# high 2.61, Libya coast/interior 8.63 and high 1.85, Morocco coast/desert 0.94 and
# high 3.02, Egypt coast/sea 0.62, Libya coast/sea 0.56, Tunisia coast/sea 0.97,
# Morocco coast/sea 0.95, all FLASHMAP 2019-2025 in their test.md).
for nm, a, b, ref, refname in (
        ('coast against desert interior', coast, desert, 8.51, "Tunisia's coast/desert"),
        ('coast against desert interior, Algeria ratio', coast, desert, 5.66, "Algeria's coast/desert"),
        ('coast against desert interior, Libya ratio', coast, desert, 8.63, "Libya's coast/interior"),
        ('coast against desert interior, Morocco ratio', coast, desert, 0.94, "Morocco's coast/desert"),
        ('higher ground against lower', high, lower, 2.69, "Tunisia's high ground"),
        ('higher ground against lower, Algeria ratio', high, lower, 2.61, "Algeria's high ground"),
        ('higher ground against lower, Libya ratio', high, lower, 1.85, "Libya's high ground"),
        ('higher ground against lower, Morocco ratio', high, lower, 3.02, "Morocco's high ground"),
        ('north-east higher ground against lower land', ne_high, lower, 3.02, "Morocco's high ground"),
        ('coast against adjacent sea', coast, adj_sea, 0.62, "Egypt's coast/sea"),
        ('coast against adjacent sea, Libya ratio', coast, adj_sea, 0.56, "Libya's coast/sea"),
        ('coast against adjacent sea, Tunisia ratio', coast, adj_sea, 0.97, "Tunisia's coast/sea"),
        ('coast against adjacent sea, Morocco ratio', coast, adj_sea, 0.95, "Morocco's coast/sea"),
        ('north against rest', north, land & ~north, 1.0, 'parity'),
        ('south against rest', south, land & ~south, 1.0, 'parity')):
    parity = dens(b) * KM2[a].sum()
    print(f'power {nm}: counted {round(float(total[a].sum()))} | at parity {round(float(parity))} '
          f'| at {refname} {ref}: {round(float(parity * ref))}')
# Quality forensics: busiest days, empty cells, odd against even years, and whether the
# daily counts show truncation (a cap such as 65535) or duplicated days.
day_tot = n[:, land].sum(1)
order = np.argsort(day_tot)[::-1]
print('forensics: days', len(days), '| days with no stroke in Western Sahara', int((day_tot == 0).sum()),
      '| share on the ten busiest days %', round(100 * float(day_tot[order[:10]].sum() / day_tot.sum()), 1),
      '| busiest day', days[order[0]], round(float(day_tot[order[0]])),
      '| largest cell-day in box', round(float(n.max())), '| negative counts', int((n < 0).sum()),
      '| non-integer counts', int((n != np.round(n)).sum()))
seen = {}
dups = 0; dup_max = 0
for k in range(len(days)):
    key = n[k, land].tobytes()
    if key in seen and day_tot[k] > 0:
        dups += 1; dup_max = max(dup_max, int(day_tot[k]))
    seen[key] = k
print('forensics: duplicated non-empty days in the Western Sahara cells', dups,
      '| most strokes on any duplicated day', dup_max)
odd = np.isin(yr, (2019, 2021, 2023, 2025))
a_, b_ = n[odd][:, land].sum(0) / KM2[land], n[~odd][:, land].sum(0) / KM2[land]
print('forensics: rank correlation, odd years against even years',
      round(float(np.corrcoef(a_.argsort().argsort(), b_.argsort().argsort())[0, 1]), 2),
      '| empty land cells', int((total[land] == 0).sum()), 'of', int(land.sum()))
