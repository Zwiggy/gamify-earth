"""Burkina Faso: does lightning prefer the wet south over the Sahel north, the Banfora
high ground in the south-west, or the Volta lakes?
Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the FLASHMAP file that fetch.py keeps)
The map data is FLASHMAP ground strokes per day on 0.25 degree cells (about 28 km
north-south and 27 km east-west over Burkina Faso), 2019-2025, lat/lon read as
south-west cell corners. The test runs on those native quarter-degree cells, not
on the finer 0.1 degree grid.csv, whose blocks only share the same counts out:
nothing here can see a mast, a peak, a town or a single reservoir shore, and the
minimum feature these cells can show is a region tens of kilometres wide. A cell
counts as Burkina Faso if its centre is inside the repo border outline, taken
exactly as drawn (one ring, 253 points, 9.42 to 15.08 N, 5.52 W to 2.39 E); no
cell was added by hand. Its height is the mean of the 0.1 degree cells of
elevation.csv whose centres lie in it (cells with fewer than three such cells
are left out of height groups). Burkina Faso is landlocked, so there is no coast
test: the south border strip is compared with the interior instead.
Questions, all picked from the geography before any Burkina Faso group figures
were looked at, boxes and thresholds fixed in advance:
(1) South against north: land south of 11.0 N, deep south south of 10.5 N,
centre 11.0-13.5 N, Sahel north at least 13.5 N, far north at least 14.5 N,
and west (west of 2.0 W), middle longitude and east (at least 0.0 E) thirds.
(2) The border strip (land cells with a non-Burkina Faso neighbour) against the
interior, and the south border strip (border cells south of 11.5 N) against the
interior and against the rest of the south.
(3) High ground by elevation band, each band separate (under 250 m, 250-350,
350-450, at least 450 m), pooled at least 400 m and at least 450 m, the Banfora
escarpment country (9.5-11.5 N, 5.5-3.5 W, at least 350 m), the Ténakourou
high ground (10.0-11.0 N, 5.0-4.0 W, at least 400 m; Ténakourou, 749 m, is the
highest point), and the south-west (south of 11.5 N, west of 3.5 W).
(4) The Volta reservoirs: cells within 45 km of Kompienga (11.14 N, 0.63 E) and
of Bagré (11.54 N, 0.69 W), each and pooled, and the eastern Volta country
(at least 0.0 E, south of 12.5 N). The reservoirs are far smaller than a cell,
so this tests their country, not their water.
(5) Ouagadougou and Bobo-Dioulasso country (cells within 40 km), as a city
check at this coarse scale.
Method: each comparison is pooled and as a mean of yearly ratios, because
grouping can flip a result, with the years above 1 counted. Ranges (95 %) come
from resampling whole storm days (strokes arrive in storms, so single strokes
are not independent), and separately whole years and whole months, 2,000 times
each. Monsoon splits (June-September, peak July-August, shoulder May and
October, dry November-April), standard seasons, period halves and regional
splits are shown for the main comparisons. Chance: the Banfora, lakes, south,
north and city outlines are moved to every other place they fit inside the
country (95 % range and maximum reported separately); fake high grounds are
drawn from the lower land, fake Banfora and lakes sets are matched band by band
on elevation from all the land, and fake south sets are matched on elevation
from the rest of the land. An outline too large to fit anywhere else is stated
rather than a range invented. Groups overlap (Banfora cells are south and high
cells); no two elevation bands overlap, and overlaps are printed. Power framing
recomputes, from the counted strokes, what each group would hold at parity and
at ratios measured in Mali and Niger. Quality forensics (busiest days, empty
cells, odd against even years, duplicates and truncation) are printed last."""
import csv, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
RNG = np.random.default_rng(1)
CC = 'BF'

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
south_border = border & (Y < 11.5); north_border = border & (Y >= 13.5)
south = land & (Y < 11.0); deep_south = land & (Y < 10.5)
centre = land & (Y >= 11.0) & (Y < 13.5); north = land & (Y >= 13.5); far_north = land & (Y >= 14.5)
west = land & (X < -2.0); midlon = land & (X >= -2.0) & (X < 0.0); east = land & (X >= 0.0)
high = ok & (elev >= 400); high450 = ok & (elev >= 450); lower = ok & (elev < 400)
banfora = ok & (Y >= 9.5) & (Y < 11.5) & (X >= -5.5) & (X < -3.5) & (elev >= 350)
tenakourou = ok & (Y >= 10.0) & (Y < 11.0) & (X >= -5.0) & (X < -4.0) & (elev >= 400)
southwest = land & (Y < 11.5) & (X < -3.5)
def near(lat, lon, km):
    return land & (((Y - lat) * 111.2) ** 2 + ((X - lon) * 111.2 * np.cos(np.radians(lat))) ** 2 <= km ** 2)
