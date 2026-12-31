"""Liberia: does lightning prefer the coast, the south-eastern forest, the
Nimba and Lofa high ground, or Lake Piso and the towns?
Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the FLASHMAP file that fetch.py keeps)
The map data is FLASHMAP ground strokes per day on 0.25 degree cells (about 28 km
north-south and 27 to 28 km east-west over Liberia), 2019-2025, lat/lon read as
south-west cell corners. The test runs on those native quarter-degree cells, not
on the finer 0.1 degree grid.csv, whose blocks only share the same counts out:
nothing here can see a mast, a peak, a town or a lake shore itself, and the
minimum feature these cells can show is a region tens of kilometres wide. A cell
counts as Liberia if its centre is inside the repo border outline, taken exactly
as drawn (one ring of 139 points, 4.35 to 8.54 N, 11.51 to 7.40 W); no cell was
added by hand. Its height is the mean of the 0.1 degree cells of elevation.csv
whose centres lie in it (cells with fewer than three such cells are left out of
height groups).
Questions, all picked from the geography before any Liberia group figures were
looked at, boxes and thresholds fixed in advance:
(1) Coast and south against north: coast under 5.75 N, south inland 5.75-6.75 N,
south under 6.75 N, centre 6.75-7.5 N, north at least 7.5 N, far north at least
8.0 N, and west (west of 9.75 W), middle longitude and east (at least 8.75 W).
(2) The border strip (land cells with a non-Liberia neighbour) against the
interior, and the coast, north (Guinea), east (Ivory Coast) and west (Sierra
Leone) border strips separately. The border is plain geography here, not a
claim that a border draws lightning.
(3) High ground by elevation band, each band separate (under 100 m, 100-200,
200-300, 300-500, at least 500 m), pooled at least 300 m and at least 500 m,
the Mount Nimba country (7.25-8.0 N, 8.75-8.0 W, at least 300 m; Nimba, about
1,752 m, is the highest ground, on the Guinea and Ivory Coast borders), the Lofa
high ground (at least 7.75 N, west of 9.5 W, at least 300 m; the Wologizi range)
and the central high ground (6.5-7.75 N, 10.0-9.0 W, at least 300 m; the Bong
range country).
(4) The Sapo forest country in the south-east (5.0-5.75 N, 8.75-8.0 W) and Lake
Piso country (within 40 km of 6.72 N, 11.28 W); at 28 km cells these test forest
and lake country, not trees or open water.
(5) Monrovia, Buchanan, Harper, Gbarnga, Voinjama and Zwedru country (cells
within 40 km), as a town check at this coarse scale.
Method: each comparison is pooled and as a mean of yearly ratios, because
grouping can flip a result, with the years above 1 counted. Ranges (95 %) come
from resampling whole storm days (strokes arrive in storms, so single strokes
are not independent), and separately whole years and whole months, 2,000 times
each. Season splits (standard seasons; rainy May to October, monsoon June to
September, peak July to August, shoulder May and October, dry November to April -
Liberia has one long rainy season and a harmattan dry season, so these splits
are shown rather than a single season assumed), period halves and regional
splits are shown for the main comparisons. Chance: the Nimba, Lofa, Sapo, coast,
north, Lake Piso and town outlines are moved to every other place they fit
inside the country (95 % range and maximum reported separately, and how many
moved places are as extreme as the real one - many equally extreme moved places
mean the outline leans, not settles); fake high grounds are drawn from the lower
land, fake Nimba, Lofa, Sapo and Lake Piso sets are matched band by band on
elevation from all the land, and fake south and north sets are matched on broad
elevation bands from all the land. An outline too large to fit anywhere else is
stated rather than a range invented. Groups overlap (Nimba cells are high and
east cells, coast-border cells are coast cells); no two elevation bands overlap,
and overlaps are printed. Power framing recomputes, from the counted strokes,
what each group would hold at parity and at ratios measured in neighbours.
Quality forensics (busiest days, empty cells, odd against even years,
duplicates, the copied day and truncation) are printed last."""
import csv, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
RNG = np.random.default_rng(1)
CC = 'LR'

S, W, days, n = read(sys.argv[1])
X, Y = np.meshgrid(W + .125, S + .125)
pts = np.c_[X.ravel(), Y.ravel()]
land = np.zeros(X.shape, bool)
for r in BORDERS[CC]['rings']:
    land |= Path(r).contains_points(pts).reshape(X.shape)
