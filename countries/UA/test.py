"""Ukraine: does lightning prefer the Carpathians, the Black Sea coast, the Dnipro and its reservoirs, the southern steppe, or the northern Polissia? Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the WGLC file that fetch.py keeps)
The data is a count per month and cell of about 9 km, so masts cannot be tested; the minimum
feature these cells can show is a mountain range, a coast, a wide river corridor, a large
reservoir or lake, a steppe or a forest lowland.
Questions, all picked before any figures were looked at, boxes, thresholds and river lines
fixed in advance from the map of the mountains, coast, river, reservoirs, steppe and
Polissia: the high ground against the low land, with Ukraine's own bands (at least 1000 m,
then 700-1000, 500-700, 300-500, 200-300 and 100-200 m, against the under-100 m land,
pooled at least 500 m against under 500 m, and at least 300 m against under 300 m); the
Carpathians (cells centred 47.8-49.7 N, 22.0-26.3 E, mean elevation at least 500 m) against
the rest of the country, with the bands inside that box shown separately (at least 1000 m,
700-1000 and 500-700 m against the under-500 m land in the box) and pooled; the Black Sea
and Sea of Azov coast as paired cells, coastal land cells (land share under 0.9 in
elevation.csv, centres at or south of 47.2 N and at or east of 28.0 E) each paired with the
sea cell 0.3 degrees due south of it where that cell is sea (inside no country's outline)
and with the land cell 0.5 degrees due north of it where that cell is Ukrainian land, so
coast against paired sea and coast against paired inland land are compared on the same
longitudes; the Dnipro river corridor, cells whose centre lies within 0.12 degrees of a
fixed line down the river (the points are in the code), against the rest; the Dnipro
reservoirs (Kyiv, Kaniv, Kremenchuk, Kamianske, Dnipro and Kakhovka, tight boxes round
the water, shore and water cells together, Kakhovka in two boxes along its diagonal), the three largest separately and all six pooled, against the rest; the
Shatsk lakes in the north-west and the Danube lakes in the south-west, separately and
pooled, against the rest; the southern steppe (45.5-47.3 N, 28.5-39.8 E, under 150 m)
against the other under-150 m land; the Polissia lowland in the north (50.9-52.4 N,
23.0-33.0 E, under 200 m) against the rest and against the centre; and the north (centres
at or north of 50.5 N) against the south (at or south of 47.0 N), and the west (west of
27 E) against the east (at or east of 35 E).
The border outline is taken as drawn in the repo border file, the whole of it, two rings:
the main ring runs east to 40.13 E, including the Donbas, and its southern edge in the
33-35 E stretch stops at the Crimean isthmus at about 45.7-46.2 N, so the Crimean
peninsula south of that line is not inside the outline as drawn; the small second ring is
the Tendra and Kinburn spit coast. No cell is added or removed by hand.
War and data quality, stated plainly: this country has been at war since 2022, and that is
a data-quality question here, nothing else. Explosions and artillery are unlikely to mimic
the electromagnetic signatures of cloud-to-ground strokes, so false positives from them are
not expected; but sensor, power, coverage and detection-efficiency changes since 2022 are
possible in any ground network that hears Ukraine, so every headline result is also shown
split 2010-2021 against 2022-2025, with the counted strokes by year and region, and a quiet
east or south in the later years is not read as climate alone.
Method: the 0.1 degree cells of the grid are grouped by their mean elevation
(elevation.csv, from the Copernicus DEM, see test.md; sampled points above sea level count
as land, so reservoir and lake surfaces count too), each band shown separately. Each group
is compared pooled and as a mean of yearly ratios, because grouping can flip a result. The
ranges (95 %) come from resampling whole years, and separately whole months, 2,000 times:
strokes arrive in storms, so single strokes are not independent, and with monthly data the
year and the month are the clusters that can be resampled. That is the monthly-data
adaptation of resampling whole storm days.
Chance: the Carpathian, coast, Dnipro corridor, pooled reservoir, pooled lake, steppe and
Polissia outlines are each moved to every other place they fit inside the country outline
(range and maximum reported separately; the moved sums are worked out by convolution, which
gives the same sums as placing the outline at each offset in turn); fake high grounds are
same-size sets drawn from the cells under 500 m; fake Carpathians, fake Dnipro corridors,
fake reservoirs, fake lakes and fake Polissias are same-size sets matched band by band on
the real group's elevation bands (500 m and over, 300-500, 200-300, 100-200, under 100 m),
drawn from the land outside the group where a matched set fits there and from all the land
where it does not (the script says which); fake steppes are same-size sets drawn from the
under-150 m land outside the steppe; fake coasts are same-size sets drawn from the other
shore cells (land share under 0.99) outside the coast group. Each fake is compared in the
same way as the real group.
Sensitivity: the main ratios are also shown for 2010-2021 against 2022-2025 and for the
two period halves 2010-2017 and 2018-2025, the high ratio west and east of 27 E, the
Carpathian ratio in the west and east halves of its box, the coast ratio west and east of
33 E, the Dnipro ratio north and south of 49 N, and the steppe ratio west and east of 33 E.
No two elevation bands overlap, so no stroke is counted twice within any grouping. The
reservoir boxes lie on the Dnipro, so reservoir and corridor cells can overlap and are
never added together."""
import csv, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
from grid import keep, regrid
RNG = np.random.default_rng(1)
E = 1e-6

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


