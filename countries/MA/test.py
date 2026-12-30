"""Morocco: does lightning prefer the Atlantic or Mediterranean coast, the Rif and Atlas high ground, or the Sahara south?
Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the FLASHMAP file that fetch.py keeps)
The map data is FLASHMAP ground strokes per day on 0.25 degree cells (about 28 km
north-south and 23 to 26 km east-west over Morocco as drawn), 2019-2025, lat/lon
read as south-west cell corners. The test runs on those native quarter-degree
cells, not on the finer 0.1 degree grid.csv, whose blocks only share the same
counts out: nothing here can see a mast, a peak or a town, and the minimum feature
these cells can show is a coast, a range or a desert region tens of kilometres
wide. A cell counts as Morocco if its centre is inside the repo border outline,
taken exactly as drawn: that outline (one ring, 21.42 to 35.93 N, 17.0 W to
1.07 W) includes most of Western Sahara, which the repo also draws as its own
overlapping EH outline; no cell was added by hand and the southernmost EH ground
south of the MA ring is not in this grid. Its height is the mean of the 0.1 degree
cells of elevation.csv whose centres lie in it (cells with fewer than three such
cells are left out of height groups).
Four questions, all picked from the geography before any Morocco group figures
were looked at, boxes and thresholds fixed in advance:
(1) The coast against the inland, and against the sea beside it. A coast cell is a
land cell with a sea cell among its four neighbours (sea is inside no country
outline that reaches this box - Morocco, Western Sahara, Algeria, Spain,
Mauritania and Mali - and connected to the edge of the box, so a sliver between
simplified rings is not sea); Mediterranean coast at centre at least 35.0 N and
at least 6.0 W, Atlantic coast the rest of the coast. Each coast cell is paired
with its first sea neighbour to the north, east, south or west, in that order;
the swap control flips each pair's land-minus-sea difference at random. The pooled
coast is also compared with all the adjacent sea cells, each once.
(2) The Sahara against the rest: land cells with centre south of 30.0 N, the deep
south south of 27.0 N, the centre 30.0-33.0 N and the north at least 33.0 N, the
desert interior (south of 30.0 N, not coast, mean elevation under 1000 m) and the
southern plain (the same under 600 m). The coast is also compared with the desert
interior, as in Tunisia, Algeria, Libya and Egypt.
(3) The high ground by elevation band, each band separate so a pooled figure
cannot hide where an effect lives, pooled at least 600 m, at least 1000 m and at
least 1500 m, and named ranges in boxes fixed in advance, each against the lower
land (mean elevation under 600 m) and pooled: the Rif (34.5-36.0 N, 6.0-2.0 W,
at least 600 m), the Middle Atlas (32.5-34.5 N, 6.5-3.5 W, at least 1000 m), the
High Atlas (30.5-32.5 N, 10.0-6.0 W, at least 1000 m), those two pooled as the
Atlas, the Anti-Atlas (29.0-30.75 N, 10.5-7.0 W, at least 600 m), and all four
named ranges pooled.
(4) The southern plain against the rest of the country, and the deep south
against the rest of the south, so the far desert inside the outline as drawn is
read separately from the Anti-Atlas foothills.
Method: each comparison is pooled and as a mean of yearly ratios, because grouping
can flip a result, with the years above 1 counted. The ranges (95 %) come from
resampling whole storm days (the daily data's own clusters: strokes arrive in
storms, so single strokes are not independent), and separately whole years and
whole months, 2,000 times each. Seasonal, period-half (2019-2022 against
2023-2025) and regional splits are shown for the main comparisons. Chance: the
Rif, High Atlas, Anti-Atlas, southern-plain, south and coast outlines are moved
to every other place they fit inside the country outline (95 % range and maximum
reported separately); fake coast sets are same-size sets drawn from the inland
land matched on broad elevation bands (under 300 m, 300-600 m, at least 600 m;
the inland holds too few under-100 m cells for finer matching), fake range, Atlas and High Atlas sets
from all the land (they hold the highest cells, so a matched set cannot be drawn
from outside them alone), fake high grounds from the cells under 600 m, and fake
southern-plain sets from all the land matched on the same broad bands (the rest
of the land holds too few low cells to match from). Each fake is
compared with the rest of the country in the same way as the real group. An
outline too large to fit anywhere else inside Morocco is stated rather than a
range invented, and the fake sets carry that control.
Groups overlap each other (range cells are high cells, plain cells are south
cells); no two elevation bands overlap, so no stroke is counted twice there, and
the overlaps are printed. Power framing at the end recomputes, from the counted
strokes, what each group would hold at parity and at the matching ratio measured
in Tunisia, Algeria, Libya, Egypt or Spain. Quality forensics (busiest days,
empty cells, odd against even years, duplicates and truncation in the daily
counts) are printed last."""
import csv, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
RNG = np.random.default_rng(1)
CC = 'MA'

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
for cc in ('MA', 'EH', 'DZ', 'ES', 'MR', 'ML'):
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
med_coast = coast & (Y >= 35.0) & (X >= -6.0); atl_coast = coast & ~med_coast
adj_sea = sea & near_land
med_sea = adj_sea & (Y >= 35.0) & (X >= -6.0); atl_sea = adj_sea & ~med_sea
inland = land & ~coast
south = land & (Y < 30.0); deep = land & (Y < 27.0)
centre = land & (Y >= 30.0) & (Y < 33.0); north = land & (Y >= 33.0)
desert = south & ~coast & ok & (elev < 1000)
plain = south & ~coast & ok & (elev < 600)
high = ok & (elev >= 600); high1000 = ok & (elev >= 1000); high1500 = ok & (elev >= 1500)
lower = ok & (elev < 600)
rif = ok & (Y >= 34.5) & (Y < 36.0) & (X >= -6.0) & (X < -2.0) & (elev >= 600)
middle_atlas = ok & (Y >= 32.5) & (Y < 34.5) & (X >= -6.5) & (X < -3.5) & (elev >= 1000)
high_atlas = ok & (Y >= 30.5) & (Y < 32.5) & (X >= -10.0) & (X < -6.0) & (elev >= 1000)
anti_atlas = ok & (Y >= 29.0) & (Y < 30.75) & (X >= -10.5) & (X < -7.0) & (elev >= 600)
atlas = middle_atlas | high_atlas
ranges = rif | atlas | anti_atlas
print('land cells', int(land.sum()), '| with height known', int(ok.sum()), '| coast', int(coast.sum()),
      '(Atlantic', int(atl_coast.sum()), 'Mediterranean', int(med_coast.sum()), ') | adjacent sea', int(adj_sea.sum()),
      '| south of 30.0', int(south.sum()), '| deep south', int(deep.sum()), '| centre', int(centre.sum()),
      '| north', int(north.sum()), '| desert interior', int(desert.sum()), '| southern plain', int(plain.sum()))
