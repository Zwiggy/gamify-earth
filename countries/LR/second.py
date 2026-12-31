"""Liberia: the second network, WGLC, on the same quarter-degree cells and years.
Needs netCDF4, numpy and matplotlib.
usage: python3 second.py FLASHMAP_Daily_CG_Strokes_2019_2025.nc wglc_timeseries_05m_monthly.nc
  FLASHMAP  https://zenodo.org/records/18925362 , CC BY 4.0 in the record and file,
            CC BY-SA badge in its README: ground strokes per day, 0.25 degrees,
            2019-2025, lat/lon the south-west corners of its cells (fetch.py).
  WGLC      https://zenodo.org/records/20277101 , CC BY-SA 4.0 followed (the record
            field says CC BY, its text and README say CC BY-SA): strokes in clouds
            and to the ground per km2 per day, monthly, 5 arc-minutes, 2010-2025,
            scaled up by its authors for the strokes WWLLN misses.
Three WGLC cells fit exactly in one FLASHMAP cell, so both networks are compared
on the same ground. The main repeat uses the same years, 2019-2025; WGLC's
longer 2010-2025 record is then shown for the same comparisons. Groups are
test.py's, with the same boxes and thresholds fixed in advance, on the same
quarter-degree cells inside the LR outline as drawn: coast, south inland, south,
centre, north, far north, border strip and interior, coast, north, east and west
border strips, elevation bands and pooled high ground, Mount Nimba, Lofa and
central high ground, Sapo forest, Lake Piso, west against east, and Monrovia,
Buchanan, Harper, Gbarnga, Voinjama and Zwedru country.
Ranges (95 %) resample whole years, 2,000 times, in each network. Also printed:
how much of FLASHMAP WGLC hears, by year, calendar month and latitude and
longitude band, whether the two rank the cells alike, each network's busiest
cell, and WGLC forensics (months present, largest cell-month, negative or
capped counts)."""
import calendar, csv, math, os, sys
import numpy as np
from matplotlib.path import Path
import netCDF4
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read as flash_read, BOX
RNG = np.random.default_rng(1)

S, W, days, fn = flash_read(sys.argv[1])
X, Y = np.meshgrid(W + .125, S + .125)
pts = np.c_[X.ravel(), Y.ravel()]
land = np.zeros(X.shape, bool)
for r in BORDERS['LR']['rings']:
    land |= Path(r).contains_points(pts).reshape(X.shape)
KM2 = 27.8 ** 2 * np.cos(np.radians(Y))
F = np.zeros((7, 12, *land.shape))
for k, d in enumerate(days):
    F[d.year - 2019, d.month - 1] += fn[k]

ds = netCDF4.Dataset(sys.argv[2])
lat, lon = np.array(ds['lat'][:]), np.array(ds['lon'][:])
i = np.where((lat > BOX[1]) & (lat < BOX[3]))[0]; j = np.where((lon > BOX[0]) & (lon < BOX[2]))[0]
t = netCDF4.num2date(ds['time'][:], ds['time'].units)
months = [(d.year, d.month) for d in t]
dens = np.ma.filled(ds['density'][:, i[0]:i[-1] + 1, j[0]:j[-1] + 1], 0).astype(float)
lat, lon = lat[i], lon[j]
h = 1 / 24
area = 6371.0088 ** 2 * math.radians(2 * h) * (np.sin(np.radians(lat + h)) - np.sin(np.radians(lat - h)))
mdays = np.array([calendar.monthrange(y, m)[1] for y, m in months])
k = dens * mdays[:, None, None] * area[None, :, None]
print('WGLC forensics: months', len(months), months[0], 'to', months[-1],
      '| largest cell-month in box', round(float(k.max())),
      '| negative densities', int((dens < 0).sum()),
      '| cell-months at 65535 or above', int((k >= 65535).sum()),
      '| density cap check, largest density', round(float(dens.max()), 4))
G = np.zeros((16, 12, *land.shape))
for m, (y, mo) in enumerate(months):
    np.add.at(G[y - 2010, mo - 1], np.ix_(((lat - S[0]) * 4).astype(int), ((lon - W[0]) * 4).astype(int)), k[m])
G7 = G[9:]