KM2 = 27.8 ** 2 * np.cos(np.radians(Y))
years = sorted({d.year for d in days})
yr = np.array([d.year for d in days]); mo = np.array([d.month for d in days])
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

near_out = np.zeros(land.shape, bool)
near_out[1:] |= ~land[:-1]; near_out[:-1] |= ~land[1:]; near_out[:, 1:] |= ~land[:, :-1]; near_out[:, :-1] |= ~land[:, 1:]
border = land & near_out; interior = land & ~border
coast = land & (Y < 5.75); south_inland = land & (Y >= 5.75) & (Y < 6.75)
south = land & (Y < 6.75); centre = land & (Y >= 6.75) & (Y < 7.5)
north = land & (Y >= 7.5); far_north = land & (Y >= 8.0)
west = land & (X < -9.75); midlon = land & (X >= -9.75) & (X < -8.75); east = land & (X >= -8.75)
coast_border = border & (Y < 5.75); north_border = border & (Y >= 7.5)
east_border = border & (X >= -8.0); west_border = border & (X < -10.5)
high = ok & (elev >= 300); high500 = ok & (elev >= 500); lower = ok & (elev < 300)
nimba = ok & (Y >= 7.25) & (Y < 8.0) & (X >= -8.75) & (X < -8.0) & (elev >= 300)
lofa_high = ok & (Y >= 7.75) & (X < -9.5) & (elev >= 300)
central_high = ok & (Y >= 6.5) & (Y < 7.75) & (X >= -10.0) & (X < -9.0) & (elev >= 300)
sapo = land & (Y >= 5.0) & (Y < 5.75) & (X >= -8.75) & (X < -8.0)
def near(lat, lon, km):
    return land & (((Y - lat) * 111.2) ** 2 + ((X - lon) * 111.2 * np.cos(np.radians(lat))) ** 2 <= km ** 2)
piso = near(6.72, -11.28, 40)
monrovia = near(6.31, -10.81, 40); buchanan = near(5.88, -10.05, 40)
harper = near(4.38, -7.72, 40); gbarnga = near(7.0, -9.47, 40)
voinjama = near(8.42, -9.75, 40); zwedru = near(6.07, -8.13, 40)

print('land cells', int(land.sum()), '| with height known', int(ok.sum()), '| border', int(border.sum()),
      '| coast border', int(coast_border.sum()), '| interior', int(interior.sum()),
      '| coast', int(coast.sum()), '| south inland', int(south_inland.sum()),
      '| south', int(south.sum()), '| centre', int(centre.sum()), '| north', int(north.sum()),
      '| far north', int(far_north.sum()), '| west', int(west.sum()), '| east', int(east.sum()))
print('high >=300 m', int(high.sum()), '| >=500 m', int(high500.sum()), '| Nimba', int(nimba.sum()),
      '| Lofa high', int(lofa_high.sum()), '| central high', int(central_high.sum()),
      '| Sapo', int(sapo.sum()), '| Lake Piso', int(piso.sum()),
      '| Monrovia', int(monrovia.sum()), '| Buchanan', int(buchanan.sum()),
      '| Harper', int(harper.sum()), '| Gbarnga', int(gbarnga.sum()),
      '| Voinjama', int(voinjama.sum()), '| Zwedru', int(zwedru.sum()))
print('overlap: Nimba and high', int((nimba & high).sum()), '| coast border and coast', int((coast_border & coast).sum()),
      '| high and east', int((high & east).sum()), '| Sapo and coast', int((sapo & coast).sum()),
      '| north border and north', int((north_border & north).sum()))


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
           ('June to August', (6, 7, 8)), ('September to November', (9, 10, 11)),
           ('rainy May to October', (5, 6, 7, 8, 9, 10)),
           ('monsoon June to September', (6, 7, 8, 9)), ('peak July to August', (7, 8)),
           ('shoulder May and October', (5, 10)), ('dry November to April', (11, 12, 1, 2, 3, 4)))
