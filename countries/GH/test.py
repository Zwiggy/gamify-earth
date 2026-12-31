"""Ghana: does lightning prefer the wet south-west forest over the northern savanna,
the eastern highlands, or Lake Volta?
Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the FLASHMAP file that fetch.py keeps)
The map data is FLASHMAP ground strokes per day on 0.25 degree cells (about 28 km
north-south and 28 km east-west over Ghana), 2019-2025, lat/lon read as
south-west cell corners. The test runs on those native quarter-degree cells, not
on the finer 0.1 degree grid.csv, whose blocks only share the same counts out:
nothing here can see a mast, a peak, a town or a single lake shore, and the
minimum feature these cells can show is a region tens of kilometres wide. A cell
counts as Ghana if its centre is inside the repo border outline, taken exactly
as drawn (one ring, 213 points, 4.76 to 11.17 N, 3.24 W to 1.19 E); no cell was
added by hand. Its height is the mean of the 0.1 degree cells of elevation.csv
whose centres lie in it (cells with fewer than three such cells are left out of
height groups).
Questions, all picked from the geography before any Ghana group figures were
looked at, boxes and thresholds fixed in advance:
(1) South against north: coast south of 6.0 N, south south of 6.5 N, centre
6.5-8.5 N, north at least 8.5 N, far north at least 10.0 N, and west (west of
1.5 W), middle longitude and east (at least 0.0 E) thirds, and the south-west
forest country (south of 7.0 N, west of 2.0 W).
(2) The border strip (land cells with a non-Ghana neighbour, which on the south
is the sea coast) against the interior, the coast border strip (border cells
south of 6.5 N) against the interior and against the rest of the south, and the
north border strip (border cells at least 9.5 N) against the interior.
(3) High ground by elevation band, each band separate (under 100 m, 100-200,
200-300, at least 300 m), pooled at least 300 m, the eastern highlands (the
Togo-Atakora country, 6.5-8.5 N, 0.0-1.25 E, at least 300 m; Afadjato, 885 m, is
the highest point), the Kwahu-Atiwa country (6.0-7.5 N, 1.25 W to 0.0, at least
300 m), and the Gambaga scarp country in the north-east (at least 9.5 N, at
least 0.5 W).
(4) Lake Volta: cells within 45 km of three points along the lake (8.0 N 0.20 E,
7.3 N 0.05 E, 6.6 N 0.0 E) pooled, the Akosombo country (within 40 km of
6.30 N, 0.05 E), and the eastern Volta basin (at least 0.0 E, 6.5-9.0 N). The
lake is long and narrow against a 28 km cell, so this tests the lake country,
not open water alone.
(5) Accra, Kumasi, Tamale and Takoradi country (cells within 40 km), as a city
check at this coarse scale.
Method: each comparison is pooled and as a mean of yearly ratios, because
grouping can flip a result, with the years above 1 counted. Ranges (95 %) come
from resampling whole storm days (strokes arrive in storms, so single strokes
are not independent), and separately whole years and whole months, 2,000 times
each. Season splits (the south's first rains March-June and second rains
September-November, the July-August break, the dry December-February, the
June-September monsoon, shoulder May and October, dry November-April), standard
seasons, period halves and regional splits are shown for the main comparisons.
Chance: the Lake Volta, eastern highlands, south, north, coast and city outlines
are moved to every other place they fit inside the country (95 % range and
maximum reported separately); fake high grounds are drawn from the lower land,
fake eastern-highlands, Lake Volta and coast sets are matched band by band on
elevation from all the land, and fake south and north sets are matched on broad
elevation bands from the rest of the land. An outline too large to fit anywhere
else is stated rather than a range invented. Groups overlap (eastern-highland
cells are centre and high cells); no two elevation bands overlap, and overlaps
are printed. Power framing recomputes, from the counted strokes, what each group
would hold at parity and at ratios measured in neighbours. Quality forensics
(busiest days, empty cells, odd against even years, duplicates and truncation)
are printed last."""
import csv, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
RNG = np.random.default_rng(1)
CC = 'GH'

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
coast_border = border & (Y < 6.5); north_border = border & (Y >= 9.5)
coast = land & (Y < 6.0); south = land & (Y < 6.5)
centre = land & (Y >= 6.5) & (Y < 8.5); north = land & (Y >= 8.5); far_north = land & (Y >= 10.0)
west = land & (X < -1.5); midlon = land & (X >= -1.5) & (X < 0.0); east = land & (X >= 0.0)
sw_forest = land & (Y < 7.0) & (X < -2.0)
high = ok & (elev >= 300); lower = ok & (elev < 300)
east_high = ok & (Y >= 6.5) & (Y < 8.5) & (X >= 0.0) & (X < 1.25) & (elev >= 300)
kwahu = ok & (Y >= 6.0) & (Y < 7.5) & (X >= -1.25) & (X < 0.0) & (elev >= 300)
gambaga = land & (Y >= 9.5) & (X >= -0.5)
def near(lat, lon, km):
    return land & (((Y - lat) * 111.2) ** 2 + ((X - lon) * 111.2 * np.cos(np.radians(lat))) ** 2 <= km ** 2)