print('high >=600 m', int(high.sum()), '| >=1000 m', int(high1000.sum()), '| >=1500 m', int(high1500.sum()),
      '| Rif', int(rif.sum()), '| Middle Atlas', int(middle_atlas.sum()), '| High Atlas', int(high_atlas.sum()),
      '| Atlas pooled', int(atlas.sum()), '| Anti-Atlas', int(anti_atlas.sum()),
      '| ranges pooled', int(ranges.sum()))
print('overlap: coast and high', int((coast & high).sum()), '| ranges and high', int((ranges & high).sum()),
      '| south and coast', int((south & coast).sum()), '| plain and desert', int((plain & desert).sum()),
      '| deep south and coast', int((deep & coast).sum()), '| Atlas and north', int((atlas & north).sum()))


def ratio_range(a, b, months=None):
    """Strokes per km2 in cells a against cells b: pooled ratio with storm-day, year and month ranges."""
    ka, kb = KM2[a].sum(), KM2[b].sum()
    sel = np.ones(len(days), bool) if months is None else np.isin(mo, list(months))
    A = n[sel][:, a].sum(1); B = n[sel][:, b].sum(1)
    da, db = A.sum() / ka / len(years), B.sum() / kb / len(years)
    r = (A.sum() / ka) / (B.sum() / kb) if B.sum() else float('nan')
    pick = RNG.multinomial(sel.sum(), np.full(sel.sum(), 1 / sel.sum()), 2000)
    den = pick @ B / kb; rr = (pick @ A / ka)[den > 0] / den[den > 0]
    dlo, dhi = np.percentile(rr, [2.5, 97.5])
    ms = list(range(1, 13)) if months is None else list(months)
    Ay = GY[:, [m - 1 for m in ms]][..., a].sum(axis=(1, 2)); By = GY[:, [m - 1 for m in ms]][..., b].sum(axis=(1, 2))
    pick = RNG.multinomial(len(years), np.full(len(years), 1 / len(years)), 2000)
    den = pick @ By / kb; rr = (pick @ Ay / ka)[den > 0] / den[den > 0]
    ylo, yhi = np.percentile(rr, [2.5, 97.5])
    Am = GY[:, [m - 1 for m in ms]][..., a].sum(axis=2).ravel(); Bm = GY[:, [m - 1 for m in ms]][..., b].sum(axis=2).ravel()
    pick = RNG.multinomial(len(Am), np.full(len(Am), 1 / len(Am)), 2000)
    den = pick @ Bm / kb; rr = (pick @ Am / ka)[den > 0] / den[den > 0]
    mlo, mhi = np.percentile(rr, [2.5, 97.5])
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
show('Atlantic coast, against the inland', atl_coast, inland)
show('Mediterranean coast, against the inland', med_coast, inland)
show('**Coast land cells, against the adjacent sea**', coast, adj_sea)
show('Atlantic coast, against its adjacent sea', atl_coast, atl_sea)
show('Mediterranean coast, against its adjacent sea', med_coast, med_sea)
for label, ms in SEASONS:
    show(f'Coast against inland, {label}', coast, inland, ms)
    show(f'Coast against adjacent sea, {label}', coast, adj_sea, ms)
    show(f'Atlantic coast against adjacent sea, {label}', atl_coast, atl_sea, ms)
    show(f'Mediterranean coast against adjacent sea, {label}', med_coast, med_sea, ms)
