"""Egypt: does lightning prefer the Nile Delta and valley, the coasts, or the high ground?
Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the WGLC file that wglc.py keeps)
The data is a count per month and cell of about 9 km, so masts cannot be tested; the minimum
feature these cells can show is a delta, a valley strip tens of kilometres wide, a coast or a
mountain range. Three questions, all picked before any Egypt figures were looked at:
(1) The Nile Delta and valley against the Sahara desert. Delta cells are the land cells with
centres 30.05-31.65 N and 29.85-32.35 E. Valley cells are land cells south of the Delta whose
centre is within 0.25 degrees of longitude of the Nile centre line through Abu Simbel, Aswan,
Kom Ombo, Luxor, Qena, Sohag, Asyut, Minya, Beni Suef and Cairo (anchors below, straight
lines between them; the strip is about 50 km wide, far wider than the flooded valley, because
a cell is about 10 km). Sahara desert cells are the other inland land cells of mean elevation
under 1000 m: not Nile, not coast, not high ground. The Nile is also compared with all the
rest of the country, so the desert definition cannot hide anything.
(2) The Mediterranean and Red Sea coasts against the sea beside them, a paired land-sea
swap: a coast cell is an Egypt land cell with a sea cell among its four neighbours (sea is
outside every border outline that reaches this box: Egypt, Libya, Sudan, Israel, Palestine,
Jordan and Saudi Arabia), Mediterranean at centre latitude at least 30.8 N, Red Sea and its
gulfs below that. Each coast cell is paired with its first sea neighbour to the north, east,
south or west, in that order; the swap control flips each pair's land-minus-sea difference
at random. The pooled coast is also compared with all the adjacent sea cells, each once.
(3) The high ground (Sinai and the Red Sea hills) by elevation band, each band separate so
a pooled figure cannot hide where an effect lives, as in the other WGLC countries.
Method: the 0.1 degree cells of the grid are grouped by mean elevation (elevation.csv, from
the Copernicus DEM; see test.md). Each comparison is pooled and as a mean of yearly ratios,
because grouping can flip a result, with the years above 1 counted. The ranges (95 %) come
from resampling whole years, and separately whole months, 2,000 times: strokes arrive in
storms, so single strokes are not independent, and with monthly data the year and the month
are the clusters that can be resampled. That is the monthly-data adaptation of resampling
whole storm days. Seasonal, period-half and north/south splits are shown for the main
comparisons. Chance: the Delta outline and the valley outline are each moved to every other
place they fit inside the country outline (range and maximum reported separately); fake Nile
sets are same-size sets drawn from the non-Nile land matched band by band on elevation, and
separately on 2-degree latitude band (the two together leave too few low northern cells to
draw from, which is itself the Delta's geography); fake coast sets are drawn from the inland
land matched the same two ways; fake
high grounds are same-size sets drawn from the cells under 1000 m. Each fake is compared
with the rest of the country in the same way as the real group.
No two elevation bands overlap, so no stroke is counted twice there; the Nile, coast and
high groups do overlap each other, and that is stated in test.md."""
import csv, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from wglc import read
from wglc_grid import keep, regrid
RNG = np.random.default_rng(1)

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
total = G.sum(0)

# Sea and coast, from the border outlines that reach this box.
anyland = np.zeros(land.shape, bool)
for cc in ('EG', 'LY', 'SD', 'IL', 'PS', 'JO', 'SA'):
    for r in BORDERS[cc]['rings']:
        anyland |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()]).reshape(X.shape)
sea = ~anyland
near_sea = np.zeros(land.shape, bool); near_land = np.zeros(land.shape, bool)
near_sea[1:] |= sea[:-1]; near_sea[:-1] |= sea[1:]; near_sea[:, 1:] |= sea[:, :-1]; near_sea[:, :-1] |= sea[:, 1:]
near_land[1:] |= land[:-1]; near_land[:-1] |= land[1:]; near_land[:, 1:] |= land[:, :-1]; near_land[:, :-1] |= land[:, 1:]
coast = land & near_sea
med_coast = coast & (Y >= 30.8); red_coast = coast & (Y < 30.8)
adj_sea = sea & near_land
med_sea = adj_sea & (Y >= 30.8); red_sea = adj_sea & (Y < 30.8)

