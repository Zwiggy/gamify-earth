"""Nigeria: does lightning prefer the wet coast and Niger Delta, the Middle Belt,
the Jos and Mambilla/Adamawa highlands, or the Sahel far north?
Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the FLASHMAP file that fetch.py keeps)
The map data is FLASHMAP ground strokes per day on 0.25 degree cells (about 28 km
north-south and 27 to 28 km east-west over Nigeria), 2019-2025, lat/lon read as
south-west cell corners. The test runs on those native quarter-degree cells, not
on the finer 0.1 degree grid.csv, whose blocks only share the same counts out:
nothing here can see a mast, a peak, a town or a single delta creek, and the
minimum feature these cells can show is a region tens of kilometres wide. A cell
counts as Nigeria if its centre is inside the repo border outline, taken exactly
as drawn (two rings, 357 and 7 points, 4.28 to 13.87 N, 2.69 to 14.63 E; the
small ring is the island by Bonny on the delta coast); no cell was added by hand. Its
height is the mean of the 0.1 degree cells of elevation.csv whose centres lie
in it (cells with fewer than three such cells are left out of height groups).
Questions, all picked from the geography before any Nigeria group figures were
looked at, boxes and thresholds fixed in advance:
(1) Coast and south against north: coast south of 6.5 N, south inland
6.5-8.5 N, south under 8.5 N, Middle Belt 8.5-10.5 N, north 10.5-12.0 N,
Sahel far north at least 12.0 N, and west (west of 6.0 E), middle longitude
and east (at least 10.0 E) thirds.
(2) The border strip (land cells with a non-Nigeria neighbour) against the
interior, the coast border strip (border cells south of 7.0 N) against the
interior and against the rest of the south, and the north border strip.
(3) High ground by elevation band, each band separate (under 200 m, 200-400,
400-700, 700-1000, at least 1000 m), pooled at least 700 m and at least
1000 m, the Jos Plateau country (8.75-10.25 N, 8.5-10.0 E, at least 700 m;
much of the plateau lies above 1,200 m), the Mambilla/Adamawa highlands
(6.5-9.5 N, 10.5-13.5 E, at least 700 m; Chappal Waddi, about 2,419 m, is
Nigeria's highest point), and the eastern highlands (south of 11.0 N, east
of 9.0 E, at least 700 m).
(4) The Niger Delta box (4.25-6.5 N, 5.0-7.5 E) and Lagos coast country
(cells within 45 km of 6.45 N, 3.40 E), each against the rest and against
the rest of the coast south; the Niger-Benue confluence country at Lokoja
(within 45 km of 7.80 N, 6.74 E); and the Lake Chad shore country (within
75 km of 13.00 N, 14.20 E; at 28 km cells this tests the shore country and
the old lake bed, not the open water, which lies mostly outside Nigeria).
(5) Abuja and Kano country (cells within 40 km), as a city check at this
coarse scale.
Method: each comparison is pooled and as a mean of yearly ratios, because
grouping can flip a result, with the years above 1 counted. Ranges (95 %) come
from resampling whole storm days (strokes arrive in storms, so single strokes
are not independent), and separately whole years and whole months, 2,000 times
each. Monsoon splits (June-September, peak July-August, shoulder May and
October, dry November-April), standard seasons, period halves and regional
splits are shown for the main comparisons. Chance: the Jos, Mambilla/Adamawa,
delta, coast south, far north, Lake Chad and city outlines are moved to every
other place they fit inside the country (95 % range and maximum reported
separately); fake high grounds are drawn from the lower land, fake Jos,
Mambilla/Adamawa, delta and Lake Chad sets are matched band by band on
elevation from all the land, and fake south and far-north sets are matched on
elevation from the rest of the land. An outline too large to fit anywhere else
is stated rather than a range invented. Groups overlap (Jos cells are high
and Middle Belt cells); no two elevation bands overlap, and overlaps are
printed. Power framing recomputes, from the counted strokes, what each group
would hold at parity and at ratios measured in Burkina Faso and Niger.
Quality forensics (busiest days, empty cells, odd against even years,
duplicates and truncation) are printed last."""
import csv, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
RNG = np.random.default_rng(1)
CC = 'NG'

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


