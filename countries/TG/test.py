"""Togo: does lightning prefer the coast and Lake Togo, the Plateaux and
Togo Mountains, the central hills, or the Oti and Savanes north?
Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the FLASHMAP file that fetch.py keeps)
The map data is FLASHMAP ground strokes per day on 0.25 degree cells (about 28 km
north-south and 27 to 28 km east-west over Togo), 2019-2025, lat/lon read as
south-west cell corners. The test runs on those native quarter-degree cells, not
on the finer 0.1 degree grid.csv, whose blocks only share the same counts out:
nothing here can see a mast, a peak, a town or the lagoon shore itself, and the
minimum feature these cells can show is a region tens of kilometres wide. A cell
counts as Togo if its centre is inside the repo border outline, taken exactly
as drawn; no cell was added by hand. Its height is the mean of the 0.1 degree
cells of elevation.csv whose centres lie in it (cells with fewer than three
such cells are left out of height groups).
Questions, all picked from the geography before any Togo group figures were
looked at, boxes and thresholds fixed in advance:
(1) Coast and south against north: coast under 7.0 N, south inland 7.0-8.5 N,
south under 8.5 N, centre 8.5-10.0 N, far north at least 10.0 N (the Savanes),
and west (west of 0.75 E), middle longitude and east (at least 1.25 E) strips
in this narrow country.
(2) The border strip (land cells with a non-Togo neighbour) against the
interior, the coast border strip (border cells south of 7.0 N) against the
interior and against the rest of the south, and the north border strip.
(3) High ground by elevation band, each band separate (under 100 m, 100-200,
200-300, 300-400, at least 400 m), pooled at least 400 m and at least 300 m,
the Plateaux and Togo Mountains country (6.5-7.75 N, 0.25-1.0 E, at least
300 m; Mont Agou, 986 m, Togo's highest ground, is in it) and the central
hills country (8.5-10.0 N, 0.5-1.25 E, at least 300 m, the Fazao and Kara
hills of the same Atakora chain).
(4) The Lake Togo lagoon box (6.0-6.5 N, 1.25-1.75 E) and Lome coast country
(cells within 40 km of 6.14 N, 1.22 E), each against the rest and against the
rest of the coast; the Nangbeto reservoir country on the Mono (within 40 km
of 7.42 N, 1.43 E); and the Oti river country at Mango (within 50 km of
10.36 N, 0.47 E; at 28 km cells these test reservoir and river country, not
the water itself).
(5) Atakpame, Sokode, Kara and Dapaong country (cells within 40 km), as a
town check at this coarse scale.
Method: each comparison is pooled and as a mean of yearly ratios, because
grouping can flip a result, with the years above 1 counted. Ranges (95 %) come
from resampling whole storm days (strokes arrive in storms, so single strokes
are not independent), and separately whole years and whole months, 2,000 times
each. Monsoon splits (June-September, peak July-August, shoulder May and
October, dry November-April), standard seasons, period halves and regional
splits are shown for the main comparisons. Chance: the Plateaux, central
hills, Lake Togo, coast, far north, Oti and town outlines are moved to every
other place they fit inside the country (95 % range and maximum reported
separately); fake high grounds are drawn from the lower land, fake Plateaux,
central hills, Lake Togo, Nangbeto and Oti sets are matched band by band on
elevation from all the land, and fake south and far-north sets are matched on
broad elevation bands from all the land (the rest alone is too small in some
bands). An outline too large to fit anywhere else is stated rather than a
range invented. Groups overlap (Plateaux cells are high and south cells); no
two elevation bands overlap, and overlaps are printed. Power framing
recomputes, from the counted strokes, what each group would hold at parity and
at ratios measured in Benin, Nigeria, Burkina Faso and Niger.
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
CC = 'TG'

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
coast_border = border & (Y < 7.0); north_border = border & (Y >= 10.0)
coast = land & (Y < 7.0); south_inland = land & (Y >= 7.0) & (Y < 8.5)
south = land & (Y < 8.5); centre = land & (Y >= 8.5) & (Y < 10.0)
far_north = land & (Y >= 10.0); north_all = land & (Y >= 8.5)
west = land & (X < 0.75); midlon = land & (X >= 0.75) & (X < 1.25); east = land & (X >= 1.25)
high = ok & (elev >= 400); high300 = ok & (elev >= 300); lower = ok & (elev < 400)
plateaux = ok & (Y >= 6.5) & (Y < 7.75) & (X >= 0.25) & (X < 1.0) & (elev >= 300)
central_hills = ok & (Y >= 8.5) & (Y < 10.0) & (X >= 0.5) & (X < 1.25) & (elev >= 300)
lake_togo = land & (Y >= 6.0) & (Y < 6.5) & (X >= 1.25) & (X < 1.75)
def near(lat, lon, km):
    return land & (((Y - lat) * 111.2) ** 2 + ((X - lon) * 111.2 * np.cos(np.radians(lat))) ** 2 <= km ** 2)
oti = near(10.36, 0.47, 50)
lome = near(6.14, 1.22, 40); nangbeto = near(7.42, 1.43, 40)
atakpame = near(7.53, 1.13, 40); sokode = near(8.98, 1.14, 40)
kara = near(9.55, 1.19, 40); dapaong = near(10.86, 0.21, 40)
print('land cells', int(land.sum()), '| with height known', int(ok.sum()), '| border', int(border.sum()),
      '| coast border', int(coast_border.sum()), '| interior', int(interior.sum()),
      '| coast', int(coast.sum()), '| south inland', int(south_inland.sum()),
      '| south', int(south.sum()), '| centre', int(centre.sum()),
      '| far north', int(far_north.sum()), '| west', int(west.sum()), '| east', int(east.sum()))
print('high >=400 m', int(high.sum()), '| >=300 m', int(high300.sum()), '| Plateaux', int(plateaux.sum()),
      '| central hills', int(central_hills.sum()), '| Lake Togo', int(lake_togo.sum()), '| Oti', int(oti.sum()),
      '| Lome', int(lome.sum()), '| Nangbeto', int(nangbeto.sum()),
      '| Atakpame', int(atakpame.sum()), '| Sokode', int(sokode.sum()),
      '| Kara', int(kara.sum()), '| Dapaong', int(dapaong.sum()))
print('overlap: Plateaux and high300', int((plateaux & high300).sum()), '| Lake Togo and coast', int((lake_togo & coast).sum()),
      '| coast border and south', int((coast_border & south).sum()), '| high and north_all', int((high & north_all).sum()),
      '| central hills and centre', int((central_hills & centre).sum()), '| Oti and far_north', int((oti & far_north).sum()))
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
show('Coast under 7.0 N, against the rest', coast, land & ~coast)
show('South inland 7.0 to 8.5 N, against the rest', south_inland, land & ~south_inland)
show('Coast against south inland', coast, south_inland)
show('Centre 8.5 to 10.0 N, against the rest', centre, land & ~centre)
show('**Far north at least 10.0 N, against the rest**', far_north, land & ~far_north)
show('South against far north', south, far_north)
show('South against centre', south, centre)
show('Centre against far north', centre, far_north)
show('West west of 0.75 E, against the rest', west, land & ~west)
show('Middle longitude 0.75 to 1.25 E, against the rest', midlon, land & ~midlon)
show('East at least 1.25 E, against the rest', east, land & ~east)
show('West against east', west, east)
show('**Border strip, against the interior**', border, interior)
show('Coast border strip, against the interior', coast_border, interior)
show('Coast border strip, against the rest of the south', coast_border, south & ~coast_border)
show('North border strip, against the interior', north_border, interior)
for label, ms in SEASONS:
    show(f'South against rest, {label}', south, land & ~south, ms)
    show(f'Far north against rest, {label}', far_north, land & ~far_north, ms)
    show(f'Coast against south inland, {label}', coast, south_inland, ms)
bands = [('At least 400 m', ok & (elev >= 400)),
         ('300 to 400 m', ok & (elev >= 300) & (elev < 400)),
         ('200 to 300 m', ok & (elev >= 200) & (elev < 300)),
         ('100 to 200 m', ok & (elev >= 100) & (elev < 200)),
         ('Under 100 m', ok & (elev < 100))]
low = bands[-1][1]
for name, m in bands[:-1]:
    show(f'{name}, against under 100 m', m, low)
show('**At least 400 m, pooled, against under 400 m**', high, lower)
show('At least 300 m, pooled, against under 300 m', high300, ok & ~high300)
show('Plateaux and Togo Mountains country, against the lower land', plateaux, lower)
show('Plateaux, against the rest of the south', plateaux, south & ~plateaux)
show('Central hills country, against the lower land', central_hills, lower)
show('Central hills, against the rest of the centre', central_hills, centre & ~central_hills)
for label, ms in SEASONS:
    show(f'At least 400 m against lower, {label}', high, lower, ms)
    show(f'Plateaux against lower land, {label}', plateaux, lower, ms)
show('**Lake Togo lagoon box, against the rest**', lake_togo, land & ~lake_togo)
show('Lake Togo, against the rest of the coast', lake_togo, coast & ~lake_togo)
show('Lome coast country, against the rest', lome, land & ~lome)
show('Lome, against the rest of the coast', lome, coast & ~lome)
show('Nangbeto reservoir country, against the rest', nangbeto, land & ~nangbeto)
show('Nangbeto, against the rest of the south inland', nangbeto, south_inland & ~nangbeto)
show('**Oti river country, against the rest**', oti, land & ~oti)
show('Oti river, against the rest of the far north', oti, far_north & ~oti)
for label, ms in SEASONS:
    show(f'Lake Togo against rest, {label}', lake_togo, land & ~lake_togo, ms)
    show(f'Oti river against rest, {label}', oti, land & ~oti, ms)
show('Atakpame country, against the rest', atakpame, land & ~atakpame)
show('Sokode country, against the rest', sokode, land & ~sokode)
show('Kara country, against the rest', kara, land & ~kara)
show('Dapaong country, against the rest', dapaong, land & ~dapaong)

MAIN = (('south against rest', south, land & ~south), ('coast against rest', coast, land & ~coast),
        ('coast against south inland', coast, south_inland),
        ('far north against rest', far_north, land & ~far_north),
        ('south against far north', south, far_north), ('border against interior', border, interior),
        ('coast border against interior', coast_border, interior),
        ('high against lower', high, lower), ('Plateaux against lower', plateaux, lower),
        ('Plateaux against rest of south', plateaux, south & ~plateaux),
        ('central hills against lower', central_hills, lower),
        ('Lake Togo against rest', lake_togo, land & ~lake_togo),
        ('Lake Togo against rest of coast', lake_togo, coast & ~lake_togo),
        ('Lome against rest', lome, land & ~lome),
        ('Nangbeto against rest', nangbeto, land & ~nangbeto),
        ('Oti river against rest', oti, land & ~oti),
        ('Oti river against rest of far north', oti, far_north & ~oti),
        ('west against east', west, east), ('Atakpame against rest', atakpame, land & ~atakpame),
        ('Sokode against rest', sokode, land & ~sokode),
        ('Kara against rest', kara, land & ~kara),
        ('Dapaong against rest', dapaong, land & ~dapaong))
for nm, a, b in MAIN:
    for lab, ys in (('2019-2022', range(0, 4)), ('2023-2025', range(4, 7))):
        A = GY[list(ys)][..., a].sum() / KM2[a].sum(); B = GY[list(ys)][..., b].sum() / KM2[b].sum()
        print(f'sensitivity {nm} {lab}: pooled {A / B:.2f}')
for nm, a, b in MAIN[:10]:
    for lab, reg in (('south, centre under 8.5 N', Y < 8.5), ('centre, centre 8.5 to 10.0 N', (Y >= 8.5) & (Y < 10.0)),
                     ('far north, centre at least 10.0 N', Y >= 10.0), ('west, centre under 0.75 E', X < 0.75),
                     ('east, centre at least 1.25 E', X >= 1.25)):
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
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside Togo'); return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % range {np.percentile(R, 2.5):.2f} to {np.percentile(R, 97.5):.2f}, maximum {R.max():.2f} | '
          f'as high as the real one: {(R >= real).sum()} | as low: {(R <= real).sum()}')


chance('Plateaux outline against the rest', plateaux)
chance('central hills outline against the rest', central_hills)
chance('Lake Togo outline against the rest', lake_togo)
chance('coast outline against the rest', coast)
chance('far north outline against the rest', far_north)
chance('Oti river outline against the rest', oti)
chance('Lome outline against the rest', lome)
chance('Kara outline against the rest', kara)

ELEV_BANDS = [(400, 1e9), (300, 400), (200, 300), (100, 200), (-1e9, 100)]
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



fake('high grounds, from the cells under 400 m', high, lower, None)
fake('Plateaux sets, elevation matched, from all the land', plateaux, land, 'elevation')
fake('central hills sets, elevation matched, from all the land', central_hills, land, 'elevation')
fake('Lake Togo sets, elevation matched, from all the land', lake_togo, land, 'elevation')
fake('Nangbeto sets, elevation matched, from all the land', nangbeto, land, 'elevation')
fake('Oti river sets, elevation matched, from all the land', oti, land, 'elevation')
fake('south sets, broad elevation matched, from all the land', south, land, 'broad')
fake('far north sets, broad elevation matched, from all the land', far_north, land, 'broad')

t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: centre {Y[k]:.3f} N, {X[k]:.3f} E, {t[k]:.3f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
k = np.unravel_index(np.where(land, t, 1e9).argmin(), t.shape)
print(f'quietest cell: centre {Y[k]:.3f} N, {X[k]:.3f} E, {t[k]:.3f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
for nm, m in (('border', border), ('interior', interior), ('coast_border', coast_border),
              ('coast', coast), ('south_inland', south_inland), ('south', south),
              ('centre', centre), ('far_north', far_north),
              ('west', west), ('east', east), ('high', high), ('plateaux', plateaux),
              ('central_hills', central_hills), ('lake_togo', lake_togo), ('lome', lome),
              ('nangbeto', nangbeto), ('oti', oti), ('atakpame', atakpame),
              ('sokode', sokode), ('kara', kara), ('dapaong', dapaong), ('land', land)):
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
print('strokes by latitude band %', [(f'{a}-{a + 1} N', round(100 * float(total[land & (Y >= a) & (Y < a + 1)].sum() / total[land].sum()), 1)) for a in range(6, 11)])
print('strokes by longitude band %', [(f'{a} to {a + 1}', round(100 * float(total[land & (X >= a) & (X < a + 1)].sum() / total[land].sum()), 1)) for a in (-1, 0, 1)])
# Power framing, recomputed from the counted strokes above: what each group would
# hold at parity with its comparison ground, and at ratios measured next door
# (Benin coast under 7.0 N against the rest 1.28 and its Pendjari country 1.22,
# Nigeria south under 8.5 N against the rest 1.95, Burkina Faso high ground at
# least 400 m against lower 1.62, Niger Air mountains against the land around
# 1.50, all FLASHMAP 2019-2025 in their test.md on main).
for nm, a, b, ref, refname in (
        ('south against rest', south, land & ~south, 1.95, "Nigeria's south step"),
        ('coast against rest', coast, land & ~coast, 1.28, "Benin's coast"),
        ('far north against rest', far_north, land & ~far_north, 1.0, 'parity'),
        ('high ground against lower', high, lower, 1.62, "Burkina Faso's high ground"),
        ('Plateaux against lower land', plateaux, lower, 1.50, "Niger's Air mountains"),
        ('Lake Togo against rest', lake_togo, land & ~lake_togo, 1.0, 'parity'),
        ('central hills against lower land', central_hills, lower, 1.22, "Benin's Pendjari country"),
        ('Oti river against rest', oti, land & ~oti, 1.50, "Niger's Air mountains"),
        ('coast border against interior', coast_border, interior, 1.0, 'parity')):
    parity = dens(b) * KM2[a].sum()
    print(f'power {nm}: counted {round(float(total[a].sum()))} | at parity {round(float(parity))} '
          f'| at {refname} {ref}: {round(float(parity * ref))}')
# Quality forensics: busiest days, empty cells, odd against even years, and whether the
# daily counts show truncation (a cap such as 65535) or duplicated days.
day_tot = n[:, land].sum(1)
order = np.argsort(day_tot)[::-1]
print('forensics: days', len(days), '| days with no stroke in Togo', int((day_tot == 0).sum()),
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
print('forensics: duplicated non-empty days in the Togo cells', dups,
      '| most strokes on any duplicated day', dup_max)
odd = np.isin(yr, (2019, 2021, 2023, 2025))
a_, b_ = n[odd][:, land].sum(0) / KM2[land], n[~odd][:, land].sum(0) / KM2[land]
print('forensics: rank correlation, odd years against even years',
      round(float(np.corrcoef(a_.argsort().argsort(), b_.argsort().argsort())[0, 1]), 2),
      '| empty land cells', int((total[land] == 0).sum()), 'of', int(land.sum()))