def box(la0, la1, lo0, lo1):
    return land & (Y >= la0 - E) & (Y <= la1 + E) & (X >= lo0 - E) & (X <= lo1 + E)


def corridor(points):
    """Land cells whose centre is within 0.12 degrees of the line through the points (lat, lon)."""
    d = np.full(land.shape, 1e9)
    px, py = X * np.cos(np.radians(49.0)), Y
    for (a0, o0), (a1, o1) in zip(points, points[1:]):
        x0, y0 = o0 * np.cos(np.radians(49.0)), a0
        x1, y1 = o1 * np.cos(np.radians(49.0)), a1
        t = np.clip(((px - x0) * (x1 - x0) + (py - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1)
        d = np.minimum(d, np.hypot(px - (x0 + t * (x1 - x0)), py - (y0 + t * (y1 - y0))))
    return land & (d <= 0.12)


DNIPRO = [(51.5, 30.6), (50.45, 30.55), (49.9, 31.4), (49.1, 32.2), (48.7, 33.6),
          (48.45, 35.0), (47.85, 35.15), (47.55, 34.4), (46.75, 33.35), (46.65, 32.6)]
carp_box = box(47.8, 49.7, 22.0, 26.3)
carpathians = carp_box & (elev >= 500)
low = land & (elev < 100)
high = land & (elev >= 500)
dnipro = corridor(DNIPRO)
RESERVOIRS = {'Kyiv reservoir': [(50.75, 51.05, 30.45, 30.75)], 'Kaniv reservoir': [(49.75, 50.05, 31.35, 31.65)],
              'Kremenchuk reservoir': [(49.05, 49.3, 32.35, 32.95)], 'Kamianske reservoir': [(48.65, 48.9, 34.15, 34.85)],
              'Dnipro reservoir': [(48.0, 48.35, 35.05, 35.35)],
              'Kakhovka reservoir': [(46.75, 47.15, 33.35, 34.05), (47.15, 47.55, 34.05, 34.75)]}
res = {}
for nm, boxes in RESERVOIRS.items():
    m = np.zeros(land.shape, bool)
    for b in boxes:
        m |= box(*b)
    res[nm] = m
reservoirs = np.zeros(land.shape, bool)
for m in res.values():
    reservoirs |= m
shatsk = box(51.45, 51.65, 23.8, 24.1)
danube_lakes = box(45.35, 45.75, 28.65, 29.15) | box(45.55, 45.85, 29.55, 29.85)
lakes = shatsk | danube_lakes
steppe = box(45.5, 47.3, 28.5, 39.8) & (elev < 150)
polissia = box(50.9, 52.4, 23.0, 33.0) & (elev < 200)
north = land & (Y >= 50.5 - E); south = land & (Y <= 47.0 + E)
centre = land & ~north & ~south
west = land & (X < 27.0); east = land & (X >= 35.0)

# Paired coast: coastal land cells, the sea cell 0.3 degrees south, the land cell 0.5 degrees north.
anyland = np.zeros(land.shape, bool)
for cc, b in BORDERS.items():
    pts = np.array([p for r in b['rings'] for p in r])
    if pts[:, 0].max() < W[0] or pts[:, 0].min() > W[-1] + .1 or pts[:, 1].max() < S[0] or pts[:, 1].min() > S[-1] + .1:
        continue
    for r in b['rings']:
        rr = np.array(r)
        if rr[:, 0].max() < W[0] or rr[:, 0].min() > W[-1] + .1 or rr[:, 1].max() < S[0] or rr[:, 1].min() > S[-1] + .1:
            continue
        anyland |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()]).reshape(X.shape)