# The Nile, fixed in advance (see the docstring).
delta = land & (Y >= 30.05) & (Y <= 31.65) & (X >= 29.85) & (X <= 32.35)
ANCHORS = [(22.34, 31.63), (24.09, 32.90), (24.47, 32.95), (25.69, 32.64), (26.16, 32.72),
           (26.56, 31.69), (27.18, 31.18), (28.11, 30.75), (29.07, 31.10), (30.04, 31.24)]
nile_lon = np.interp(Y, [a[0] for a in ANCHORS], [a[1] for a in ANCHORS])
valley = land & (Y < 30.05) & (np.abs(X - nile_lon) <= 0.25)
nile = delta | valley
desert = land & ~nile & ~coast & (elev < 1000)
high = land & (elev >= 1000)
print('land cells', int(land.sum()), '| delta', int(delta.sum()), '| valley', int(valley.sum()),
      '| nile', int(nile.sum()), '| desert', int(desert.sum()), '| coast', int(coast.sum()),
      '(med', int(med_coast.sum()), 'red', int(red_coast.sum()), ') | adjacent sea', int(adj_sea.sum()),
      '(med', int(med_sea.sum()), 'red', int(red_sea.sum()), ') | high >=1000 m', int(high.sum()))
print('overlap: nile and coast', int((nile & coast).sum()), '| nile and high', int((nile & high).sum()),
      '| coast and high', int((coast & high).sum()))


def ratio_range(a, b, sel=slice(None)):
    """Strokes per km2 in cells a against cells b, with year- and month-resampled ranges."""
    A = GY[:, sel][..., a].sum(axis=(1, 2)); B = GY[:, sel][..., b].sum(axis=(1, 2))
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(len(years), np.full(len(years), 1 / len(years)), 2000)
    den = pick @ B / kb; r = (pick @ A / ka)[den > 0] / den[den > 0]
    lo, hi = np.percentile(r, [2.5, 97.5])
    ks = [k for k, (y, m) in enumerate(months) if isinstance(sel, slice) or (m - 1) in sel]
    Am = G[ks][:, a].sum(1); Bm = G[ks][:, b].sum(1)
    pick = RNG.multinomial(len(ks), np.full(len(ks), 1 / len(ks)), 2000)
    den = pick @ Bm / kb; r = (pick @ Am / ka)[den > 0] / den[den > 0]
    mlo, mhi = np.percentile(r, [2.5, 97.5])
    return (A.sum() / ka / len(years), B.sum() / kb / len(years),
            (A.sum() / ka) / (B.sum() / kb), lo, hi, mlo, mhi)


def show(name, a, b, sel=slice(None)):
    da, db, r, lo, hi, mlo, mhi = ratio_range(a, b, sel)
    print(f'| {name} | {a.sum()} | {da:.3f} | {b.sum()} | {db:.3f} | {r:.2f} | {lo:.2f}-{hi:.2f} | {mlo:.2f}-{mhi:.2f} |')
    return r


print('| Cells | Cells | Strokes per km2 a year | Other cells | Strokes per km2 a year | Times the other cells | Range, years resampled | Range, months resampled |')
print('|---|---|---|---|---|---|---|---|')
show('**Nile Delta and valley pooled, against Sahara desert**', nile, desert)
show('Nile Delta, against Sahara desert', delta, desert)
show('Nile valley strip, against Sahara desert', valley, desert)
show('Nile Delta and valley pooled, against all the rest', nile, land & ~nile)
for label, sel in (('December to February', [11, 0, 1]), ('March to May', [2, 3, 4]),
                   ('June to August', [5, 6, 7]), ('September to November', [8, 9, 10])):
    show(f'Nile pooled against desert, {label}', nile, desert, sel)
show('**Coast land cells, against the adjacent sea**', coast, adj_sea)
show('Mediterranean coast, against its adjacent sea', med_coast, med_sea)
show('Red Sea coast, against its adjacent sea', red_coast, red_sea)
for label, sel in (('December to February', [11, 0, 1]), ('March to May', [2, 3, 4]),
                   ('June to August', [5, 6, 7]), ('September to November', [8, 9, 10])):
    show(f'Mediterranean coast against its sea, {label}', med_coast, med_sea, sel)
    show(f'Red Sea coast against its sea, {label}', red_coast, red_sea, sel)