near_out = np.zeros(land.shape, bool)
near_out[1:] |= ~land[:-1]; near_out[:-1] |= ~land[1:]; near_out[:, 1:] |= ~land[:, :-1]; near_out[:, :-1] |= ~land[:, 1:]
border = land & near_out; interior = land & ~border
coast_border = border & (Y < 7.0); north_border = border & (Y >= 12.0)
coast_south = land & (Y < 6.5); south_inland = land & (Y >= 6.5) & (Y < 8.5)
south = land & (Y < 8.5); middle = land & (Y >= 8.5) & (Y < 10.5)
north = land & (Y >= 10.5) & (Y < 12.0); far_north = land & (Y >= 12.0); north_all = land & (Y >= 10.5)
west = land & (X < 6.0); midlon = land & (X >= 6.0) & (X < 10.0); east = land & (X >= 10.0)
high = ok & (elev >= 700); high1000 = ok & (elev >= 1000); lower = ok & (elev < 700)
jos = ok & (Y >= 8.75) & (Y < 10.25) & (X >= 8.5) & (X < 10.0) & (elev >= 700)
mambilla = ok & (Y >= 6.5) & (Y < 9.5) & (X >= 10.5) & (X < 13.5) & (elev >= 700)
eastern_high = ok & (Y >= 6.0) & (Y < 11.0) & (X >= 9.0) & (elev >= 700)
delta = land & (Y >= 4.25) & (Y < 6.5) & (X >= 5.0) & (X < 7.5)
def near(lat, lon, km):
    return land & (((Y - lat) * 111.2) ** 2 + ((X - lon) * 111.2 * np.cos(np.radians(lat))) ** 2 <= km ** 2)
lagos = near(6.45, 3.40, 45); confluence = near(7.80, 6.74, 45)
lake_chad = near(13.00, 14.20, 75)
abuja = near(9.06, 7.49, 40); kano = near(12.00, 8.52, 40)

print('land cells', int(land.sum()), '| with height known', int(ok.sum()), '| border', int(border.sum()),
      '| coast border', int(coast_border.sum()), '| interior', int(interior.sum()),
      '| coast south', int(coast_south.sum()), '| south inland', int(south_inland.sum()),
      '| south', int(south.sum()), '| middle', int(middle.sum()), '| north', int(north.sum()),
      '| far north', int(far_north.sum()), '| west', int(west.sum()), '| east', int(east.sum()))
print('high >=700 m', int(high.sum()), '| >=1000 m', int(high1000.sum()), '| Jos', int(jos.sum()),
      '| Mambilla/Adamawa', int(mambilla.sum()), '| eastern high', int(eastern_high.sum()),
      '| delta', int(delta.sum()), '| Lagos', int(lagos.sum()), '| confluence', int(confluence.sum()),
      '| Lake Chad shore', int(lake_chad.sum()), '| Abuja', int(abuja.sum()), '| Kano', int(kano.sum()))
print('overlap: Jos and high', int((jos & high).sum()), '| Mambilla and high', int((mambilla & high).sum()),
      '| delta and coast south', int((delta & coast_south).sum()), '| coast border and south', int((coast_border & south).sum()),
      '| high and north_all', int((high & north_all).sum()), '| delta and high', int((delta & high).sum()))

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
           ('monsoon June to September', (6, 7, 8, 9)), ('peak July to August', (7, 8)),
           ('shoulder May and October', (5, 10)), ('dry November to April', (11, 12, 1, 2, 3, 4)))
print('| Cells | Cells | Strokes per km2 a year | Other cells | Strokes per km2 a year | Times the other cells | Range, storm days resampled | Range, years resampled | Range, months resampled |')
print('|---|---|---|---|---|---|---|---|---|')
show('**South under 8.5 N, against the rest**', south, land & ~south)
show('Coast south under 6.5 N, against the rest', coast_south, land & ~coast_south)
show('South inland 6.5 to 8.5 N, against the rest', south_inland, land & ~south_inland)
show('Coast south against south inland', coast_south, south_inland)
show('Middle Belt 8.5 to 10.5 N, against the rest', middle, land & ~middle)
show('North 10.5 to 12.0 N, against the rest', north, land & ~north)
show('**Sahel far north at least 12.0 N, against the rest**', far_north, land & ~far_north)
show('South against far north', south, far_north)
show('South against north all at least 10.5 N', south, north_all)
show('Middle Belt against far north', middle, far_north)
show('South against Middle Belt', south, middle)
show('West west of 6.0 E, against the rest', west, land & ~west)
show('Middle longitude 6.0 to 10.0 E, against the rest', midlon, land & ~midlon)
show('East at least 10.0 E, against the rest', east, land & ~east)
show('West against east', west, east)
show('**Border strip, against the interior**', border, interior)
show('Coast border strip, against the interior', coast_border, interior)
show('Coast border strip, against the rest of the south', coast_border, south & ~coast_border)
show('North border strip, against the interior', north_border, interior)
for label, ms in SEASONS:
    show(f'South against rest, {label}', south, land & ~south, ms)
    show(f'Far north against rest, {label}', far_north, land & ~far_north, ms)
    show(f'Coast south against south inland, {label}', coast_south, south_inland, ms)