coast_all = land & (share < 0.9) & (Y <= 47.2 + E) & (X >= 28.0 - E)
coast = np.zeros(land.shape, bool); sea = np.zeros(land.shape, bool); inland = np.zeros(land.shape, bool)
for i, j in zip(*coast_all.nonzero()):
    if i >= 3 and not anyland[i - 3, j] and not sea[i - 3, j]:
        coast[i, j] = True; sea[i - 3, j] = True
for i, j in zip(*coast.nonzero()):
    if i + 5 < land.shape[0] and land[i + 5, j] and not coast[i + 5, j]:
        inland[i + 5, j] = True
print('land cells', int(land.sum()), '| Carpathian cells', int(carpathians.sum()),
      '| high cells', int(high.sum()), '| coast cells', int(coast.sum()),
      '| paired sea cells', int(sea.sum()), '| paired inland cells', int(inland.sum()),
      '| Dnipro corridor cells', int(dnipro.sum()),
      '| reservoir cells', {nm: int(m.sum()) for nm, m in res.items()},
      '| pooled reservoir cells', int(reservoirs.sum()),
      '| Shatsk cells', int(shatsk.sum()), '| Danube lake cells', int(danube_lakes.sum()),
      '| pooled lake cells', int(lakes.sum()), '| steppe cells', int(steppe.sum()),
      '| Polissia cells', int(polissia.sum()), '| north cells', int(north.sum()),
      '| south cells', int(south.sum()), '| west cells', int(west.sum()), '| east cells', int(east.sum()),
      '| mean elevation carpathians/coast/dnipro/reservoirs/lakes/steppe/polissia/north/south',
      [round(float(elev[m].mean())) for m in (carpathians, coast, dnipro, reservoirs, lakes, steppe, polissia, north, south)])


def ratio_range(a, b, sel=slice(None)):
    """Strokes per km2 in cells a against cells b, with year- and month-resampled ranges."""
    A = GY[:, sel][..., a].sum(axis=(1, 2)); B = GY[:, sel][..., b].sum(axis=(1, 2))
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(len(years), np.full(len(years), 1 / len(years)), 2000)
    r = (pick @ A / ka) / (pick @ B / kb); r = r[np.isfinite(r)]
    lo, hi = np.percentile(r, [2.5, 97.5])
    ks = [k for k, (y, m) in enumerate(months) if isinstance(sel, slice) or (m - 1) in sel]
    Am = G[ks][:, a].sum(1); Bm = G[ks][:, b].sum(1)
    pick = RNG.multinomial(len(ks), np.full(len(ks), 1 / len(ks)), 2000)
    r = (pick @ Am / ka) / (pick @ Bm / kb); r = r[np.isfinite(r)]
    mlo, mhi = np.percentile(r, [2.5, 97.5])
    return (A.sum() / ka / len(years), B.sum() / kb / len(years),
            (A.sum() / ka) / (B.sum() / kb), lo, hi, mlo, mhi)


def show(name, a, b, sel=slice(None)):
    da, db, r, lo, hi, mlo, mhi = ratio_range(a, b, sel)
    print(f'| {name} | {a.sum()} | {da:.2f} | {b.sum()} | {db:.2f} | {r:.2f} | {lo:.2f}-{hi:.2f} | {mlo:.2f}-{mhi:.2f} |')
    return r


SEASONS = (('June to August', [5, 6, 7]), ('September to November', [8, 9, 10]),
           ('December to February', [11, 0, 1]), ('March to May', [2, 3, 4]))
bands = [('At least 1000 m', land & (elev >= 1000)),
         ('700 to 1000 m', land & (elev >= 700) & (elev < 1000)),
         ('500 to 700 m', land & (elev >= 500) & (elev < 700)),
         ('300 to 500 m', land & (elev >= 300) & (elev < 500)),
         ('200 to 300 m', land & (elev >= 200) & (elev < 300)),
         ('100 to 200 m', land & (elev >= 100) & (elev < 200)),
         ('Under 100 m', low)]