volta = near(8.0, 0.20, 45) | near(7.3, 0.05, 45) | near(6.6, 0.0, 45)
akosombo = near(6.30, 0.05, 40)
volta_basin = land & (X >= 0.0) & (Y >= 6.5) & (Y < 9.0)
accra = near(5.60, -0.19, 40); kumasi = near(6.69, -1.62, 40)
tamale = near(9.40, -0.84, 40); takoradi = near(4.90, -1.76, 40)

print('land cells', int(land.sum()), '| with height known', int(ok.sum()), '| border', int(border.sum()),
      '| coast border', int(coast_border.sum()), '| interior', int(interior.sum()),
      '| coast', int(coast.sum()), '| south', int(south.sum()), '| centre', int(centre.sum()),
      '| north', int(north.sum()), '| far north', int(far_north.sum()),
      '| west', int(west.sum()), '| east', int(east.sum()))
print('high >=300 m', int(high.sum()), '| eastern highlands', int(east_high.sum()), '| Kwahu-Atiwa', int(kwahu.sum()),
      '| Gambaga', int(gambaga.sum()), '| SW forest', int(sw_forest.sum()),
      '| Lake Volta', int(volta.sum()), '| Akosombo', int(akosombo.sum()), '| Volta basin', int(volta_basin.sum()),
      '| Accra', int(accra.sum()), '| Kumasi', int(kumasi.sum()), '| Tamale', int(tamale.sum()),
      '| Takoradi', int(takoradi.sum()))
print('overlap: eastern highlands and high', int((east_high & high).sum()),
      '| eastern highlands and centre', int((east_high & centre).sum()),
      '| Volta and centre', int((volta & centre).sum()), '| Volta and high', int((volta & high).sum()),
      '| coast border and south', int((coast_border & south).sum()), '| high and north', int((high & north).sum()),
      '| SW forest and coast', int((sw_forest & coast).sum()))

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
           ('first rains March to June', (3, 4, 5, 6)), ('July to August break', (7, 8)),
           ('second rains September to November', (9, 10, 11)), ('monsoon June to September', (6, 7, 8, 9)),
           ('shoulder May and October', (5, 10)), ('dry November to April', (11, 12, 1, 2, 3, 4)))
print('| Cells | Cells | Strokes per km2 a year | Other cells | Strokes per km2 a year | Times the other cells | Range, storm days resampled | Range, years resampled | Range, months resampled |')
print('|---|---|---|---|---|---|---|---|---|')
show('**South of 6.5 N, against the rest**', south, land & ~south)
show('Coast, south of 6.0 N, against the rest', coast, land & ~coast)
show('Coast, against the south inland 6.0 to 7.5 N', coast, land & (Y >= 6.0) & (Y < 7.5))
show('Centre, 6.5 to 8.5 N, against the rest', centre, land & ~centre)
show('**North, at least 8.5 N, against the rest**', north, land & ~north)
show('Far north, at least 10.0 N, against the rest', far_north, land & ~far_north)
show('South against north', south, north)
show('Centre against north', centre, north)
show('South against centre', south, centre)
show('West, west of 1.5 W, against the rest', west, land & ~west)
show('Middle longitude, 1.5 W to 0.0, against the rest', midlon, land & ~midlon)
show('East, at least 0.0 E, against the rest', east, land & ~east)
show('West against east', west, east)
show('South-west forest, against the rest', sw_forest, land & ~sw_forest)
show('South-west forest, against the rest of the south', sw_forest, south & ~sw_forest)
show('**Border strip, against the interior**', border, interior)
show('Coast border strip, against the interior', coast_border, interior)
show('Coast border strip, against the rest of the south', coast_border, south & ~coast_border)
show('North border strip, against the interior', north_border, interior)
for label, ms in SEASONS:
    show(f'South against rest, {label}', south, land & ~south, ms)
    show(f'North against rest, {label}', north, land & ~north, ms)
    show(f'Coast border against interior, {label}', coast_border, interior, ms)
bands = [('At least 300 m', ok & (elev >= 300)),
         ('200 to 300 m', ok & (elev >= 200) & (elev < 300)),
         ('100 to 200 m', ok & (elev >= 100) & (elev < 200)),
         ('Under 100 m', ok & (elev < 100))]
