"""Sierra Leone: does lightning prefer the Atlantic coast and Freetown Peninsula,
the Loma and eastern highlands, the Gola forest or Outamba-Kilimi in the north,
or the Bumbuna reservoir and Lake Sonfon country?
Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the FLASHMAP file that fetch.py keeps)
The map data is FLASHMAP ground strokes per day on 0.25 degree cells (about 28 km
north-south and 27 to 28 km east-west over Sierra Leone), 2019-2025, lat/lon read as
south-west cell corners. The test runs on those native quarter-degree cells, not
on the finer 0.1 degree grid.csv, whose blocks only share the same counts out:
nothing here can see a mast, a peak, a town or a reservoir shore itself, and the
minimum feature these cells can show is a region tens of kilometres wide. A cell
counts as Sierra Leone if its centre is inside the repo border outline, taken exactly
as drawn (two rings, 116 and 10 points, 6.91 to 10.00 N, 13.29 to 10.28 W; the small
ring is Sherbro Island and the coast beside it as drawn); no cell was added by hand.
Its height is the mean of the 0.1 degree cells of elevation.csv whose centres lie
in it (cells with fewer than three such cells are left out of height groups).
Questions, all picked from the geography before any Sierra Leone group figures were
looked at, boxes and thresholds fixed in advance:
(1) South, centre and north (under 8.0 N, 8.0-9.0 N, at least 9.0 N), west, middle
and east longitude (west of 12.0 W, 12.0-11.0 W, at least 11.0 W), and the coastal
west west of 12.5 W against the rest and against the middle longitude.
(2) The border strip (land cells with a non-Sierra-Leone neighbour) against the
interior, the west border strip west of 12.5 W and the east border strip at least
11.0 W against the interior.
(3) High ground by elevation band, each band separate (under 100 m, 100-200,
200-300, 300-500, at least 500 m), pooled at least 400 m and at least 300 m, the
Loma Mountains (9.0-9.75 N, 11.75-11.0 W, at least 400 m; Mount Bintumani, about
1,945 m, is the highest ground), the eastern highlands around Kono and the Tingi
Hills (8.5-9.5 N, 11.0-10.25 W, at least 300 m) and the Freetown Peninsula
country (8.0-8.75 N, 13.5-13.0 W; no height threshold, because a quarter-degree
cell there mixes the peninsula mountains with sea-level Freetown).
(4) The Gola forest country in the south-east (7.0-7.75 N, 11.0-10.25 W),
Outamba-Kilimi country in the far north (9.5-10.0 N, 12.25-11.5 W), the Sherbro
and south-west coast country (7.0-8.0 N, 13.0-12.0 W), and the Bumbuna reservoir
(within 40 km of 9.07 N, 11.73 W) and Lake Sonfon (within 40 km of 9.42 N,
11.53 W), each and pooled; at 28 km cells these test lake and reservoir country,
not open water.
(5) Freetown, Bo, Kenema, Makeni and Koidu country (cells within 40 km), as a
town check at this coarse scale.
Method: each comparison is pooled and as a mean of yearly ratios, because
grouping can flip a result, with the years above 1 counted. Ranges (95 %) come
from resampling whole storm days (strokes arrive in storms, so single strokes
are not independent), and separately whole years and whole months, 2,000 times
each. Season splits (standard seasons; rainy May to November, peak July to
August, shoulder April-May and October-November, dry December to April - one
long rainy season, so these splits are shown rather than a single season
assumed), period halves and regional splits are shown for the main comparisons.
Chance: the Loma, eastern-highlands, Gola, Outamba, Sherbro, coastal-west, north,
lakes and town outlines are moved to every other place they fit inside the
country (95 % range and maximum reported separately); fake high grounds are
drawn from the lower land, fake Loma, Gola, Outamba, Sherbro and lakes sets are
matched band by band on elevation from all the land, and fake south and north
sets are matched on broad elevation bands from all the land. An outline too
large to fit anywhere else is stated rather than a range invented. Groups
overlap (Loma cells are high and north cells, peninsula cells are coastal-west
cells); no two elevation bands overlap, and overlaps are printed. Power framing
recomputes, from the counted strokes, what each group would hold at parity and
at ratios measured in Ivory Coast, Burkina Faso and Niger.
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
CC = 'SL'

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
west_border = border & (X < -12.5); east_border = border & (X >= -11.0)
south = land & (Y < 8.0); centre = land & (Y >= 8.0) & (Y < 9.0); north = land & (Y >= 9.0)
west = land & (X < -12.0); midlon = land & (X >= -12.0) & (X < -11.0); east = land & (X >= -11.0)
coast_west = land & (X < -12.5)
high = ok & (elev >= 400); high300 = ok & (elev >= 300); lower = ok & (elev < 400)
loma = ok & (Y >= 9.0) & (Y < 9.75) & (X >= -11.75) & (X < -11.0) & (elev >= 400)
east_high = ok & (Y >= 8.5) & (Y < 9.5) & (X >= -11.0) & (X < -10.25) & (elev >= 300)
peninsula = land & (Y >= 8.0) & (Y < 8.75) & (X >= -13.5) & (X < -13.0)
gola = land & (Y >= 7.0) & (Y < 7.75) & (X >= -11.0) & (X < -10.25)
outamba = land & (Y >= 9.5) & (Y < 10.0) & (X >= -12.25) & (X < -11.5)
sherbro = land & (Y >= 7.0) & (Y < 8.0) & (X >= -13.0) & (X < -12.0)
def near(lat, lon, km):
    return land & (((Y - lat) * 111.2) ** 2 + ((X - lon) * 111.2 * np.cos(np.radians(lat))) ** 2 <= km ** 2)
bumbuna = near(9.07, -11.73, 40); sonfon = near(9.42, -11.53, 40); lakes = bumbuna | sonfon
freetown = near(8.48, -13.23, 40); bo = near(7.96, -11.74, 40); kenema = near(7.88, -11.19, 40)
makeni = near(8.89, -12.04, 40); koidu = near(8.64, -10.97, 40)

print('land cells', int(land.sum()), '| with height known', int(ok.sum()), '| border', int(border.sum()),
      '| west border', int(west_border.sum()), '| east border', int(east_border.sum()), '| interior', int(interior.sum()),
      '| south', int(south.sum()), '| centre', int(centre.sum()), '| north', int(north.sum()),
      '| west', int(west.sum()), '| midlon', int(midlon.sum()), '| east', int(east.sum()),
      '| coast west', int(coast_west.sum()))
print('high >=400 m', int(high.sum()), '| >=300 m', int(high300.sum()), '| Loma', int(loma.sum()),
      '| east high', int(east_high.sum()), '| peninsula', int(peninsula.sum()), '| Gola', int(gola.sum()),
      '| Outamba', int(outamba.sum()), '| Sherbro', int(sherbro.sum()), '| lakes', int(lakes.sum()),
      '| Bumbuna', int(bumbuna.sum()), '| Sonfon', int(sonfon.sum()), '| Freetown', int(freetown.sum()),
      '| Bo', int(bo.sum()), '| Kenema', int(kenema.sum()), '| Makeni', int(makeni.sum()), '| Koidu', int(koidu.sum()))
print('overlap: Loma and high', int((loma & high).sum()), '| Loma and north', int((loma & north).sum()),
      '| peninsula and coast west', int((peninsula & coast_west).sum()), '| high and east', int((high & east).sum()),
      '| high and north', int((high & north).sum()), '| Gola and south', int((gola & south).sum()),
      '| lakes and north', int((lakes & north).sum()))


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
           ('rainy May to November', (5, 6, 7, 8, 9, 10, 11)), ('peak July to August', (7, 8)),
           ('shoulder April-May and October-November', (4, 5, 10, 11)), ('dry December to April', (12, 1, 2, 3, 4)))
print('| Cells | Cells | Strokes per km2 a year | Other cells | Strokes per km2 a year | Times the other cells | Range, storm days resampled | Range, years resampled | Range, months resampled |')
print('|---|---|---|---|---|---|---|---|---|')
show('**South under 8.0 N, against the rest**', south, land & ~south)
show('Centre 8.0 to 9.0 N, against the rest', centre, land & ~centre)
show('**North at least 9.0 N, against the rest**', north, land & ~north)
show('South against north', south, north)
show('Centre against north', centre, north)
show('South against centre', south, centre)
show('West west of 12.0 W, against the rest', west, land & ~west)
show('Middle longitude 12.0 to 11.0 W, against the rest', midlon, land & ~midlon)
show('East at least 11.0 W, against the rest', east, land & ~east)
show('West against east', west, east)
show('**Coastal west west of 12.5 W, against the rest**', coast_west, land & ~coast_west)
show('Coastal west against middle longitude', coast_west, midlon)
show('**Border strip, against the interior**', border, interior)
show('West border strip, against the interior', west_border, interior)
show('West border strip, against the rest of the west', west_border, west & ~west_border)
show('East border strip, against the interior', east_border, interior)
for label, ms in SEASONS:
    show(f'South against rest, {label}', south, land & ~south, ms)
    show(f'North against rest, {label}', north, land & ~north, ms)
    show(f'Coastal west against rest, {label}', coast_west, land & ~coast_west, ms)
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
show('Loma Mountains, against the lower land', loma, lower)
show('Loma, against the rest of the north', loma, north & ~loma)
show('Eastern highlands, against the lower land', east_high, lower)
show('Eastern highlands, against the rest of the east', east_high, east & ~east_high)
show('Freetown Peninsula country, against the lower land', peninsula, lower)
show('Peninsula, against the rest of the coastal west', peninsula, coast_west & ~peninsula)
for label, ms in SEASONS:
    show(f'At least 400 m against lower, {label}', high, lower, ms)
    show(f'Loma against lower land, {label}', loma, lower, ms)
show('**Gola forest country, against the rest**', gola, land & ~gola)
show('Gola, against the rest of the south', gola, south & ~gola)
show('Outamba-Kilimi country, against the rest', outamba, land & ~outamba)
show('Outamba, against the rest of the north', outamba, north & ~outamba)
show('Sherbro and south-west coast country, against the rest', sherbro, land & ~sherbro)
show('Sherbro, against the rest of the south', sherbro, south & ~sherbro)
show('**Bumbuna and Sonfon pooled, against the rest**', lakes, land & ~lakes)
show('Bumbuna reservoir country, against the rest', bumbuna, land & ~bumbuna)
show('Lake Sonfon country, against the rest', sonfon, land & ~sonfon)
for label, ms in SEASONS:
    show(f'Gola against rest, {label}', gola, land & ~gola, ms)
    show(f'Outamba against rest, {label}', outamba, land & ~outamba, ms)
    show(f'Sherbro against rest, {label}', sherbro, land & ~sherbro, ms)
    show(f'Lakes against rest, {label}', lakes, land & ~lakes, ms)
show('Freetown country, against the rest', freetown, land & ~freetown)
show('Bo country, against the rest', bo, land & ~bo)
show('Kenema country, against the rest', kenema, land & ~kenema)
show('Makeni country, against the rest', makeni, land & ~makeni)
show('Koidu country, against the rest', koidu, land & ~koidu)

MAIN = (('south against rest', south, land & ~south), ('centre against rest', centre, land & ~centre),
        ('west against rest', west, land & ~west), ('north against rest', north, land & ~north),
        ('south against north', south, north), ('coast west against rest', coast_west, land & ~coast_west),
        ('coast west against middle', coast_west, midlon), ('west against east', west, east),
        ('border against interior', border, interior),
        ('west border against interior', west_border, interior),
        ('east border against interior', east_border, interior),
        ('high against lower', high, lower), ('Loma against lower', loma, lower),
        ('Loma against rest of north', loma, north & ~loma),
        ('east high against lower', east_high, lower),
        ('east high against rest of east', east_high, east & ~east_high),
        ('peninsula against lower', peninsula, lower),
        ('peninsula against rest of coast west', peninsula, coast_west & ~peninsula),
        ('Gola against rest', gola, land & ~gola),
        ('Gola against rest of south', gola, south & ~gola),
        ('Outamba against rest', outamba, land & ~outamba),
        ('Outamba against rest of north', outamba, north & ~outamba),
        ('Sherbro against rest', sherbro, land & ~sherbro),
        ('Sherbro against rest of south', sherbro, south & ~sherbro),
        ('lakes against rest', lakes, land & ~lakes),
        ('Bumbuna against rest', bumbuna, land & ~bumbuna),
        ('Sonfon against rest', sonfon, land & ~sonfon),
        ('Freetown against rest', freetown, land & ~freetown), ('Bo against rest', bo, land & ~bo),
        ('Kenema against rest', kenema, land & ~kenema), ('Makeni against rest', makeni, land & ~makeni),
        ('Koidu against rest', koidu, land & ~koidu))
for nm, a, b in MAIN:
    for lab, ys in (('2019-2022', range(0, 4)), ('2023-2025', range(4, 7))):
        A = GY[list(ys)][..., a].sum() / KM2[a].sum(); B = GY[list(ys)][..., b].sum() / KM2[b].sum()
        print(f'sensitivity {nm} {lab}: pooled {A / B:.2f}')
for nm, a, b in MAIN[:10]:
    for lab, reg in (('south, centre under 8.0 N', Y < 8.0), ('centre, centre 8.0 to 9.0 N', (Y >= 8.0) & (Y < 9.0)),
                     ('north, centre at least 9.0 N', Y >= 9.0), ('west, centre west of 12.0 W', X < -12.0),
                     ('east, centre at least 11.0 W', X >= -11.0)):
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
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside Sierra Leone'); return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % range {np.percentile(R, 2.5):.2f} to {np.percentile(R, 97.5):.2f}, maximum {R.max():.2f} | '
          f'as high as the real one: {(R >= real).sum()} | as low: {(R <= real).sum()}')


chance('Loma outline against the rest', loma)
chance('eastern highlands outline against the rest', east_high)
chance('Gola outline against the rest', gola)
chance('Outamba outline against the rest', outamba)
chance('Sherbro outline against the rest', sherbro)
chance('coastal west outline against the rest', coast_west)
chance('north outline against the rest', north)
chance('south outline against the rest', south)
chance('lakes outline against the rest', lakes)
chance('Freetown outline against the rest', freetown)
chance('Kenema outline against the rest', kenema)
chance('Makeni outline against the rest', makeni)
chance('centre outline against the rest', centre)
chance('west outline against the rest', west)
chance('peninsula outline against the rest', peninsula)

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
fake('Loma sets, elevation matched, from all the land', loma, land, 'elevation')
fake('Gola sets, elevation matched, from all the land', gola, land, 'elevation')
fake('Outamba sets, elevation matched, from all the land', outamba, land, 'elevation')
fake('Sherbro sets, elevation matched, from all the land', sherbro, land, 'elevation')
fake('lakes sets, elevation matched, from all the land', lakes, land, 'elevation')
fake('south sets, broad elevation matched, from all the land', south, land, 'broad')
fake('north sets, broad elevation matched, from all the land', north, land, 'broad')
fake('Makeni sets, elevation matched, from all the land', makeni, land, 'elevation')
fake('centre sets, broad elevation matched, from all the land', centre, land, 'broad')
fake('west sets, broad elevation matched, from all the land', west, land, 'broad')

t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: centre {Y[k]:.3f} N, {X[k]:.3f} E, {t[k]:.3f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
k = np.unravel_index(np.where(land, t, 1e9).argmin(), t.shape)
print(f'quietest cell: centre {Y[k]:.3f} N, {X[k]:.3f} E, {t[k]:.3f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
for nm, m in (('border', border), ('interior', interior), ('west_border', west_border),
              ('east_border', east_border), ('south', south), ('centre', centre), ('north', north),
              ('west', west), ('midlon', midlon), ('east', east), ('coast_west', coast_west),
              ('high', high), ('high300', high300), ('loma', loma), ('east_high', east_high),
              ('peninsula', peninsula), ('gola', gola), ('outamba', outamba), ('sherbro', sherbro),
              ('lakes', lakes), ('bumbuna', bumbuna), ('sonfon', sonfon), ('freetown', freetown),
              ('bo', bo), ('kenema', kenema), ('makeni', makeni), ('koidu', koidu), ('land', land)):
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
print('strokes by longitude band %', [(f'{a} to {a + 1}', round(100 * float(total[land & (X >= a) & (X < a + 1)].sum() / total[land].sum()), 1)) for a in (-14, -13, -12, -11)])
# Power framing, recomputed from the counted strokes above: what each group would
# hold at parity with its comparison ground, and at ratios measured in lit
# neighbours (Ivory Coast Tai forest against the rest 1.41 and its far north
# against the rest 1.58, Burkina Faso high ground at least 400 m against lower
# 1.62, Niger Air mountains against the land around 1.50, all FLASHMAP
# 2019-2025 in their test.md on main).
for nm, a, b, ref, refname in (
        ('south against rest', south, land & ~south, 1.58, "Ivory Coast's far north step"),
        ('north against rest', north, land & ~north, 1.58, "Ivory Coast's far north step"),
        ('coastal west against rest', coast_west, land & ~coast_west, 1.41, "Ivory Coast's Tai forest"),
        ('high ground against lower', high, lower, 1.62, "Burkina Faso's high ground"),
        ('Loma against lower land', loma, lower, 1.50, "Niger's Air mountains"),
        ('eastern highlands against lower land', east_high, lower, 1.50, "Niger's Air mountains"),
        ('peninsula against lower land', peninsula, lower, 1.50, "Niger's Air mountains"),
        ('Gola against rest', gola, land & ~gola, 1.41, "Ivory Coast's Tai forest"),
        ('Outamba against rest', outamba, land & ~outamba, 1.41, "Ivory Coast's Tai forest"),
        ('Sherbro against rest', sherbro, land & ~sherbro, 1.41, "Ivory Coast's Tai forest"),
        ('lakes against rest', lakes, land & ~lakes, 1.50, "Niger's Air mountains"),
        ('west border against interior', west_border, interior, 1.0, 'parity')):
    parity = dens(b) * KM2[a].sum()
    print(f'power {nm}: counted {round(float(total[a].sum()))} | at parity {round(float(parity))} '
          f'| at {refname} {ref}: {round(float(parity * ref))}')
# Quality forensics: busiest days, empty cells, odd against even years, and whether the
# daily counts show truncation (a cap such as 65535) or duplicated days.
day_tot = n[:, land].sum(1)
order = np.argsort(day_tot)[::-1]
print('forensics: days', len(days), '| days with no stroke in Sierra Leone', int((day_tot == 0).sum()),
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
print('forensics: duplicated non-empty days in the Sierra Leone cells', dups,
      '| most strokes on any duplicated day', dup_max)
odd = np.isin(yr, (2019, 2021, 2023, 2025))
a_, b_ = n[odd][:, land].sum(0) / KM2[land], n[~odd][:, land].sum(0) / KM2[land]
copied = [k for k, d in enumerate(days) if str(d) in ('2022-10-01', '2022-10-02')]
print('forensics: FLASHMAP copied day 2022-10-02 repeats 2022-10-01 in the whole world file;',
      'in the Sierra Leone cells that day holds', round(float(day_tot[copied[-1]])), 'strokes,',
      round(100 * float(day_tot[copied[-1]] / day_tot.sum()), 3), '% of the total,',
      'identical to the day before:', bool((n[copied[0], land] == n[copied[-1], land]).all()))
print('forensics: rank correlation, odd years against even years',
      round(float(np.corrcoef(a_.argsort().argsort(), b_.argsort().argsort())[0, 1]), 2),
      '| empty land cells', int((total[land] == 0).sum()), 'of', int(land.sum()))