print('| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |')
print('|---|---|---|---|---|---|---|---|')
for name, m in bands[:-1]:
    show(name, m, low)
show('**At least 500 m, pooled, against under 500 m**', high, land & ~high)
show('At least 300 m, pooled, against under 300 m', land & (elev >= 300), land & (elev < 300))
for label, sel in SEASONS:
    show(f'At least 500 m, {label}', high, land & ~high, sel)

for name, m in (('Carpathians at least 1000 m, in the box', carp_box & (elev >= 1000)),
                ('Carpathians 700 to 1000 m, in the box', carp_box & (elev >= 700) & (elev < 1000)),
                ('Carpathians 500 to 700 m, in the box', carp_box & (elev >= 500) & (elev < 700))):
    show(f'{name}, against the under-500 m land in the box', m, carp_box & (elev < 500))
show('**Carpathians (at least 500 m in the box) against the rest of the country**', carpathians, land & ~carpathians)
show('Carpathians against the under-500 m land', carpathians, land & (elev < 500))
show('Carpathians against the other at-least-500 m land', carpathians, high & ~carpathians)
for label, sel in SEASONS:
    show(f'Carpathians, {label}', carpathians, land & ~carpathians, sel)

show('**Coast cells against their paired sea cells 0.3 degrees south**', coast, sea)
show('Coast cells against their paired inland land cells 0.5 degrees north', coast, inland)
show('Paired sea cells against the paired inland land cells', sea, inland)
show('Coast cells against the rest of the country', coast, land & ~coast)
for label, sel in SEASONS:
    show(f'Coast against paired sea, {label}', coast, sea, sel)

show('**Dnipro corridor against the rest of the country**', dnipro, land & ~dnipro)
for label, sel in SEASONS:
    show(f'Dnipro corridor, {label}', dnipro, land & ~dnipro, sel)

for nm in ('Kremenchuk reservoir', 'Kyiv reservoir', 'Kakhovka reservoir'):
    show(f'{nm} cells against the rest of the country', res[nm], land & ~res[nm])
show('**Pooled Dnipro reservoirs against the rest of the country**', reservoirs, land & ~reservoirs)
for label, sel in SEASONS:
    show(f'Pooled Dnipro reservoirs, {label}', reservoirs, land & ~reservoirs, sel)

for nm, m in (('Shatsk lakes', shatsk), ('Danube lakes', danube_lakes)):
    show(f'{nm} cells against the rest of the country', m, land & ~m)
show('**Pooled lakes against the rest of the country**', lakes, land & ~lakes)
for label, sel in SEASONS:
    show(f'Pooled lakes, {label}', lakes, land & ~lakes, sel)

show('**Southern steppe against the other under-150 m land**', steppe, land & (elev < 150) & ~steppe)
show('Southern steppe against the rest of the country', steppe, land & ~steppe)
for label, sel in SEASONS:
    show(f'Southern steppe against the other low land, {label}', steppe, land & (elev < 150) & ~steppe, sel)

show('**Polissia against the rest of the country**', polissia, land & ~polissia)
show('Polissia against the centre', polissia, centre)
for label, sel in SEASONS:
    show(f'Polissia, {label}', polissia, land & ~polissia, sel)

show('**North (at or north of 50.5 N) against the south (at or south of 47.0 N)**', north, south)
show('North against the centre', north, centre)
show('South against the centre', south, centre)
for label, sel in SEASONS:
    show(f'North against south, {label}', north, south, sel)
show('**West (west of 27 E) against the east (at or east of 35 E)**', west, east)
for label, sel in SEASONS:
    show(f'West against east, {label}', west, east, sel)

MAIN = (('high at least 500 m', high, land & ~high),
        ('Carpathians', carpathians, land & ~carpathians),
        ('coast against paired sea', coast, sea),
        ('coast against paired inland', coast, inland),
        ('Dnipro corridor', dnipro, land & ~dnipro),
        ('Kremenchuk reservoir', res['Kremenchuk reservoir'], land & ~res['Kremenchuk reservoir']),
        ('Kyiv reservoir', res['Kyiv reservoir'], land & ~res['Kyiv reservoir']),
        ('Kakhovka reservoir', res['Kakhovka reservoir'], land & ~res['Kakhovka reservoir']),
        ('pooled reservoirs', reservoirs, land & ~reservoirs),
        ('Shatsk lakes', shatsk, land & ~shatsk),
        ('Danube lakes', danube_lakes, land & ~danube_lakes),
        ('pooled lakes', lakes, land & ~lakes),
        ('southern steppe', steppe, land & (elev < 150) & ~steppe),
        ('Polissia', polissia, land & ~polissia),
        ('north against south', north, south),
        ('west against east', west, east))