kompienga = near(11.14, 0.63, 45); bagre = near(11.54, -0.69, 45); lakes = kompienga | bagre
volta_east = land & (X >= 0.0) & (Y < 12.5)
ouaga = near(12.37, -1.52, 40); bobo = near(11.18, -4.30, 40)

print('land cells', int(land.sum()), '| with height known', int(ok.sum()), '| border', int(border.sum()),
      '| south border', int(south_border.sum()), '| interior', int(interior.sum()),
      '| south', int(south.sum()), '| centre', int(centre.sum()), '| north', int(north.sum()),
      '| far north', int(far_north.sum()), '| west', int(west.sum()), '| east', int(east.sum()))
print('high >=400 m', int(high.sum()), '| >=450 m', int(high450.sum()), '| Banfora', int(banfora.sum()),
      '| Tenakourou', int(tenakourou.sum()), '| southwest', int(southwest.sum()),
      '| Kompienga', int(kompienga.sum()), '| Bagre', int(bagre.sum()), '| lakes pooled', int(lakes.sum()),
      '| Volta east', int(volta_east.sum()), '| Ouagadougou', int(ouaga.sum()), '| Bobo', int(bobo.sum()))
print('overlap: Banfora and high', int((banfora & high).sum()), '| Banfora and south', int((banfora & south).sum()),
      '| lakes and south', int((lakes & south).sum()), '| south border and south', int((south_border & south).sum()),
      '| high and north', int((high & north).sum()), '| lakes and high', int((lakes & high).sum()))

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
show('**South of 11.0 N, against the rest**', south, land & ~south)
show('Deep south, south of 10.5 N, against the rest', deep_south, land & ~deep_south)
show('Centre, 11.0 to 13.5 N, against the rest', centre, land & ~centre)
show('**Sahel north, at least 13.5 N, against the rest**', north, land & ~north)
show('Far north, at least 14.5 N, against the rest', far_north, land & ~far_north)
show('South against north', south, north)
show('Centre against north', centre, north)
show('South against centre', south, centre)
show('West, west of 2.0 W, against the rest', west, land & ~west)
show('Middle longitude, 2.0 W to 0.0, against the rest', midlon, land & ~midlon)
show('East, at least 0.0 E, against the rest', east, land & ~east)
show('West against east', west, east)
show('**Border strip, against the interior**', border, interior)
show('South border strip, against the interior', south_border, interior)
show('South border strip, against the rest of the south', south_border, south & ~south_border)
show('North border strip, against the interior', north_border, interior)
for label, ms in SEASONS:
    show(f'South against rest, {label}', south, land & ~south, ms)
    show(f'North against rest, {label}', north, land & ~north, ms)
    show(f'South border against interior, {label}', south_border, interior, ms)
bands = [('At least 450 m', ok & (elev >= 450)),
         ('350 to 450 m', ok & (elev >= 350) & (elev < 450)),
         ('250 to 350 m', ok & (elev >= 250) & (elev < 350)),
         ('Under 250 m', ok & (elev < 250))]