bands = [('At least 1000 m', land & (elev >= 1000)),
         ('600 to 1000 m', land & (elev >= 600) & (elev < 1000)),
         ('300 to 600 m', land & (elev >= 300) & (elev < 600)),
         ('100 to 300 m', land & (elev >= 100) & (elev < 300)),
         ('Under 100 m', land & (elev < 100))]
low = bands[-1][1]
for name, m in bands[:-1]:
    show(f'{name}, against under 100 m', m, low)
show('**At least 1000 m, pooled, against under 1000 m**', high, land & ~high)
h600 = land & (elev >= 600)
show('At least 600 m, pooled, against under 600 m', h600, land & ~h600)
for label, sel in (('December to February', [11, 0, 1]), ('March to May', [2, 3, 4]),
                   ('June to August', [5, 6, 7]), ('September to November', [8, 9, 10])):
    show(f'At least 1000 m against lower, {label}', high, land & ~high, sel)

# Paired land-sea swap: each coast cell with its first sea neighbour, north, east, south, west.
def pairs(cells):
    out = []
    for i, j in zip(*cells.nonzero()):
        for di, dj in ((-1, 0), (0, 1), (1, 0), (0, -1)):
            a, b = i + di, j + dj
            if 0 <= a < sea.shape[0] and 0 <= b < sea.shape[1] and sea[a, b]:
                out.append(((i, j), (a, b))); break
    return out


for nm, cells in (('coast pooled', coast), ('Mediterranean coast', med_coast), ('Red Sea coast', red_coast)):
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

# Sensitivity: period halves and north/south, pooled ratios only.
for nm, a, b in (('nile against desert', nile, desert), ('coast against sea', coast, adj_sea),
                 ('high against lower', high, land & ~high)):
    for lab, ys in (('2010-2017', range(0, 8)), ('2018-2025', range(8, 16))):
        A = GY[list(ys)][..., a].sum() / KM2[a].sum(); B = GY[list(ys)][..., b].sum() / KM2[b].sum()
        print(f'sensitivity {nm} {lab}: pooled {A / B:.2f}')
for nm, a, b in (('nile against desert', nile, desert), ('high against lower', high, land & ~high),
                 ('coast against sea', coast, adj_sea)):
    for lab, reg in (('north, centre at least 28 N', Y >= 28), ('south, centre under 28 N', Y < 28)):
        aa, bb = a & reg, b & reg
        if aa.sum() and bb.sum():
            A = GY[..., aa].sum() / KM2[aa].sum(); B = GY[..., bb].sum() / KM2[bb].sum()
            print(f'sensitivity {nm} {lab}: pooled {A / B:.2f} | cells {int(aa.sum())} against {int(bb.sum())}')
# Pooled against mean of yearly ratios, and years above 1.
for nm, a, b in (('nile against desert', nile, desert), ('delta against desert', delta, desert),
                 ('valley against desert', valley, desert), ('coast against sea', coast, adj_sea),
                 ('med coast against sea', med_coast, med_sea), ('red coast against sea', red_coast, red_sea),
                 ('high against lower', high, land & ~high)):
    A = GY[..., a].sum(axis=(1, 2)) / KM2[a].sum()
    B = GY[..., b].sum(axis=(1, 2)) / KM2[b].sum()
    yr = A / np.maximum(B, 1e-12)
    print(f'{nm} cells {int(a.sum())} | pooled {A.sum() / B.sum():.2f} | mean of yearly ratios {yr.mean():.2f} '
          f'| years above 1: {(yr > 1).sum()} of {len(years)} | yearly ratios ' + ' '.join(f'{v:.2f}' for v in yr))


def dens(m):
    return total[m].sum() / KM2[m].sum()


def chance(name, feat):
    """Move the outline to every place it fits inside the country; sums by correlation."""
    real = dens(feat) / dens(land & ~feat)
    P = np.argwhere(feat); p0 = P.min(0); P = P - p0
    shape = np.zeros((P[:, 0].max() + 1, P[:, 1].max() + 1)); shape[P[:, 0], P[:, 1]] = 1

    def corr(A):
        full = (A.shape[0] + shape.shape[0], A.shape[1] + shape.shape[1])
        c = np.fft.irfft2(np.fft.rfft2(A, s=full) * np.fft.rfft2(shape[::-1, ::-1], s=full), s=full)
        return c[shape.shape[0] - 1:shape.shape[0] - 1 + A.shape[0] - shape.shape[0] + 1,
                 shape.shape[1] - 1:shape.shape[1] - 1 + A.shape[1] - shape.shape[1] + 1]
    strokes, area, inside = corr(total), corr(KM2), corr(land.astype(float))
    fits = inside > shape.sum() - 0.5
    fits[p0[0], p0[1]] = False
    rest = (total[land].sum() - strokes) / (KM2[land].sum() - area)
    R = (strokes[fits] / area[fits]) / rest[fits]
    if len(R) == 0:
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside Egypt'); return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % range {np.percentile(R, 2.5):.2f} to {np.percentile(R, 97.5):.2f}, maximum {R.max():.2f} | '
          f'as high as the real one: {(R >= real).sum()}')