for nm, a, b in MAIN:
    for lab, ys in (('2010-2021', range(0, 12)), ('2022-2025', range(12, 16)),
                    ('2010-2017', range(0, 8)), ('2018-2025', range(8, 16))):
        A = GY[list(ys)][..., a].sum() / KM2[a].sum(); B = GY[list(ys)][..., b].sum() / KM2[b].sum()
        print(f'sensitivity {nm} {lab}: pooled {A / B:.2f}')
for nm, a, b, regs in (('high at least 500 m', high, land & ~high,
                        (('west of 27 E', X < 27.0), ('east of 27 E', X >= 27.0))),
                       ('Carpathians', carpathians, land & ~carpathians,
                        (('west half of box, west of 24.15 E', X < 24.15), ('east half of box, east of 24.15 E', X >= 24.15))),
                       ('coast against paired sea', coast, sea,
                        (('west of 33 E', X < 33.0), ('east of 33 E', X >= 33.0))),
                       ('Dnipro corridor', dnipro, land & ~dnipro,
                        (('north of 49 N', Y >= 49.0), ('south of 49 N', Y < 49.0))),
                       ('southern steppe', steppe, land & (elev < 150) & ~steppe,
                        (('west of 33 E', X < 33.0), ('east of 33 E', X >= 33.0)))):
    for lab, reg in regs:
        aa, bb = a & reg, b & reg
        if aa.sum() and bb.sum():
            A = GY[..., aa].sum() / KM2[aa].sum(); B = GY[..., bb].sum() / KM2[bb].sum()
            print(f'sensitivity {nm} {lab}: pooled {A / B:.2f} | cells {int(aa.sum())} against {int(bb.sum())}')
for nm, a, b in MAIN:
    A = GY[..., a].sum(axis=(1, 2)) / KM2[a].sum()
    B = GY[..., b].sum(axis=(1, 2)) / KM2[b].sum()
    yr = A / B
    print(f'{nm} cells {int(a.sum())} | pooled {A.sum() / B.sum():.2f} | mean of yearly ratios {yr.mean():.2f} '
          f'| years above 1: {(yr > 1).sum()} of {len(years)} | yearly ratios ' + ' '.join(f'{v:.2f}' for v in yr))

total = G.sum(0)


def dens(m):
    return total[m].sum() / KM2[m].sum()


def chance(name, feat):
    """Move the outline to every place it fits inside the country, by convolution."""
    real = dens(feat) / dens(land & ~feat)
    P = np.argwhere(feat); P = P - P.min(0)
    shape = (land.shape[0] + P[:, 0].max(), land.shape[1] + P[:, 1].max())
    ker = np.zeros((P[:, 0].max() + 1, P[:, 1].max() + 1)); ker[P[:, 0], P[:, 1]] = 1
    def conv(a):
        return np.fft.irfft2(np.fft.rfft2(a, shape) * np.fft.rfft2(ker[::-1, ::-1], shape), shape)
    # conv(a)[i, j] sums a over the outline placed with its top-left at (i - ker_h + 1, j - ker_w + 1)
    cnt = conv(land.astype(float)); ssum = conv(np.where(land, total, 0)); asum = conv(np.where(land, KM2, 0))
    kh, kw = ker.shape
    cnt, ssum, asum = cnt[kh - 1:land.shape[0], kw - 1:land.shape[1]], \
        ssum[kh - 1:land.shape[0], kw - 1:land.shape[1]], asum[kh - 1:land.shape[0], kw - 1:land.shape[1]]
    ok = np.abs(cnt - feat.sum()) < .5
    home = tuple(np.argwhere(feat).min(0))
    if ok[home]:
        ok[home] = False
    if not ok.any():
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside Ukraine'); return
    dens_in = ssum[ok] / asum[ok]
    dens_out = (total[land].sum() - ssum[ok]) / (KM2[land].sum() - asum[ok])
    R = dens_in / dens_out
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % range {np.percentile(R, 2.5):.2f} to {np.percentile(R, 97.5):.2f}, maximum {R.max():.2f} | '
          f'as high as the real one: {(R >= real).sum()}')