print('| Cells | Cells | Strokes per km2 a year | Other cells | Strokes per km2 a year | Times the other cells | Range, storm days resampled | Range, years resampled | Range, months resampled |')
print('|---|---|---|---|---|---|---|---|---|')
show('**South under 6.75 N, against the rest**', south, land & ~south)
show('Coast under 5.75 N, against the rest', coast, land & ~coast)
show('South inland 5.75 to 6.75 N, against the rest', south_inland, land & ~south_inland)
show('Coast against south inland', coast, south_inland)
show('Centre 6.75 to 7.5 N, against the rest', centre, land & ~centre)
show('North at least 7.5 N, against the rest', north, land & ~north)
show('Far north at least 8.0 N, against the rest', far_north, land & ~far_north)
show('South against north', south, north)
show('Coast against north', coast, north)
show('South against centre', south, centre)
show('West west of 9.75 W, against the rest', west, land & ~west)
show('Middle longitude 9.75 to 8.75 W, against the rest', midlon, land & ~midlon)
show('East at least 8.75 W, against the rest', east, land & ~east)
show('West against east', west, east)
show('**Border strip, against the interior**', border, interior)
show('Coast border strip, against the interior', coast_border, interior)
show('Coast border strip, against the rest of the coast', coast_border, coast & ~coast_border)
show('North border strip, against the interior', north_border, interior)
show('East border strip, against the interior', east_border, interior)
show('West border strip, against the interior', west_border, interior)
for label, ms in SEASONS:
    show(f'South against rest, {label}', south, land & ~south, ms)
    show(f'North against rest, {label}', north, land & ~north, ms)
    show(f'Coast against south inland, {label}', coast, south_inland, ms)
bands = [('At least 500 m', ok & (elev >= 500)),
         ('300 to 500 m', ok & (elev >= 300) & (elev < 500)),
         ('200 to 300 m', ok & (elev >= 200) & (elev < 300)),
         ('100 to 200 m', ok & (elev >= 100) & (elev < 200)),
         ('Under 100 m', ok & (elev < 100))]
low = bands[-1][1]
for name, m in bands[:-1]:
    show(f'{name}, against under 100 m', m, low)
show('**At least 300 m, pooled, against under 300 m**', high, lower)
show('At least 500 m, pooled, against under 500 m', high500, ok & ~high500)
show('Mount Nimba country, against the lower land', nimba, lower)
show('Mount Nimba country, against the rest of the east', nimba, east & ~nimba)
show('Lofa high ground, against the lower land', lofa_high, lower)
show('Central high ground, against the lower land', central_high, lower)
for label, ms in SEASONS:
    show(f'At least 300 m against lower, {label}', high, lower, ms)
    show(f'Nimba against lower land, {label}', nimba, lower, ms)
show('**Sapo forest country, against the rest**', sapo, land & ~sapo)
show('Sapo, against the rest of the coast', sapo, coast & ~sapo)
show('Lake Piso country, against the rest', piso, land & ~piso)
show('Monrovia country, against the rest', monrovia, land & ~monrovia)
show('Buchanan country, against the rest', buchanan, land & ~buchanan)
show('Harper country, against the rest', harper, land & ~harper)
show('Gbarnga country, against the rest', gbarnga, land & ~gbarnga)
show('Voinjama country, against the rest', voinjama, land & ~voinjama)
show('Zwedru country, against the rest', zwedru, land & ~zwedru)
for label, ms in SEASONS:
    show(f'Sapo against rest, {label}', sapo, land & ~sapo, ms)
    show(f'Lake Piso against rest, {label}', piso, land & ~piso, ms)

MAIN = (('south against rest', south, land & ~south), ('coast against rest', coast, land & ~coast),
        ('coast against south inland', coast, south_inland),
        ('north against rest', north, land & ~north),
        ('far north against rest', far_north, land & ~far_north),
        ('south against north', south, north), ('border against interior', border, interior),
        ('coast border against interior', coast_border, interior),
        ('north border against interior', north_border, interior),
        ('high against lower', high, lower), ('high500 against under500', high500, ok & ~high500),
        ('Nimba against lower', nimba, lower),
        ('Nimba against rest of east', nimba, east & ~nimba),
        ('Lofa high against lower', lofa_high, lower),
        ('central high against lower', central_high, lower),
        ('Sapo against rest', sapo, land & ~sapo),
        ('Sapo against rest of coast', sapo, coast & ~sapo),
        ('Lake Piso against rest', piso, land & ~piso),
        ('Monrovia against rest', monrovia, land & ~monrovia),
        ('Buchanan against rest', buchanan, land & ~buchanan),
        ('Harper against rest', harper, land & ~harper),
        ('Gbarnga against rest', gbarnga, land & ~gbarnga),
        ('Voinjama against rest', voinjama, land & ~voinjama),
        ('Zwedru against rest', zwedru, land & ~zwedru),
        ('west against east', west, east))