show('**South of 30.0 N, against the rest**', south, land & ~south)
show('Deep south, south of 27.0 N, against the rest', deep, land & ~deep)
show('Deep south, against the rest of the south', deep, south & ~deep)
show('Centre, 30.0 to 33.0 N, against the rest', centre, land & ~centre)
show('North, at least 33.0 N, against the rest', north, land & ~north)
show('North against centre', north, centre)
show('Centre against south', centre, south)
show('**Coast, against the desert interior**', coast, desert)
show('Atlantic coast, against the desert interior', atl_coast, desert)
show('Mediterranean coast, against the desert interior', med_coast, desert)
for label, ms in SEASONS:
    show(f'South against rest, {label}', south, land & ~south, ms)
    show(f'Coast against desert interior, {label}', coast, desert, ms)
bands = [('At least 2000 m', ok & (elev >= 2000)),
         ('1500 to 2000 m', ok & (elev >= 1500) & (elev < 2000)),
         ('1000 to 1500 m', ok & (elev >= 1000) & (elev < 1500)),
         ('600 to 1000 m', ok & (elev >= 600) & (elev < 1000)),
         ('300 to 600 m', ok & (elev >= 300) & (elev < 600)),
         ('100 to 300 m', ok & (elev >= 100) & (elev < 300)),
         ('Under 100 m', ok & (elev < 100))]
low = bands[-1][1]
for name, m in bands[:-1]:
    show(f'{name}, against under 100 m', m, low)
show('**At least 600 m, pooled, against under 600 m**', high, lower)
show('At least 1000 m, pooled, against under 1000 m', high1000, ok & ~high1000)
show('At least 1500 m, pooled, against under 1500 m', high1500, ok & ~high1500)
show('Rif, against the lower land', rif, lower)
show('Middle Atlas, against the lower land', middle_atlas, lower)
show('High Atlas, against the lower land', high_atlas, lower)
show('**Atlas pooled, against the lower land**', atlas, lower)
show('Anti-Atlas, against the lower land', anti_atlas, lower)
show('Anti-Atlas, against the rest of the south', anti_atlas, south & ~anti_atlas)
show('**Named ranges pooled, against the lower land**', ranges, lower)
show('Named ranges pooled, against all the rest', ranges, land & ~ranges)
for label, ms in SEASONS:
    show(f'At least 600 m against lower, {label}', high, lower, ms)
    show(f'Atlas against lower land, {label}', atlas, lower, ms)
    show(f'Rif against lower land, {label}', rif, lower, ms)
    show(f'Anti-Atlas against lower land, {label}', anti_atlas, lower, ms)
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