chance('Carpathian cells', carpathians)
chance('coast cells', coast)
chance('Dnipro corridor cells', dnipro)
chance('pooled reservoir cells', reservoirs)
chance('pooled lake cells', lakes)
chance('steppe cells', steppe)
chance('Polissia cells', polissia)

flat_total, flat_km2 = total.ravel(), KM2.ravel()
land_idx = np.argwhere(land)


def fake_ratio(sel, rest_mask):
    m = np.zeros(land.shape, bool); m[sel[:, 0], sel[:, 1]] = True
    return dens(m) / dens(rest_mask(m))


pool = np.argwhere(land & (elev < 500))
real_h = dens(high) / dens(land & ~high)
F = []
for _ in range(2000):
    sel = pool[RNG.choice(len(pool), int(high.sum()), replace=False)]
    F.append(fake_ratio(sel, lambda m: land & ~m))
F = np.array(F)
print(f'fake high grounds: real {real_h:.2f} | 2000 same-size sets from cells under 500 m: '
      f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
      f'maximum {F.max():.2f} | as high as the real one: {(F >= real_h).sum()}')
band_edges = [(500, 1e9), (300, 500), (200, 300), (100, 200), (0, 100)]
for nm, feat in (('fake Carpathians', carpathians), ('fake Dnipro corridors', dnipro),
                 ('fake pooled reservoirs', reservoirs), ('fake pooled lakes', lakes),
                 ('fake Polissias', polissia)):
    real_f = dens(feat) / dens(land & ~feat)
    outside = all(int((land & ~feat & (elev >= lo_e) & (elev < hi_e)).sum()) >=
                  int((feat & (elev >= lo_e) & (elev < hi_e)).sum()) for lo_e, hi_e in band_edges)
    F = []
    for _ in range(2000):
        m = np.zeros(land.shape, bool)
        for lo_e, hi_e in band_edges:
            want = int((feat & (elev >= lo_e) & (elev < hi_e)).sum())
            pool_b = np.argwhere(land & (~feat if outside else True) & (elev >= lo_e) & (elev < hi_e))
            if want:
                sel = pool_b[RNG.choice(len(pool_b), want, replace=False)]
                m[sel[:, 0], sel[:, 1]] = True
        F.append(dens(m) / dens(land & ~m))
    F = np.array(F)
    print(f'{nm}: real {real_f:.2f} | 2000 elevation-band-matched sets from {"the land outside the group" if outside else "all the land"}: '
          f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
          f'maximum {F.max():.2f} | as high as the real one: {(F >= real_f).sum()}')
for nm, feat, pool_mask, rest in (
        ('fake steppes', steppe, land & (elev < 150) & ~steppe, lambda m: land & (elev < 150) & ~m),
        ('fake coasts', coast, land & (share < 0.99) & ~coast, lambda m: land & ~m)):
    real_l = dens(feat) / dens(rest(feat))
    pool_f = np.argwhere(pool_mask)
    F = []
    for _ in range(2000):
        sel = pool_f[RNG.choice(len(pool_f), int(feat.sum()), replace=False)]
        F.append(fake_ratio(sel, rest))
    F = np.array(F)
    print(f'{nm}: real {real_l:.2f} | 2000 same-size sets from {"the under-150 m land outside the steppe" if nm == "fake steppes" else "the other shore cells (land share under 0.99)"}: '
          f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
          f'maximum {F.max():.2f} | as high as the real one: {(F >= real_l).sum()}')