bands = [('At least 1000 m', ok & (elev >= 1000)),
         ('700 to 1000 m', ok & (elev >= 700) & (elev < 1000)),
         ('400 to 700 m', ok & (elev >= 400) & (elev < 700)),
         ('200 to 400 m', ok & (elev >= 200) & (elev < 400)),
         ('Under 200 m', ok & (elev < 200))]
low = bands[-1][1]
for name, m in bands[:-1]:
    show(f'{name}, against under 200 m', m, low)
show('**At least 700 m, pooled, against under 700 m**', high, lower)
show('At least 1000 m, pooled, against under 1000 m', high1000, ok & ~high1000)
show('Jos Plateau country, against the lower land', jos, lower)
show('Jos, against the rest of the Middle Belt', jos, middle & ~jos)
show('Mambilla/Adamawa highlands, against the lower land', mambilla, lower)
show('Mambilla/Adamawa, against the rest of the east', mambilla, east & ~mambilla)
show('Eastern highlands, against the lower land', eastern_high, lower)
for label, ms in SEASONS:
    show(f'At least 700 m against lower, {label}', high, lower, ms)
    show(f'Jos against lower land, {label}', jos, lower, ms)
    show(f'Mambilla/Adamawa against lower land, {label}', mambilla, lower, ms)
show('**Niger Delta box, against the rest**', delta, land & ~delta)
show('Niger Delta, against the rest of the coast south', delta, coast_south & ~delta)
show('Lagos coast country, against the rest', lagos, land & ~lagos)
show('Lagos, against the rest of the coast south', lagos, coast_south & ~lagos)
show('Niger-Benue confluence country, against the rest', confluence, land & ~confluence)
show('Confluence, against the rest of the south', confluence, south & ~confluence)
show('**Lake Chad shore country, against the rest**', lake_chad, land & ~lake_chad)
show('Lake Chad shore, against the rest of the far north', lake_chad, far_north & ~lake_chad)
for label, ms in SEASONS:
    show(f'Delta against rest, {label}', delta, land & ~delta, ms)
    show(f'Lake Chad shore against rest, {label}', lake_chad, land & ~lake_chad, ms)
show('Abuja country, against the rest', abuja, land & ~abuja)
show('Kano country, against the rest', kano, land & ~kano)

MAIN = (('south against rest', south, land & ~south), ('coast south against rest', coast_south, land & ~coast_south),
        ('coast south against south inland', coast_south, south_inland),
        ('far north against rest', far_north, land & ~far_north),
        ('south against far north', south, far_north), ('border against interior', border, interior),
        ('coast border against interior', coast_border, interior),
        ('high against lower', high, lower), ('Jos against lower', jos, lower),
        ('Jos against rest of Middle Belt', jos, middle & ~jos),
        ('Mambilla/Adamawa against lower', mambilla, lower),
        ('delta against rest', delta, land & ~delta),
        ('delta against rest of coast south', delta, coast_south & ~delta),
        ('Lagos against rest', lagos, land & ~lagos),
        ('confluence against rest', confluence, land & ~confluence),
        ('Lake Chad shore against rest', lake_chad, land & ~lake_chad),
        ('Lake Chad shore against rest of far north', lake_chad, far_north & ~lake_chad),
        ('west against east', west, east), ('Abuja against rest', abuja, land & ~abuja),
        ('Kano against rest', kano, land & ~kano))
for nm, a, b in MAIN:
    for lab, ys in (('2019-2022', range(0, 4)), ('2023-2025', range(4, 7))):
        A = GY[list(ys)][..., a].sum() / KM2[a].sum(); B = GY[list(ys)][..., b].sum() / KM2[b].sum()
        print(f'sensitivity {nm} {lab}: pooled {A / B:.2f}')
for nm, a, b in MAIN[:10]:
    for lab, reg in (('south, centre under 8.5 N', Y < 8.5), ('middle, centre 8.5 to 10.5 N', (Y >= 8.5) & (Y < 10.5)),
                     ('north, centre at least 10.5 N', Y >= 10.5), ('west, centre under 6.0 E', X < 6.0),
                     ('east, centre at least 10.0 E', X >= 10.0)):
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
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside Nigeria'); return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % range {np.percentile(R, 2.5):.2f} to {np.percentile(R, 97.5):.2f}, maximum {R.max():.2f} | '
          f'as high as the real one: {(R >= real).sum()} | as low: {(R <= real).sum()}')


chance('Jos outline against the rest', jos)
chance('Mambilla/Adamawa outline against the rest', mambilla)
chance('delta outline against the rest', delta)
chance('coast south outline against the rest', coast_south)
chance('far north outline against the rest', far_north)
chance('Lake Chad shore outline against the rest', lake_chad)
chance('Abuja outline against the rest', abuja)
chance('Kano outline against the rest', kano)