low = bands[-1][1]
for name, m in bands[:-1]:
    show(f'{name}, against under 250 m', m, low)
show('**At least 400 m, pooled, against under 400 m**', high, lower)
show('At least 450 m, pooled, against under 450 m', high450, ok & ~high450)
show('Banfora escarpment country, against the lower land', banfora, lower)
show('Banfora, against the rest of the south', banfora, south & ~banfora)
show('Tenakourou high ground, against the lower land', tenakourou, lower)
show('South-west, against the rest', southwest, land & ~southwest)
show('South-west, against the rest of the south', southwest, south & ~southwest)
for label, ms in SEASONS:
    show(f'At least 400 m against lower, {label}', high, lower, ms)
    show(f'Banfora against lower land, {label}', banfora, lower, ms)
show('Kompienga country, against the rest', kompienga, land & ~kompienga)
show('Bagre country, against the rest', bagre, land & ~bagre)
show('**Volta lakes pooled, against the rest**', lakes, land & ~lakes)
show('Volta lakes pooled, against the rest of the centre', lakes, centre & ~lakes)
show('Eastern Volta country, against the rest', volta_east, land & ~volta_east)
for label, ms in SEASONS:
    show(f'Volta lakes against rest, {label}', lakes, land & ~lakes, ms)
show('Ouagadougou country, against the rest', ouaga, land & ~ouaga)
show('Bobo-Dioulasso country, against the rest', bobo, land & ~bobo)

MAIN = (('south against rest', south, land & ~south), ('north against rest', north, land & ~north),
        ('south against north', south, north), ('border against interior', border, interior),
        ('south border against interior', south_border, interior),
        ('high against lower', high, lower), ('Banfora against lower', banfora, lower),
        ('Banfora against rest of south', banfora, south & ~banfora),
        ('Tenakourou against lower', tenakourou, lower),
        ('southwest against rest', southwest, land & ~southwest),
        ('lakes against rest', lakes, land & ~lakes),
        ('Volta east against rest', volta_east, land & ~volta_east),
        ('west against east', west, east), ('Ouagadougou against rest', ouaga, land & ~ouaga),
        ('Bobo against rest', bobo, land & ~bobo))
for nm, a, b in MAIN:
    for lab, ys in (('2019-2022', range(0, 4)), ('2023-2025', range(4, 7))):
        A = GY[list(ys)][..., a].sum() / KM2[a].sum(); B = GY[list(ys)][..., b].sum() / KM2[b].sum()
        print(f'sensitivity {nm} {lab}: pooled {A / B:.2f}')
for nm, a, b in MAIN[:10]:
    for lab, reg in (('south, centre under 11.0 N', Y < 11.0), ('centre, 11.0 to 13.5 N', (Y >= 11.0) & (Y < 13.5)),
                     ('north, centre at least 13.5 N', Y >= 13.5), ('west, centre under 2.0 W', X < -2.0),
                     ('east, centre at least 2.0 W', X >= -2.0)):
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
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside Burkina Faso'); return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % range {np.percentile(R, 2.5):.2f} to {np.percentile(R, 97.5):.2f}, maximum {R.max():.2f} | '
          f'as high as the real one: {(R >= real).sum()} | as low: {(R <= real).sum()}')


chance('Banfora outline against the rest', banfora)
chance('Volta lakes outline against the rest', lakes)
chance('south outline against the rest', south)
chance('north outline against the rest', north)
chance('Ouagadougou outline against the rest', ouaga)
chance('Bobo-Dioulasso outline against the rest', bobo)

ELEV_BANDS = [(450, 1e9), (350, 450), (250, 350), (-1e9, 250)]