for nm, a, b in MAIN:
    for lab, ys in (('2019-2022', range(0, 4)), ('2023-2025', range(4, 7))):
        A = GY[list(ys)][..., a].sum() / KM2[a].sum(); B = GY[list(ys)][..., b].sum() / KM2[b].sum()
        print(f'sensitivity {nm} {lab}: pooled {A / B:.2f}')
for nm, a, b in MAIN[:10]:
    for lab, reg in (('south, centre under 6.75 N', Y < 6.75), ('centre, centre 6.75 to 7.5 N', (Y >= 6.75) & (Y < 7.5)),
                     ('north, centre at least 7.5 N', Y >= 7.5), ('west, centre west of 9.75 W', X < -9.75),
                     ('east, centre at least 8.75 W', X >= -8.75)):
        aa, bb = a & reg, b & reg
        if aa.sum() and bb.sum() and total[bb].sum():
            A = total[aa].sum() / KM2[aa].sum(); B = total[bb].sum() / KM2[bb].sum()
            print(f'sensitivity {nm} {lab}: pooled {A / B:.2f} | cells {int(aa.sum())} against {int(bb.sum())}')
for nm, a, b in MAIN:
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
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside Liberia'); return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % range {np.percentile(R, 2.5):.2f} to {np.percentile(R, 97.5):.2f}, maximum {R.max():.2f}, '
          f'minimum {R.min():.2f} | as high as the real one: {(R >= real).sum()} | as low: {(R <= real).sum()}')


chance('Nimba outline against the rest', nimba)
chance('Lofa high outline against the rest', lofa_high)
chance('Sapo outline against the rest', sapo)
chance('coast outline against the rest', coast)
chance('north outline against the rest', north)
chance('south outline against the rest', south)
chance('Lake Piso outline against the rest', piso)
chance('Monrovia outline against the rest', monrovia)
chance('Harper outline against the rest', harper)
chance('high ground outline against the rest', high)

ELEV_BANDS = [(500, 1e9), (300, 500), (200, 300), (100, 200), (-1e9, 100)]
def fake(name, feat, pool_mask, matched):
    real = dens(feat) / dens(land & ~feat)
    strata = []
    if matched in ('elevation', 'broad'):
        for lo_e, hi_e in (ELEV_BANDS if matched == 'elevation' else [(300, 1e9), (200, 300), (-1e9, 200)]):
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


fake('high grounds, from the cells under 300 m', high, lower, None)
fake('Nimba sets, elevation matched, from all the land', nimba, land, 'elevation')
fake('Lofa sets, elevation matched, from all the land', lofa_high, land, 'elevation')
fake('Sapo sets, elevation matched, from all the land', sapo, land, 'elevation')
fake('Lake Piso sets, elevation matched, from all the land', piso, land, 'elevation')
fake('south sets, broad elevation matched, from all the land', south, land, 'broad')
fake('north sets, broad elevation matched, from all the land', north, land, 'broad')