t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: {S[k[0]]:.1f} N, {W[k[1]]:.1f} E, {t[k]:.2f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
k = np.unravel_index(np.where(land, t, 1e9).argmin(), t.shape)
print(f'quietest cell: {S[k[0]]:.1f} N, {W[k[1]]:.1f} E, {t[k]:.2f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
for nm, m in (('at least 500 m', high), ('Carpathians', carpathians), ('coast', coast),
              ('paired sea', sea), ('Dnipro corridor', dnipro), ('pooled reservoirs', reservoirs),
              ('pooled lakes', lakes), ('north', north), ('south', south),
              ('steppe', steppe), ('Polissia', polissia), ('east', east), ('west', west)):
    print(f'{nm}: counted strokes {round(float(total[m].sum()))} | stroke share {float(total[m].sum() / total[land].sum()):.3f} '
          f'| area share {float(KM2[m].sum() / KM2[land].sum()):.3f} | cells {int(m.sum())} '
          f'| density {dens(m) / len(years):.2f} per km2 a year')
print('grid cells', int(land.sum()), 'strokes', round(float(total[land].sum())), 'years', len(years))
print('strokes by calendar month %', [round(100 * float(G[[k for k, (y, m) in enumerate(months) if m == mm]][:, land].sum() / total[land].sum()), 1) for mm in range(1, 13)])
print('strokes by year', [(y, round(float(G[[k for k, (yy, m) in enumerate(months) if yy == y]][:, land].sum()))) for y in years])
for nm, m in (('whole country', land), ('east of 35 E', east), ('south of 47 N', south),
              ('centre and north-west (the rest)', land & ~east & ~south)):
    by_year = [round(float(GY[yi][..., m].sum() / KM2[m].sum()), 3) for yi in range(len(years))]
    pre = GY[:12][..., m].sum() / KM2[m].sum() / 12; post = GY[12:][..., m].sum() / KM2[m].sum() / 4
    print(f'war-split density {nm}: 2010-2021 {pre:.3f} per km2 a year | 2022-2025 {post:.3f} | ratio {post / pre:.2f} '
          f'| cells {int(m.sum())} | by year per km2 ' + ' '.join(f'{v:.2f}' for v in by_year))
# Power framing, recomputed from the counted strokes above.
real_c = dens(carpathians) / dens(land & ~carpathians)
print(f'power Carpathians: counted {round(float(total[carpathians].sum()))} | at parity with the rest '
      f'{round(float(total[carpathians].sum()) / real_c)} | at 1.25 times the rest (Hungary high ground) '
      f'{round(float(total[carpathians].sum()) * 1.25 / real_c)} | at 1.45 times the rest (Romania at least 700 m) '
      f'{round(float(total[carpathians].sum()) * 1.45 / real_c)}')
real_r = dens(reservoirs) / dens(land & ~reservoirs)
print(f'power pooled reservoirs: counted {round(float(total[reservoirs].sum()))} | at parity with the rest '
      f'{round(float(total[reservoirs].sum()) / real_r)} | at 0.59 times the rest (North Macedonia pooled lakes) '
      f'{round(float(total[reservoirs].sum()) * 0.59 / real_r)} | at 0.93 times the rest (Hungary Lake Balaton) '
      f'{round(float(total[reservoirs].sum()) * 0.93 / real_r)}')
real_s = dens(steppe) / dens(land & (elev < 150) & ~steppe)
print(f'power southern steppe: counted {round(float(total[steppe].sum()))} | at parity with the other low land '
      f'{round(float(total[steppe].sum()) / real_s)} | at 0.51 times the other low land (Romania Danube delta against the rest) '
      f'{round(float(total[steppe].sum()) * 0.51 / real_s)}')
real_coast = dens(coast) / dens(sea)
print(f'power coast against paired sea: counted {round(float(total[coast].sum()))} | at parity with the paired sea '
      f'{round(float(total[coast].sum()) / real_coast)} | at 1.25 times the paired sea '
      f'{round(float(total[coast].sum()) * 1.25 / real_coast)}')
rings = BORDERS['UA']['rings']
allpts = np.concatenate([np.array(r) for r in rings])
print(f'forensics: months {len(months)} from {months[0]} to {months[-1]} | largest source cell-month in box '
      f'{round(float(n.max()))} counted strokes | centre-inside cells {int(land.sum())} | '
      f'grid cell strokes min {round(float(total[land].min()))} max {round(float(total[land].max()))} | '
      f'empty centre-inside cells {int((land & (total <= 0)).sum())} | '
      f'border rings {len(rings)} points {[len(r) for r in rings]} | '
      f'outline span {allpts[:, 0].min():.2f}-{allpts[:, 0].max():.2f} E, {allpts[:, 1].min():.2f}-{allpts[:, 1].max():.2f} N | '
      f'land-share under 0.99 cells {int((land & (share < 0.99)).sum())} | '
      f'highest cell mean {float(elev[land].max()):.0f} m')