for nm, cells in (('coast pooled', coast), ('Atlantic coast', atl_coast), ('Mediterranean coast', med_coast)):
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
        ('Atlantic coast against sea', atl_coast, atl_sea), ('Mediterranean coast against sea', med_coast, med_sea),
        ('south against rest', south, land & ~south), ('coast against desert', coast, desert),
        ('high against lower', high, lower), ('Atlas against lower', atlas, lower),
        ('ranges against lower', ranges, lower), ('Rif against lower', rif, lower),
        ('Anti-Atlas against lower', anti_atlas, lower), ('southern plain against rest', plain, land & ~plain))
for nm, a, b in MAIN:
    for lab, ys in (('2019-2022', range(0, 4)), ('2023-2025', range(4, 7))):
        A = GY[list(ys)][..., a].sum() / KM2[a].sum(); B = GY[list(ys)][..., b].sum() / KM2[b].sum()
        print(f'sensitivity {nm} {lab}: pooled {A / B:.2f}')
for nm, a, b in MAIN[:9]:
    for lab, reg in (('north, centre at least 33.0 N', Y >= 33.0), ('centre, 30.0 to 33.0 N', (Y >= 30.0) & (Y < 33.0)),
                     ('south, centre under 30.0 N', Y < 30.0), ('west, centre under 6.0 W', X < -6.0),
                     ('east, centre at least 6.0 W', X >= -6.0)):
        aa, bb = a & reg, b & reg
        if aa.sum() and bb.sum() and total[bb].sum():
            A = total[aa].sum() / KM2[aa].sum(); B = total[bb].sum() / KM2[bb].sum()
            print(f'sensitivity {nm} {lab}: pooled {A / B:.2f} | cells {int(aa.sum())} against {int(bb.sum())}')
# Pooled against mean of yearly ratios, and years above 1.
for nm, a, b in MAIN + (('Atlantic coast against inland', atl_coast, inland), ('Mediterranean coast against inland', med_coast, inland),
                        ('deep south against rest', deep, land & ~deep), ('deep south against rest of south', deep, south & ~deep),
                        ('Middle Atlas against lower', middle_atlas, lower), ('High Atlas against lower', high_atlas, lower),
                        ('Anti-Atlas against rest of south', anti_atlas, south & ~anti_atlas),
                        ('north against rest', north, land & ~north)):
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
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside Morocco'); return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % range {np.percentile(R, 2.5):.2f} to {np.percentile(R, 97.5):.2f}, maximum {R.max():.2f} | '
          f'as high as the real one: {(R >= real).sum()} | as low: {(R <= real).sum()}')


chance('Rif outline against the rest', rif)
chance('High Atlas outline against the rest', high_atlas)
chance('Anti-Atlas outline against the rest', anti_atlas)
chance('southern plain outline against the rest', plain)
chance('south outline against the rest', south)
chance('coast outline against the rest', coast)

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


fake('coast sets, broad elevation matched, from the inland land', coast, inland, 'broad')
fake('high grounds, from the cells under 600 m', high, lower, None)
fake('ranges sets, elevation matched, from all the land (they hold the highest cells)', ranges, land, 'elevation')
fake('Atlas sets, elevation matched, from all the land', atlas, land, 'elevation')
fake('High Atlas sets, elevation matched, from all the land (it holds the highest cells)', high_atlas, land, 'elevation')
fake('southern plain sets, broad elevation matched, from all the land', plain, land, 'broad')