def fake(name, feat, pool_mask, matched):
    real = dens(feat) / dens(land & ~feat)
    strata = []
    if matched in ('elevation', 'broad'):
        for lo_e, hi_e in (ELEV_BANDS if matched == 'elevation' else [(400, 1e9), (300, 400), (-1e9, 300)]):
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
fake('Banfora sets, elevation matched, from all the land', banfora, land, 'elevation')
fake('lakes sets, elevation matched, from all the land', lakes, land, 'elevation')
fake('south sets, broad elevation matched, from the rest of the land', south, land & ~south, 'broad')
fake('north sets, broad elevation matched, from the rest of the land', north, land & ~north, 'broad')

t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: centre {Y[k]:.3f} N, {X[k]:.3f} E, {t[k]:.3f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
k = np.unravel_index(np.where(land, t, 1e9).argmin(), t.shape)
print(f'quietest cell: centre {Y[k]:.3f} N, {X[k]:.3f} E, {t[k]:.3f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
for nm, m in (('border', border), ('interior', interior), ('south border', south_border), ('south', south),
              ('deep south', deep_south), ('centre', centre), ('north', north), ('far north', far_north),
              ('west', west), ('east', east), ('high', high), ('Banfora', banfora),
              ('Tenakourou', tenakourou), ('southwest', southwest), ('lakes', lakes),
              ('Volta east', volta_east), ('Ouagadougou', ouaga), ('Bobo', bobo), ('land', land)):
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
print('strokes by latitude band %', [(f'{a}-{a + 1} N', round(100 * float(total[land & (Y >= a) & (Y < a + 1)].sum() / total[land].sum()), 1)) for a in range(9, 16)])
print('strokes by longitude band %', [(f'{a} to {a + 2}', round(100 * float(total[land & (X >= a) & (X < a + 2)].sum() / total[land].sum()), 1)) for a in range(-6, 3, 2)])
# Power framing, recomputed from the counted strokes above: what each group would
# hold at parity with its comparison ground, and at ratios measured next door
# (Mali 10-11 N against 14-15 N: 9.852/4.374 = 2.25, Niger Air mountains against
# the land around 1.50, Mali Inner Niger Delta 1.05, all FLASHMAP 2019-2025 in
# their test.md on main).
for nm, a, b, ref, refname in (
        ('south against rest', south, land & ~south, 2.25, "Mali's south-to-Sahel step"),
        ('north against rest', north, land & ~north, 1.0, 'parity'),
        ('high ground against lower', high, lower, 1.50, "Niger's Air mountains"),
        ('Banfora against lower land', banfora, lower, 1.50, "Niger's Air mountains"),
        ('Volta lakes against rest', lakes, land & ~lakes, 1.05, "Mali's Inner Niger Delta"),
        ('Volta lakes against rest, Air ratio', lakes, land & ~lakes, 1.50, "Niger's Air mountains"),
        ('south border against interior', south_border, interior, 1.0, 'parity')):
    parity = dens(b) * KM2[a].sum()
    print(f'power {nm}: counted {round(float(total[a].sum()))} | at parity {round(float(parity))} '
          f'| at {refname} {ref}: {round(float(parity * ref))}')
# Quality forensics: busiest days, empty cells, odd against even years, and whether the
# daily counts show truncation (a cap such as 65535) or duplicated days.
day_tot = n[:, land].sum(1)
order = np.argsort(day_tot)[::-1]
print('forensics: days', len(days), '| days with no stroke in Burkina Faso', int((day_tot == 0).sum()),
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
print('forensics: duplicated non-empty days in the Burkina Faso cells', dups,
      '| most strokes on any duplicated day', dup_max)
odd = np.isin(yr, (2019, 2021, 2023, 2025))
a_, b_ = n[odd][:, land].sum(0) / KM2[land], n[~odd][:, land].sum(0) / KM2[land]
print('forensics: rank correlation, odd years against even years',
      round(float(np.corrcoef(a_.argsort().argsort(), b_.argsort().argsort())[0, 1]), 2),
      '| empty land cells', int((total[land] == 0).sum()), 'of', int(land.sum()))