chance('Delta outline against the rest', delta)
chance('valley outline against the rest', valley)
chance('Nile pooled outline against the rest', nile)

# Fake sets, matched on elevation band and 2-degree latitude band where stated.
ELEV_BANDS = [(1000, 1e9), (600, 1000), (300, 600), (100, 300), (0, 100), (-1e9, 0)]


def fake(name, feat, pool_mask, matched):
    real = dens(feat) / dens(land & ~feat)
    strata = []
    if matched == 'elevation':
        for lo_e, hi_e in ELEV_BANDS:
            want = int((feat & (elev >= lo_e) & (elev < hi_e)).sum())
            pool = np.argwhere(pool_mask & (elev >= lo_e) & (elev < hi_e))
            if want:
                strata.append((want, pool[:, 0] * land.shape[1] + pool[:, 1]))
    elif matched == 'latitude':
        for lat0 in range(22, 32, 2):
            want = int((feat & (Y >= lat0) & (Y < lat0 + 2)).sum())
            pool = np.argwhere(pool_mask & (Y >= lat0) & (Y < lat0 + 2))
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
          f'maximum {F.max():.2f} | as high as the real one: {(F >= real).sum()}')


fake('Nile sets, elevation matched, from the non-Nile land', nile, land & ~nile, 'elevation')
fake('Nile sets, latitude matched, from the non-Nile land', nile, land & ~nile, 'latitude')
fake('Delta sets, elevation matched, from the non-Delta land', delta, land & ~delta, 'elevation')
fake('Delta sets, latitude matched, from the non-Delta land', delta, land & ~delta, 'latitude')
fake('coast sets, elevation matched, from the inland land', coast, land & ~coast, 'elevation')
fake('coast sets, latitude matched, from the inland land', coast, land & ~coast, 'latitude')
fake('high grounds, from the cells under 1000 m', high, land & (elev < 1000), None)
fake('desert patches the size of the Delta, from the desert', delta, desert, None)

t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: centre {Y[k]:.2f} N, {X[k]:.2f} E, {t[k]:.3f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
for nm, m in (('nile', nile), ('delta', delta), ('valley', valley), ('desert', desert),
              ('coast', coast), ('med coast', med_coast), ('red coast', red_coast),
              ('adjacent sea', adj_sea), ('high', high), ('land', land)):
    cells = total[m]
    print(nm, 'cells', int(m.sum()), 'counted strokes', round(float(cells.sum())),
          'area km2', round(float(KM2[m].sum())), 'area share of land', round(float(KM2[m].sum() / KM2[land].sum()), 3),
          'strokes per km2 a year', round(float(cells.sum() / KM2[m].sum() / len(years)), 3),
          'mean elevation', round(float(elev[m].mean())) if m is not adj_sea else '-',
          'zero cells', int((cells < 0.5).sum()), 'cells under 10 strokes in 16 years', int((cells < 10).sum()),
          'median cell strokes', round(float(np.median(cells)), 1))
print('grid cells with strokes', int((land & (total >= 0.5)).sum()), 'of', int(land.sum()),
      'centre-inside cells | unrounded strokes', round(float(total[land].sum())), 'years', len(years))
print('strokes by calendar month %', [round(100 * float(G[[k for k, (y, m) in enumerate(months) if m == mm]][:, land].sum() / total[land].sum()), 1) for mm in range(1, 13)])
print('strokes by year', [(y, round(float(G[[k for k, (yy, m) in enumerate(months) if yy == y]][:, land].sum()))) for y in years])
print('strokes by latitude band %', [(f'{a}-{a + 2} N', round(100 * float(total[land & (Y >= a) & (Y < a + 2)].sum() / total[land].sum()), 1)) for a in range(22, 32, 2)])