el, c = np.zeros(X.shape), np.zeros(X.shape)
for r in csv.DictReader(open(HERE + '/elevation.csv')):
    a, b = int((float(r['lat_south']) + .05 - S[0]) * 4), int((float(r['lon_west']) + .05 - W[0]) * 4)
    if 0 <= a < X.shape[0] and 0 <= b < X.shape[1]:
        el[a, b] += float(r['mean_elev_m']); c[a, b] += 1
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

print('quarter-degree cells:', int(land.sum()), '| with height known:', int(ok.sum()),
      '| south', int(south.sum()), '| north', int(north.sum()), '| high', int(high.sum()),
      '| Nimba', int(nimba.sum()), '| Lofa high', int(lofa_high.sum()),
      '| Sapo', int(sapo.sum()), '| Lake Piso', int(piso.sum()))


def ratio(C, a, b, ms=range(1, 13)):
    """Pooled ratio and year-resampled range for cube C (year, month, lat, lon)."""
    if not a.sum() or not b.sum():
        return float('nan'), float('nan'), float('nan')
    A = C[:, [m - 1 for m in ms]][..., a].sum(axis=(1, 2)) / KM2[a].sum()
    B = C[:, [m - 1 for m in ms]][..., b].sum(axis=(1, 2)) / KM2[b].sum()
    pick = RNG.multinomial(len(A), np.full(len(A), 1 / len(A)), 2000)
    den = pick @ B; rr = (pick @ A)[den > 0] / den[den > 0]
    lo, hi = np.percentile(rr, [2.5, 97.5])
    return A.sum() / B.sum(), lo, hi


ROWS = (('South under 6.75 N against rest', south, land & ~south),
        ('Coast under 5.75 N against rest', coast, land & ~coast),
        ('South inland against rest', south_inland, land & ~south_inland),
        ('Coast against south inland', coast, south_inland),
        ('Centre against rest', centre, land & ~centre),
        ('North at least 7.5 N against rest', north, land & ~north),
        ('Far north at least 8.0 N against rest', far_north, land & ~far_north),
        ('South against north', south, north),
        ('West against east', west, east),
        ('Border strip against interior', border, interior),
        ('Coast border strip against interior', coast_border, interior),
        ('North border strip against interior', north_border, interior),
        ('East border strip against interior', east_border, interior),
        ('West border strip against interior', west_border, interior),
        ('At least 300 m against lower', high, lower),
        ('At least 500 m against under 500 m', high500, ok & ~high500),
        ('Mount Nimba country against lower land', nimba, lower),
        ('Nimba against rest of east', nimba, east & ~nimba),
        ('Lofa high ground against lower land', lofa_high, lower),
        ('Central high ground against lower land', central_high, lower),
        ('Sapo forest country against rest', sapo, land & ~sapo),
        ('Sapo against rest of coast', sapo, coast & ~sapo),
        ('Lake Piso country against rest', piso, land & ~piso),
        ('Monrovia country against rest', monrovia, land & ~monrovia),
        ('Buchanan country against rest', buchanan, land & ~buchanan),
        ('Harper country against rest', harper, land & ~harper),
        ('Gbarnga country against rest', gbarnga, land & ~gbarnga),
        ('Voinjama country against rest', voinjama, land & ~voinjama),
        ('Zwedru country against rest', zwedru, land & ~zwedru))
print('| Comparison | Cells | FLASHMAP 2019-2025 | Range, years | WGLC same cells and years | Range, years | WGLC 2010-2025 | Range, years |')
print('|---|---|---|---|---|---|---|---|')
for nm, a, b in ROWS:
    f, flo, fhi = ratio(F, a, b); g, glo, ghi = ratio(G7, a, b); h, hlo, hhi = ratio(G, a, b)
    print(f'| {nm} | {int(a.sum())} | {f:.2f} | {flo:.2f}-{fhi:.2f} | {g:.2f} | {glo:.2f}-{ghi:.2f} | {h:.2f} | {hlo:.2f}-{hhi:.2f} |')
SEASONS = (('December to February', (12, 1, 2)), ('March to May', (3, 4, 5)),
           ('June to August', (6, 7, 8)), ('September to November', (9, 10, 11)),
           ('rainy May to October', (5, 6, 7, 8, 9, 10)),
           ('monsoon June to September', (6, 7, 8, 9)), ('peak July to August', (7, 8)),
           ('shoulder May and October', (5, 10)), ('dry November to April', (11, 12, 1, 2, 3, 4)))