low = bands[-1][1]
for name, m in bands[:-1]:
    show(f'{name}, against under 100 m', m, low)
show('**At least 300 m, pooled, against under 300 m**', high, lower)
show('Eastern highlands, against the lower land', east_high, lower)
show('Eastern highlands, against the rest of the centre', east_high, centre & ~east_high)
show('Kwahu-Atiwa country, against the lower land', kwahu, lower)
show('Gambaga scarp country, against the rest', gambaga, land & ~gambaga)
show('Gambaga, against the rest of the north', gambaga, north & ~gambaga)
for label, ms in SEASONS:
    show(f'At least 300 m against lower, {label}', high, lower, ms)
    show(f'Eastern highlands against lower land, {label}', east_high, lower, ms)
show('**Lake Volta country, against the rest**', volta, land & ~volta)
show('Lake Volta, against the rest of the centre', volta, centre & ~volta)
show('Akosombo country, against the rest', akosombo, land & ~akosombo)
show('Eastern Volta basin, against the rest', volta_basin, land & ~volta_basin)
for label, ms in SEASONS:
    show(f'Lake Volta against rest, {label}', volta, land & ~volta, ms)
show('Accra country, against the rest', accra, land & ~accra)
show('Kumasi country, against the rest', kumasi, land & ~kumasi)
show('Tamale country, against the rest', tamale, land & ~tamale)
show('Takoradi country, against the rest', takoradi, land & ~takoradi)

MAIN = (('south against rest', south, land & ~south), ('coast against rest', coast, land & ~coast),
        ('north against rest', north, land & ~north), ('south against north', south, north),
        ('border against interior', border, interior),
        ('coast border against interior', coast_border, interior),
        ('high against lower', high, lower), ('eastern highlands against lower', east_high, lower),
        ('eastern highlands against rest of centre', east_high, centre & ~east_high),
        ('Kwahu-Atiwa against lower', kwahu, lower), ('Gambaga against rest', gambaga, land & ~gambaga),
        ('SW forest against rest', sw_forest, land & ~sw_forest),
        ('Lake Volta against rest', volta, land & ~volta),
        ('Volta basin against rest', volta_basin, land & ~volta_basin),
        ('west against east', west, east), ('Accra against rest', accra, land & ~accra),
        ('Kumasi against rest', kumasi, land & ~kumasi), ('Tamale against rest', tamale, land & ~tamale),
        ('Takoradi against rest', takoradi, land & ~takoradi))
for nm, a, b in MAIN:
    for lab, ys in (('2019-2022', range(0, 4)), ('2023-2025', range(4, 7))):
        A = GY[list(ys)][..., a].sum() / KM2[a].sum(); B = GY[list(ys)][..., b].sum() / KM2[b].sum()
        print(f'sensitivity {nm} {lab}: pooled {A / B:.2f}')
for nm, a, b in MAIN[:12]:
    for lab, reg in (('south, centre under 6.5 N', Y < 6.5), ('centre, 6.5 to 8.5 N', (Y >= 6.5) & (Y < 8.5)),
                     ('north, centre at least 8.5 N', Y >= 8.5), ('west, centre under 1.5 W', X < -1.5),
                     ('east, centre at least 1.5 W', X >= -1.5)):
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
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside Ghana'); return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % range {np.percentile(R, 2.5):.2f} to {np.percentile(R, 97.5):.2f}, maximum {R.max():.2f} | '
          f'as high as the real one: {(R >= real).sum()} | as low: {(R <= real).sum()}')

chance('Lake Volta outline against the rest', volta)
chance('eastern highlands outline against the rest', east_high)
chance('south outline against the rest', south)
chance('north outline against the rest', north)
chance('coast outline against the rest', coast)
chance('Accra outline against the rest', accra)
chance('Kumasi outline against the rest', kumasi)
chance('Tamale outline against the rest', tamale)
chance('Takoradi outline against the rest', takoradi)

ELEV_BANDS = [(300, 1e9), (200, 300), (100, 200), (-1e9, 100)]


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
fake('eastern highlands sets, elevation matched, from all the land', east_high, land, 'elevation')
fake('Lake Volta sets, elevation matched, from all the land', volta, land, 'elevation')
fake('coast sets, elevation matched, from all the land', coast, land, 'elevation')
fake('south sets, broad elevation matched, from the rest of the land', south, land & ~south, 'broad')
fake('north sets, broad elevation matched, from the rest of the land', north, land & ~north, 'broad')