t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: centre {Y[k]:.3f} N, {X[k]:.3f} E, {t[k]:.3f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
k = np.unravel_index(np.where(land, t, 1e9).argmin(), t.shape)
print(f'quietest cell: centre {Y[k]:.3f} N, {X[k]:.3f} E, {t[k]:.3f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
for nm, m in (('coast', coast), ('Atlantic coast', atl_coast), ('Mediterranean coast', med_coast), ('inland', inland),
              ('adjacent sea', adj_sea), ('south', south), ('deep south', deep), ('centre', centre), ('north', north),
              ('desert interior', desert), ('southern plain', plain), ('high', high), ('Rif', rif),
              ('Middle Atlas', middle_atlas), ('High Atlas', high_atlas), ('Atlas', atlas),
              ('Anti-Atlas', anti_atlas), ('ranges', ranges), ('land', land)):
    cells = total[m]
    print(nm, 'cells', int(m.sum()), 'counted strokes', round(float(cells.sum())),
          'area km2', round(float(KM2[m].sum())), 'area share of land', round(float(KM2[m].sum() / KM2[land].sum()), 3),
          'strokes per km2 a year', round(float(cells.sum() / KM2[m].sum() / len(years)), 3),
          'mean elevation', round(float(elev[m].mean())) if m is not adj_sea else '-',
          'zero cells', int((cells < 0.5).sum()), 'cells under 100 strokes in 7 years', int((cells < 100).sum()),
          'median cell strokes', round(float(np.median(cells)), 1))
print('quarter-degree land cells', int(land.sum()), 'strokes', round(float(total[land].sum())), 'years', len(years),
      'days', len(days), days[0], 'to', days[-1])
print('strokes by calendar month %', [round(100 * float(n[mo == mm][:, land].sum() / total[land].sum()), 1) for mm in range(1, 13)])
print('strokes by year', [(y, round(float(n[yr == y][:, land].sum()))) for y in years])
print('strokes by latitude band %', [(f'{a}-{a + 1} N', round(100 * float(total[land & (Y >= a) & (Y < a + 1)].sum() / total[land].sum()), 1)) for a in range(21, 36)])
print('strokes by longitude band %', [(f'{a} to {a + 2}', round(100 * float(total[land & (X >= a) & (X < a + 2)].sum() / total[land].sum()), 1)) for a in range(-18, 0, 2)])
# Power framing, recomputed from the counted strokes above: what each group would hold
# at parity with its comparison ground, and at the matching ratio measured in a
# neighbour (Tunisia coast/desert 8.51 and high 2.69, Algeria coast/desert 5.66,
# Atlas 5.03 and high 2.61, Libya coast/interior 8.63 and high 1.85, Egypt
# coast/sea 0.62, Libya coast/sea 0.56, Tunisia coast/sea 0.97, Spain pooled
# peaks 1.31, all FLASHMAP 2019-2025 in their test.md).
for nm, a, b, ref, refname in (
        ('coast against desert interior', coast, desert, 8.51, "Tunisia's coast/desert"),
        ('coast against desert interior, Algeria ratio', coast, desert, 5.66, "Algeria's coast/desert"),
        ('coast against desert interior, Libya ratio', coast, desert, 8.63, "Libya's coast/interior"),
        ('high ground against lower', high, lower, 2.69, "Tunisia's high ground"),
        ('high ground against lower, Algeria ratio', high, lower, 2.61, "Algeria's high ground"),
        ('high ground against lower, Libya ratio', high, lower, 1.85, "Libya's high ground"),
        ('named ranges against lower land', ranges, lower, 1.31, "Spain's pooled peaks"),
        ('Atlas against lower land', atlas, lower, 5.03, "Algeria's Atlas"),
        ('Atlas against lower land, Spain ratio', atlas, lower, 1.31, "Spain's pooled peaks"),
        ('coast against adjacent sea', coast, adj_sea, 0.62, "Egypt's coast/sea"),
        ('coast against adjacent sea, Libya ratio', coast, adj_sea, 0.56, "Libya's coast/sea"),
        ('coast against adjacent sea, Tunisia ratio', coast, adj_sea, 0.97, "Tunisia's coast/sea"),
        ('south against rest', south, land & ~south, 1.0, 'parity'),
        ('Anti-Atlas against lower land', anti_atlas, lower, 1.85, "Libya's high ground")):
    parity = dens(b) * KM2[a].sum()
    print(f'power {nm}: counted {round(float(total[a].sum()))} | at parity {round(float(parity))} '
          f'| at {refname} {ref}: {round(float(parity * ref))}')
# Quality forensics: busiest days, empty cells, odd against even years, and whether the
# daily counts show truncation (a cap such as 65535) or duplicated days.
day_tot = n[:, land].sum(1)
order = np.argsort(day_tot)[::-1]
print('forensics: days', len(days), '| days with no stroke in Morocco', int((day_tot == 0).sum()),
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
print('forensics: duplicated non-empty days in the Morocco cells', dups,
      '| most strokes on any duplicated day', dup_max)
odd = np.isin(yr, (2019, 2021, 2023, 2025))
a_, b_ = n[odd][:, land].sum(0) / KM2[land], n[~odd][:, land].sum(0) / KM2[land]
print('forensics: rank correlation, odd years against even years',
      round(float(np.corrcoef(a_.argsort().argsort(), b_.argsort().argsort())[0, 1]), 2),
      '| empty land cells', int((total[land] == 0).sum()), 'of', int(land.sum()))
