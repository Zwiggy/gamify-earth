"""Ivory Coast (Cote d'Ivoire): does lightning prefer the coast and the Ebrie
lagoon by Abidjan, the forest south, the western highlands around Man and Mount
Nimba, the Tai forest or the Comoe savanna in the north-east, or the lakes?
Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the FLASHMAP file that fetch.py keeps)
The map data is FLASHMAP ground strokes per day on 0.25 degree cells (about 28 km
north-south and 27 to 28 km east-west over Ivory Coast), 2019-2025, lat/lon read as
south-west cell corners. The test runs on those native quarter-degree cells, not
on the finer 0.1 degree grid.csv, whose blocks only share the same counts out:
nothing here can see a mast, a peak, a town or a lagoon shore itself, and the
minimum feature these cells can show is a region tens of kilometres wide. A cell
counts as Ivory Coast if its centre is inside the repo border outline, taken exactly
as drawn (two rings, 289 and 5 points, 4.35 to 10.72 N, 8.60 to 2.51 W; the small
ring is a lagoon-side piece by Grand-Bassam as drawn); no cell was added by hand.
Its height is the mean of the 0.1 degree cells of elevation.csv whose centres lie
in it (cells with fewer than three such cells are left out of height groups).
Questions, all picked from the geography before any Ivory Coast group figures were
looked at, boxes and thresholds fixed in advance:
(1) Coast and south against north: coast under 6.0 N, south inland 6.0-7.5 N,
south under 7.5 N, centre 7.5-9.0 N, north 9.0-10.0 N, far north at least
10.0 N, and west (west of 6.0 W), middle longitude and east (at least 4.0 W) thirds.
(2) The border strip (land cells with a non-Ivory-Coast neighbour) against the
interior, the coast border strip (border cells south of 6.0 N) against the
interior and against the rest of the south, and the north border strip.
(3) High ground by elevation band, each band separate (under 100 m, 100-200,
200-300, 300-500, at least 500 m), pooled at least 400 m and at least 300 m,
the western highlands (6.5-8.5 N, 8.75-7.0 W, at least 400 m; Man and the
Dix-Huit Montagnes) and the Mount Nimba country (7.0-8.0 N, 8.75-8.0 W, at
least 500 m; Nimba, about 1,752 m, is the highest ground, on the Guinea border).
(4) The Ebrie lagoon and Abidjan coast box (5.0-5.5 N, 4.5-3.5 W), Abidjan and
San Pedro coast country (cells within 40 km), the Tai forest country in the
south-west (5.0-6.25 N, 7.75-6.5 W), the Comoe National Park savanna country in
the north-east (8.5-9.5 N, 4.75-3.75 W), and the reservoir lakes Kossou (within
50 km of 7.03 N, 5.47 W) and Buyo (within 40 km of 6.25 N, 7.02 W), each and
pooled; at 28 km cells these test lake and lagoon country, not open water.
(5) Bouake and Korhogo country (cells within 40 km), as a town check at this
coarse scale.
Method: each comparison is pooled and as a mean of yearly ratios, because
grouping can flip a result, with the years above 1 counted. Ranges (95 %) come
from resampling whole storm days (strokes arrive in storms, so single strokes
are not independent), and separately whole years and whole months, 2,000 times
each. Season splits (standard seasons; monsoon June-September, peak July-August,
shoulder May and October, dry November-April - the south has two rainy seasons
with an August break and the north one, so these splits are shown rather than a
single season assumed), period halves and regional splits are shown for the main
comparisons. Chance: the western highlands, Tai, Comoe, lagoon, coast, far
north, lakes and town outlines are moved to every other place they fit inside the
country (95 % range and maximum reported separately); fake high grounds are
drawn from the lower land, fake western-highlands, Tai, Comoe, lagoon and lakes
sets are matched band by band on elevation from all the land, and fake south and
far-north sets are matched on broad elevation bands from all the land. An outline
too large to fit anywhere else is stated rather than a range invented. Groups
overlap (western-highlands cells are high and west cells, lagoon cells are coast
cells); no two elevation bands overlap, and overlaps are printed. Power framing
recomputes, from the counted strokes, what each group would hold at parity and
at ratios measured in Nigeria, Burkina Faso and Niger.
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
CC = 'CI'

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
coast_border = border & (Y < 6.0); north_border = border & (Y >= 9.0)
coast = land & (Y < 6.0); south_inland = land & (Y >= 6.0) & (Y < 7.5)
south = land & (Y < 7.5); centre = land & (Y >= 7.5) & (Y < 9.0)
north = land & (Y >= 9.0) & (Y < 10.0); far_north = land & (Y >= 10.0); north_all = land & (Y >= 9.0)
west = land & (X < -6.0); midlon = land & (X >= -6.0) & (X < -4.0); east = land & (X >= -4.0)
high = ok & (elev >= 400); high300 = ok & (elev >= 300); lower = ok & (elev < 400)
west_highlands = ok & (Y >= 6.5) & (Y < 8.5) & (X >= -8.75) & (X < -7.0) & (elev >= 400)
nimba = ok & (Y >= 7.0) & (Y < 8.0) & (X >= -8.75) & (X < -8.0) & (elev >= 500)
tai = land & (Y >= 5.0) & (Y < 6.25) & (X >= -7.75) & (X < -6.5)
comoe = land & (Y >= 8.5) & (Y < 9.5) & (X >= -4.75) & (X < -3.75)
lagoon = land & (Y >= 5.0) & (Y < 5.5) & (X >= -4.5) & (X < -3.5)
def near(lat, lon, km):
    return land & (((Y - lat) * 111.2) ** 2 + ((X - lon) * 111.2 * np.cos(np.radians(lat))) ** 2 <= km ** 2)
kossou = near(7.03, -5.47, 50); buyo = near(6.25, -7.02, 40); lakes = kossou | buyo
abidjan = near(5.36, -4.01, 40); sanpedro = near(4.75, -6.64, 40)
bouake = near(7.69, -5.03, 40); korhogo = near(9.46, -5.63, 40)

print('land cells', int(land.sum()), '| with height known', int(ok.sum()), '| border', int(border.sum()),
      '| coast border', int(coast_border.sum()), '| interior', int(interior.sum()),
      '| coast', int(coast.sum()), '| south inland', int(south_inland.sum()),
      '| south', int(south.sum()), '| centre', int(centre.sum()), '| north', int(north.sum()),
      '| far north', int(far_north.sum()), '| west', int(west.sum()), '| east', int(east.sum()))
print('high >=400 m', int(high.sum()), '| >=300 m', int(high300.sum()), '| western highlands', int(west_highlands.sum()),
      '| Nimba', int(nimba.sum()), '| Tai', int(tai.sum()), '| Comoe', int(comoe.sum()),
      '| lagoon', int(lagoon.sum()), '| lakes', int(lakes.sum()), '| Kossou', int(kossou.sum()),
      '| Buyo', int(buyo.sum()), '| Abidjan', int(abidjan.sum()), '| San Pedro', int(sanpedro.sum()),
      '| Bouake', int(bouake.sum()), '| Korhogo', int(korhogo.sum()))
print('overlap: western highlands and high', int((west_highlands & high).sum()), '| lagoon and coast', int((lagoon & coast).sum()),
      '| coast border and south', int((coast_border & south).sum()), '| high and west', int((high & west).sum()),
      '| Comoe and centre/north', int((comoe & centre).sum()), int((comoe & north).sum()),
      '| lakes and south', int((lakes & south).sum()))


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
show('**South under 7.5 N, against the rest**', south, land & ~south)
show('Coast under 6.0 N, against the rest', coast, land & ~coast)
show('South inland 6.0 to 7.5 N, against the rest', south_inland, land & ~south_inland)
show('Coast against south inland', coast, south_inland)
show('Centre 7.5 to 9.0 N, against the rest', centre, land & ~centre)
show('North 9.0 to 10.0 N, against the rest', north, land & ~north)
show('**Far north at least 10.0 N, against the rest**', far_north, land & ~far_north)
show('South against far north', south, far_north)
show('South against north all at least 9.0 N', south, north_all)
show('Centre against far north', centre, far_north)
show('South against centre', south, centre)
show('West west of 6.0 W, against the rest', west, land & ~west)
show('Middle longitude 6.0 to 4.0 W, against the rest', midlon, land & ~midlon)
show('East at least 4.0 W, against the rest', east, land & ~east)
show('West against east', west, east)
show('**Border strip, against the interior**', border, interior)
show('Coast border strip, against the interior', coast_border, interior)
show('Coast border strip, against the rest of the south', coast_border, south & ~coast_border)
show('North border strip, against the interior', north_border, interior)
for label, ms in SEASONS:
    show(f'South against rest, {label}', south, land & ~south, ms)
    show(f'Far north against rest, {label}', far_north, land & ~far_north, ms)
    show(f'Coast against south inland, {label}', coast, south_inland, ms)
bands = [('At least 500 m', ok & (elev >= 500)),
         ('300 to 500 m', ok & (elev >= 300) & (elev < 500)),
         ('200 to 300 m', ok & (elev >= 200) & (elev < 300)),
         ('100 to 200 m', ok & (elev >= 100) & (elev < 200)),
         ('Under 100 m', ok & (elev < 100))]
low = bands[-1][1]
for name, m in bands[:-1]:
    show(f'{name}, against under 100 m', m, low)
show('**At least 400 m, pooled, against under 400 m**', high, lower)
show('At least 300 m, pooled, against under 300 m', high300, ok & ~high300)
show('Western highlands, against the lower land', west_highlands, lower)
show('Western highlands, against the rest of the west', west_highlands, west & ~west_highlands)
show('Mount Nimba country, against the lower land', nimba, lower)
for label, ms in SEASONS:
    show(f'At least 400 m against lower, {label}', high, lower, ms)
    show(f'Western highlands against lower land, {label}', west_highlands, lower, ms)
show('**Ebrie lagoon box, against the rest**', lagoon, land & ~lagoon)
show('Lagoon, against the rest of the coast', lagoon, coast & ~lagoon)
show('Abidjan coast country, against the rest', abidjan, land & ~abidjan)
show('Abidjan, against the rest of the coast', abidjan, coast & ~abidjan)
show('San Pedro coast country, against the rest', sanpedro, land & ~sanpedro)
show('San Pedro, against the rest of the coast', sanpedro, coast & ~sanpedro)
show('Tai forest country, against the rest', tai, land & ~tai)
show('Tai, against the rest of the south', tai, south & ~tai)
show('Comoe savanna country, against the rest', comoe, land & ~comoe)
show('Comoe, against the rest of the centre and north', comoe, (centre | north) & ~comoe)
show('**Lakes Kossou and Buyo pooled, against the rest**', lakes, land & ~lakes)
show('Lake Kossou country, against the rest', kossou, land & ~kossou)
show('Lake Buyo country, against the rest', buyo, land & ~buyo)
for label, ms in SEASONS:
    show(f'Lagoon against rest, {label}', lagoon, land & ~lagoon, ms)
    show(f'Tai against rest, {label}', tai, land & ~tai, ms)
    show(f'Comoe against rest, {label}', comoe, land & ~comoe, ms)
    show(f'Lakes against rest, {label}', lakes, land & ~lakes, ms)
show('Bouake country, against the rest', bouake, land & ~bouake)
show('Korhogo country, against the rest', korhogo, land & ~korhogo)

MAIN = (('south against rest', south, land & ~south), ('coast against rest', coast, land & ~coast),
        ('coast against south inland', coast, south_inland),
        ('far north against rest', far_north, land & ~far_north),
        ('south against far north', south, far_north), ('border against interior', border, interior),
        ('coast border against interior', coast_border, interior),
        ('high against lower', high, lower), ('western highlands against lower', west_highlands, lower),
        ('western highlands against rest of west', west_highlands, west & ~west_highlands),
        ('Nimba against lower', nimba, lower),
        ('lagoon against rest', lagoon, land & ~lagoon),
        ('lagoon against rest of coast', lagoon, coast & ~lagoon),
        ('Abidjan against rest', abidjan, land & ~abidjan),
        ('San Pedro against rest', sanpedro, land & ~sanpedro),
        ('Tai against rest', tai, land & ~tai),
        ('Tai against rest of south', tai, south & ~tai),
        ('Comoe against rest', comoe, land & ~comoe),
        ('lakes against rest', lakes, land & ~lakes),
        ('Kossou against rest', kossou, land & ~kossou),
        ('Buyo against rest', buyo, land & ~buyo),
        ('west against east', west, east), ('Bouake against rest', bouake, land & ~bouake),
        ('Korhogo against rest', korhogo, land & ~korhogo))
for nm, a, b in MAIN:
    for lab, ys in (('2019-2022', range(0, 4)), ('2023-2025', range(4, 7))):
        A = GY[list(ys)][..., a].sum() / KM2[a].sum(); B = GY[list(ys)][..., b].sum() / KM2[b].sum()
        print(f'sensitivity {nm} {lab}: pooled {A / B:.2f}')
for nm, a, b in MAIN[:10]:
    for lab, reg in (('south, centre under 7.5 N', Y < 7.5), ('centre, centre 7.5 to 9.0 N', (Y >= 7.5) & (Y < 9.0)),
                     ('north, centre at least 9.0 N', Y >= 9.0), ('west, centre west of 6.0 W', X < -6.0),
                     ('east, centre at least 4.0 W', X >= -4.0)):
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
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside Ivory Coast'); return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % range {np.percentile(R, 2.5):.2f} to {np.percentile(R, 97.5):.2f}, maximum {R.max():.2f} | '
          f'as high as the real one: {(R >= real).sum()} | as low: {(R <= real).sum()}')


chance('western highlands outline against the rest', west_highlands)
chance('Tai outline against the rest', tai)
chance('Comoe outline against the rest', comoe)
chance('lagoon outline against the rest', lagoon)
chance('coast outline against the rest', coast)
chance('far north outline against the rest', far_north)
chance('lakes outline against the rest', lakes)
chance('Abidjan outline against the rest', abidjan)
chance('Korhogo outline against the rest', korhogo)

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



fake('high grounds, from the cells under 400 m', high, lower, None)
fake('western highlands sets, elevation matched, from all the land', west_highlands, land, 'elevation')
fake('Tai sets, elevation matched, from all the land', tai, land, 'elevation')
fake('Comoe sets, elevation matched, from all the land', comoe, land, 'elevation')
fake('lagoon sets, elevation matched, from all the land', lagoon, land, 'elevation')
fake('lakes sets, elevation matched, from all the land', lakes, land, 'elevation')
fake('south sets, broad elevation matched, from all the land', south, land, 'broad')
fake('far north sets, broad elevation matched, from all the land', far_north, land, 'broad')

t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: centre {Y[k]:.3f} N, {X[k]:.3f} E, {t[k]:.3f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
k = np.unravel_index(np.where(land, t, 1e9).argmin(), t.shape)
print(f'quietest cell: centre {Y[k]:.3f} N, {X[k]:.3f} E, {t[k]:.3f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
for nm, m in (('border', border), ('interior', interior), ('coast_border', coast_border),
              ('coast', coast), ('south_inland', south_inland), ('south', south),
              ('centre', centre), ('north', north), ('far_north', far_north),
              ('west', west), ('midlon', midlon), ('east', east), ('high', high), ('high300', high300),
              ('west_highlands', west_highlands), ('nimba', nimba), ('tai', tai),
              ('comoe', comoe), ('lagoon', lagoon), ('lakes', lakes), ('kossou', kossou),
              ('buyo', buyo), ('abidjan', abidjan), ('sanpedro', sanpedro),
              ('bouake', bouake), ('korhogo', korhogo), ('land', land)):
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
print('strokes by latitude band %', [(f'{a}-{a + 1} N', round(100 * float(total[land & (Y >= a) & (Y < a + 1)].sum() / total[land].sum()), 1)) for a in range(4, 11)])
print('strokes by longitude band %', [(f'{a} to {a + 1}', round(100 * float(total[land & (X >= a) & (X < a + 1)].sum() / total[land].sum()), 1)) for a in (-9, -8, -7, -6, -5, -4, -3)])
# Power framing, recomputed from the counted strokes above: what each group would
# hold at parity with its comparison ground, and at ratios measured next door
# (Nigeria south under 8.5 N against the rest 1.95 and its coast south 2.55,
# Burkina Faso high ground at least 400 m against lower 1.62, Niger Air
# mountains against the land around 1.50, all FLASHMAP 2019-2025 in their
# test.md on main).
for nm, a, b, ref, refname in (
        ('south against rest', south, land & ~south, 1.95, "Nigeria's south step"),
        ('coast against rest', coast, land & ~coast, 2.55, "Nigeria's coast south"),
        ('far north against rest', far_north, land & ~far_north, 1.0, 'parity'),
        ('high ground against lower', high, lower, 1.62, "Burkina Faso's high ground"),
        ('western highlands against lower land', west_highlands, lower, 1.50, "Niger's Air mountains"),
        ('lagoon against rest', lagoon, land & ~lagoon, 1.0, 'parity'),
        ('Tai against rest', tai, land & ~tai, 1.50, "Niger's Air mountains"),
        ('Comoe against rest', comoe, land & ~comoe, 1.50, "Niger's Air mountains"),
        ('lakes against rest', lakes, land & ~lakes, 1.50, "Niger's Air mountains"),
        ('coast border against interior', coast_border, interior, 1.0, 'parity')):
    parity = dens(b) * KM2[a].sum()
    print(f'power {nm}: counted {round(float(total[a].sum()))} | at parity {round(float(parity))} '
          f'| at {refname} {ref}: {round(float(parity * ref))}')
# Quality forensics: busiest days, empty cells, odd against even years, and whether the
# daily counts show truncation (a cap such as 65535) or duplicated days.
day_tot = n[:, land].sum(1)
order = np.argsort(day_tot)[::-1]
print('forensics: days', len(days), '| days with no stroke in Ivory Coast', int((day_tot == 0).sum()),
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
print('forensics: duplicated non-empty days in the Ivory Coast cells', dups,
      '| most strokes on any duplicated day', dup_max)
odd = np.isin(yr, (2019, 2021, 2023, 2025))
a_, b_ = n[odd][:, land].sum(0) / KM2[land], n[~odd][:, land].sum(0) / KM2[land]
copied = [k for k, d in enumerate(days) if str(d) in ('2022-10-01', '2022-10-02')]
print('forensics: FLASHMAP copied day 2022-10-02 repeats 2022-10-01 in the whole world file;',
      'in the Ivory Coast cells that day holds', round(float(day_tot[copied[-1]])), 'strokes,',
      round(100 * float(day_tot[copied[-1]] / day_tot.sum()), 3), '% of the total,',
      'identical to the day before:', bool((n[copied[0], land] == n[copied[-1], land]).all()))
print('forensics: rank correlation, odd years against even years',
      round(float(np.corrcoef(a_.argsort().argsort(), b_.argsort().argsort())[0, 1]), 2),
      '| empty land cells', int((total[land] == 0).sum()), 'of', int(land.sum()))