t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: centre {Y[k]:.3f} N, {X[k]:.3f} E, {t[k]:.3f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
k = np.unravel_index(np.where(land, t, 1e9).argmin(), t.shape)
print(f'quietest cell: centre {Y[k]:.3f} N, {X[k]:.3f} E, {t[k]:.3f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
for nm, m in (('border', border), ('interior', interior), ('coast border', coast_border), ('coast', coast),
              ('south', south), ('centre', centre), ('north', north), ('far north', far_north),
              ('west', west), ('east', east), ('SW forest', sw_forest), ('high', high),
              ('eastern highlands', east_high), ('Kwahu-Atiwa', kwahu), ('Gambaga', gambaga),
              ('Lake Volta', volta), ('Akosombo', akosombo), ('Volta basin', volta_basin),
              ('Accra', accra), ('Kumasi', kumasi), ('Tamale', tamale), ('Takoradi', takoradi), ('land', land)):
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
print('strokes by latitude band %', [(f'{a}-{a + 1} N', round(100 * float(total[land & (Y >= a) & (Y < a + 1)].sum() / total[land].sum()), 1)) for a in range(4, 12)])
print('strokes by longitude band %', [(f'{a} to {a + 1}', round(100 * float(total[land & (X >= a) & (X < a + 1)].sum() / total[land].sum()), 1)) for a in range(-4, 2)])
print('density by latitude band', [(f'{a}-{a + 1} N', round(float(total[land & (Y >= a) & (Y < a + 1)].sum() / KM2[land & (Y >= a) & (Y < a + 1)].sum() / len(years)), 3)) for a in range(4, 12) if (land & (Y >= a) & (Y < a + 1)).sum()])
# Power framing, recomputed from the counted strokes above: what each group would
# hold at parity with its comparison ground, and at ratios measured next door
# (Niger Air mountains against the land around 1.50, Burkina Faso Volta lakes
# country 0.88 against the rest, Benin lagoon country 1.35 against the rest,
# all FLASHMAP 2019-2025 in their test.md).
for nm, a, b, ref, refname in (
        ('south against rest', south, land & ~south, 1.42, "Burkina Faso's south"),
        ('north against rest', north, land & ~north, 1.0, 'parity'),
        ('high ground against lower', high, lower, 1.50, "Niger's Air mountains"),
        ('eastern highlands against lower land', east_high, lower, 1.50, "Niger's Air mountains"),
        ('Lake Volta against rest', volta, land & ~volta, 1.35, "Benin's lagoon country"),
        ('Lake Volta against rest, Air ratio', volta, land & ~volta, 1.50, "Niger's Air mountains"),
        ('coast border against interior', coast_border, interior, 1.0, 'parity')):
    parity = dens(b) * KM2[a].sum()
    print(f'power {nm}: counted {round(float(total[a].sum()))} | at parity {round(float(parity))} '
          f'| at {refname} {ref}: {round(float(parity * ref))}')
# Quality forensics: busiest days, empty cells, odd against even years, and whether the
# daily counts show truncation (a cap such as 65535) or duplicated days. The copied
# day 2 October 2022 repeating 1 October is quantified for Ghana's cells on its own.
day_tot = n[:, land].sum(1)
order = np.argsort(day_tot)[::-1]
print('forensics: days', len(days), '| days with no stroke in Ghana', int((day_tot == 0).sum()),
      '| share on the ten busiest days %', round(100 * float(day_tot[order[:10]].sum() / day_tot.sum()), 1),
      '| busiest day', days[order[0]], round(float(day_tot[order[0]])),
      '| largest cell-day in box', round(float(n.max())), '| negative counts', int((n < 0).sum()),
      '| non-integer counts', int((n != np.round(n)).sum()))
i1 = days.index(__import__('datetime').date(2022, 10, 1)); i2 = days.index(__import__('datetime').date(2022, 10, 2))
print('forensics: copied day 2022-10-02 in Ghana cells', round(float(day_tot[i2])),
      'strokes, 2022-10-01', round(float(day_tot[i1])),
      '| identical in Ghana cells', bool((n[i1, land] == n[i2, land]).all()),
      '| share of seven years %', round(100 * float(day_tot[i2] / day_tot.sum()), 3))
seen = {}
dups = 0; dup_max = 0
for k in range(len(days)):
    key = n[k, land].tobytes()
    if key in seen and day_tot[k] > 0:
        dups += 1; dup_max = max(dup_max, int(day_tot[k]))
    seen[key] = k
print('forensics: duplicated non-empty days in the Ghana cells', dups,
      '| most strokes on any duplicated day', dup_max)
odd = np.isin(yr, (2019, 2021, 2023, 2025))
a_, b_ = n[odd][:, land].sum(0) / KM2[land], n[~odd][:, land].sum(0) / KM2[land]
print('forensics: rank correlation, odd years against even years',
      round(float(np.corrcoef(a_.argsort().argsort(), b_.argsort().argsort())[0, 1]), 2),
      '| empty land cells', int((total[land] == 0).sum()), 'of', int(land.sum()))