t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: centre {Y[k]:.3f} N, {X[k]:.3f} E, {t[k]:.3f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
k = np.unravel_index(np.where(land, t, 1e9).argmin(), t.shape)
print(f'quietest cell: centre {Y[k]:.3f} N, {X[k]:.3f} E, {t[k]:.3f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
for nm, m in (('border', border), ('interior', interior), ('coast_border', coast_border),
              ('north_border', north_border), ('east_border', east_border), ('west_border', west_border),
              ('coast', coast), ('south_inland', south_inland), ('south', south),
              ('centre', centre), ('north', north), ('far_north', far_north),
              ('west', west), ('midlon', midlon), ('east', east), ('high', high), ('high500', high500),
              ('nimba', nimba), ('lofa_high', lofa_high), ('central_high', central_high),
              ('sapo', sapo), ('piso', piso), ('monrovia', monrovia), ('buchanan', buchanan),
              ('harper', harper), ('gbarnga', gbarnga), ('voinjama', voinjama), ('zwedru', zwedru),
              ('land', land)):
    cells = total[m]
    print(nm, 'cells', int(m.sum()), 'counted strokes', round(float(cells.sum())),
          'area km2', round(float(KM2[m].sum())), 'area share of land', round(float(KM2[m].sum() / KM2[land].sum()), 3),
          'strokes per km2 a year', round(float(cells.sum() / KM2[m].sum() / len(years)), 3),
          'mean elevation', round(float(elev[m].mean())),
          'zero cells', int((cells < 0.5).sum()), 'cells under 100 strokes in 7 years', int((cells < 100).sum()),
          'median cell strokes', round(float(np.median(cells)), 1))
print('quarter-degree land cells', int(land.sum()), 'strokes', round(float(total[land].sum())), 'years', len(years),
      'days', len(days), days[0], 'to', days[-1])
print('strokes by calendar month %', [round(100 * float(n[mo == mm][:, land].sum() / total[land].sum()), 1) for mm in range(1, 13)])
print('strokes by year', [(y, round(float(n[yr == y][:, land].sum()))) for y in years])
print('strokes by latitude band %', [(f'{a}-{a + 1} N', round(100 * float(total[land & (Y >= a) & (Y < a + 1)].sum() / total[land].sum()), 1)) for a in range(4, 9)])
print('strokes by longitude band %', [(f'{a} to {a + 1}', round(100 * float(total[land & (X >= a) & (X < a + 1)].sum() / total[land].sum()), 1)) for a in (-12, -11, -10, -9, -8)])
# Power framing, recomputed from the counted strokes above: what each group would
# hold at parity with its comparison ground, and at ratios measured next door
# (Ivory Coast coast under 6.0 N against the rest 1.30 and Tai forest country
# 1.41, Ghana north at least 8.5 N against the rest 1.13, Burkina Faso high
# ground at least 400 m against lower 1.62, Niger Air mountains against the land
# around 1.50, all FLASHMAP 2019-2025 in their test.md on main).
for nm, a, b, ref, refname in (
        ('south against rest', south, land & ~south, 1.30, "Ivory Coast's coast"),
        ('coast against rest', coast, land & ~coast, 1.30, "Ivory Coast's coast"),
        ('north against rest', north, land & ~north, 1.13, "Ghana's north"),
        ('high ground against lower', high, lower, 1.62, "Burkina Faso's high ground"),
        ('Nimba against lower land', nimba, lower, 1.50, "Niger's Air mountains"),
        ('Lofa high against lower land', lofa_high, lower, 1.50, "Niger's Air mountains"),
        ('Sapo against rest', sapo, land & ~sapo, 1.41, "Ivory Coast's Tai forest"),
        ('Lake Piso against rest', piso, land & ~piso, 1.0, 'parity'),
        ('Monrovia against rest', monrovia, land & ~monrovia, 1.0, 'parity'),
        ('coast border against interior', coast_border, interior, 1.0, 'parity')):
    parity = dens(b) * KM2[a].sum()
    print(f'power {nm}: counted {round(float(total[a].sum()))} | at parity {round(float(parity))} '
          f'| at {refname} {ref}: {round(float(parity * ref))}')
day_tot = n[:, land].sum(1)
order = np.argsort(day_tot)[::-1]
print('forensics: days', len(days), '| days with no stroke in Liberia', int((day_tot == 0).sum()),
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
print('forensics: duplicated non-empty days in the Liberia cells', dups,
      '| most strokes on any duplicated day', dup_max)
odd = np.isin(yr, (2019, 2021, 2023, 2025))
a_, b_ = n[odd][:, land].sum(0) / KM2[land], n[~odd][:, land].sum(0) / KM2[land]
copied = [k for k, d in enumerate(days) if str(d) in ('2022-10-01', '2022-10-02')]
print('forensics: FLASHMAP copied day 2022-10-02 repeats 2022-10-01 in the whole world file;',
      'in the Liberia cells that day holds', round(float(day_tot[copied[-1]])), 'strokes,',
      round(100 * float(day_tot[copied[-1]] / day_tot.sum()), 3), '% of the total,',
      'identical to the day before:', bool((n[copied[0], land] == n[copied[-1], land]).all()))
print('forensics: rank correlation, odd years against even years',
      round(float(np.corrcoef(a_.argsort().argsort(), b_.argsort().argsort())[0, 1]), 2),
      '| empty land cells', int((total[land] == 0).sum()), 'of', int(land.sum()))