for nm, a, b in (('South against rest', south, land & ~south), ('North against rest', north, land & ~north),
                 ('Coast against south inland', coast, south_inland),
                 ('At least 300 m against lower', high, lower),
                 ('Nimba against lower land', nimba, lower),
                 ('Sapo against rest', sapo, land & ~sapo),
                 ('Lake Piso against rest', piso, land & ~piso)):
    for lab, ms_ in SEASONS:
        f, flo, fhi = ratio(F, a, b, ms_); g, glo, ghi = ratio(G7, a, b, ms_)
        print(f'season {nm}, {lab}: FLASHMAP {f:.2f} ({flo:.2f}-{fhi:.2f}) | WGLC {g:.2f} ({glo:.2f}-{ghi:.2f})')
for nm, a, b in (('100 to 200 m against under 100 m', ok & (elev >= 100) & (elev < 200), ok & (elev < 100)),
                 ('200 to 300 m against under 100 m', ok & (elev >= 200) & (elev < 300), ok & (elev < 100)),
                 ('300 to 500 m against under 100 m', ok & (elev >= 300) & (elev < 500), ok & (elev < 100)),
                 ('At least 500 m against under 100 m', ok & (elev >= 500), ok & (elev < 100))):
    f, flo, fhi = ratio(F, a, b); g, glo, ghi = ratio(G7, a, b)
    print(f'band {nm}: FLASHMAP {f:.2f} ({flo:.2f}-{fhi:.2f}) | WGLC {g:.2f} ({glo:.2f}-{ghi:.2f}) | cells {int(a.sum())}')

tot = lambda C, m: C[..., m].sum()
print('WGLC over FLASHMAP ground strokes, 2019-2025:', round(tot(G7, land) / tot(F, land), 2),
      '| by year', [round(float(tot(G7[y], land) / tot(F[y], land)), 2) for y in range(7)])
print('by calendar month', [round(float(tot(G7[:, m], land) / max(tot(F[:, m], land), 1)), 2) for m in range(12)])
print('share of strokes by calendar month, FLASHMAP %', [round(100 * float(tot(F[:, m], land) / tot(F, land)), 1) for m in range(12)])
print('share of strokes by calendar month, WGLC %', [round(100 * float(tot(G7[:, m], land) / tot(G7, land)), 1) for m in range(12)])
print('strokes per km2 a year: FLASHMAP', round(tot(F, land) / KM2[land].sum() / 7, 3),
      'WGLC', round(tot(G7, land) / KM2[land].sum() / 7, 3),
      'WGLC 2010-2025', round(tot(G, land) / KM2[land].sum() / 16, 3))
a_, b_ = F.sum((0, 1))[land], G7.sum((0, 1))[land]
print('do the two rank the cells alike? rank correlation',
      round(float(np.corrcoef(a_.argsort().argsort(), b_.argsort().argsort())[0, 1]), 2))
for lab, reg in (('coast under 5.75 N', Y < 5.75), ('5.75 to 6.75 N', (Y >= 5.75) & (Y < 6.75)),
                 ('6.75 to 7.5 N', (Y >= 6.75) & (Y < 7.5)), ('north of 7.5 N', Y >= 7.5),
                 ('west of 9.75 W', X < -9.75), ('9.75 to 8.75 W', (X >= -9.75) & (X < -8.75)),
                 ('east of 8.75 W', X >= -8.75)):
    m = land & reg
    print(f'WGLC/FLASHMAP {lab}: {tot(G7, m) / tot(F, m):.2f} | cells {int(m.sum())}')
for nm, C in (('FLASHMAP', F), ('WGLC', G7)):
    d = C.sum((0, 1)) / KM2 / 7
    q = np.unravel_index(np.where(land, d, 0).argmax(), d.shape)
    print(nm, f'busiest cell centre {Y[q]:.3f} N, {X[q]:.3f} E, {d[q]:.3f} strokes per km2 a year')
print('WGLC strokes by year in Liberia cells', [(2010 + y, round(float(tot(G[y], land)))) for y in range(16)])
print('FLASHMAP strokes by year in Liberia cells', [(2019 + y, round(float(tot(F[y], land)))) for y in range(7)])