ELEV_BANDS = [(1000, 1e9), (700, 1000), (400, 700), (200, 400), (-1e9, 200)]
def fake(name, feat, pool_mask, matched):
    real = dens(feat) / dens(land & ~feat)
    strata = []
    if matched in ('elevation', 'broad'):
        for lo_e, hi_e in (ELEV_BANDS if matched == 'elevation' else [(700, 1e9), (400, 700), (-1e9, 400)]):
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



fake('high grounds, from the cells under 700 m', high, lower, None)
fake('Jos sets, elevation matched, from all the land', jos, land, 'elevation')
fake('Mambilla/Adamawa sets, elevation matched, from all the land', mambilla, land, 'elevation')
fake('delta sets, elevation matched, from all the land', delta, land, 'elevation')
fake('Lake Chad sets, elevation matched, from all the land', lake_chad, land, 'elevation')
fake('south sets, broad elevation matched, from the rest of the land', south, land & ~south, 'broad')
fake('far north sets, broad elevation matched, from the rest of the land', far_north, land & ~far_north, 'broad')

t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: centre {Y[k]:.3f} N, {X[k]:.3f} E, {t[k]:.3f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
k = np.unravel_index(np.where(land, t, 1e9).argmin(), t.shape)
print(f'quietest cell: centre {Y[k]:.3f} N, {X[k]:.3f} E, {t[k]:.3f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
for nm, m in (('border', border), ('interior', interior), ('coast_border', coast_border),
              ('coast_south', coast_south), ('south_inland', south_inland), ('south', south),
              ('middle', middle), ('north', north), ('far_north', far_north),
              ('west', west), ('east', east), ('high', high), ('jos', jos),
              ('mambilla', mambilla), ('delta', delta), ('lagos', lagos),
              ('confluence', confluence), ('lake_chad', lake_chad),
              ('abuja', abuja), ('kano', kano), ('land', land)):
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
print('strokes by latitude band %', [(f'{a}-{a + 1} N', round(100 * float(total[land & (Y >= a) & (Y < a + 1)].sum() / total[land].sum()), 1)) for a in range(4, 14)])
print('strokes by longitude band %', [(f'{a} to {a + 2}', round(100 * float(total[land & (X >= a) & (X < a + 2)].sum() / total[land].sum()), 1)) for a in range(2, 15, 2)])
# Power framing, recomputed from the counted strokes above: what each group would
# hold at parity with its comparison ground, and at ratios measured next door
# (Burkina Faso south under 11.0 N against the rest 1.42 and its high ground at
# least 400 m against lower 1.62, Niger Air mountains against the land around
# 1.50, all FLASHMAP 2019-2025 in their test.md; Burkina Faso is our own
# just-built package, Niger is on main).
for nm, a, b, ref, refname in (
        ('south against rest', south, land & ~south, 1.42, "Burkina Faso's south step"),
        ('far north against rest', far_north, land & ~far_north, 1.0, 'parity'),
        ('high ground against lower', high, lower, 1.62, "Burkina Faso's high ground"),
        ('Jos against lower land', jos, lower, 1.50, "Niger's Air mountains"),
        ('Mambilla/Adamawa against lower land', mambilla, lower, 1.50, "Niger's Air mountains"),
        ('delta against rest', delta, land & ~delta, 1.0, 'parity'),
        ('Lake Chad shore against rest', lake_chad, land & ~lake_chad, 1.50, "Niger's Air mountains"),
        ('coast border against interior', coast_border, interior, 1.0, 'parity')):
    parity = dens(b) * KM2[a].sum()
    print(f'power {nm}: counted {round(float(total[a].sum()))} | at parity {round(float(parity))} '
          f'| at {refname} {ref}: {round(float(parity * ref))}')
# Quality forensics: busiest days, empty cells, odd against even years, and whether the
# daily counts show truncation (a cap such as 65535) or duplicated days.
day_tot = n[:, land].sum(1)
order = np.argsort(day_tot)[::-1]
print('forensics: days', len(days), '| days with no stroke in Nigeria', int((day_tot == 0).sum()),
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
print('forensics: duplicated non-empty days in the Nigeria cells', dups,
      '| most strokes on any duplicated day', dup_max)
odd = np.isin(yr, (2019, 2021, 2023, 2025))
a_, b_ = n[odd][:, land].sum(0) / KM2[land], n[~odd][:, land].sum(0) / KM2[land]
print('forensics: rank correlation, odd years against even years',
      round(float(np.corrcoef(a_.argsort().argsort(), b_.argsort().argsort())[0, 1]), 2),
      '| empty land cells', int((total[land] == 0).sum()), 'of', int(land.sum()))
