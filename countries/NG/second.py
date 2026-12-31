"""Nigeria: the second network, WGLC, on the same quarter-degree cells and years.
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
quarter-degree cells inside the NG outline as drawn: coast south, south inland,
south, Middle Belt, north, Sahel far north, border strip and interior, coast
border strip, elevation bands and pooled high ground, Jos Plateau,
Mambilla/Adamawa and eastern highlands, Niger Delta, Lagos coast, Niger-Benue
confluence, Lake Chad shore, west against east, Abuja and Kano country.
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
for r in BORDERS['NG']['rings']:
    land |= Path(r).contains_points(pts).reshape(X.shape)
KM2 = 27.8 ** 2 * np.cos(np.radians(Y))
F = np.zeros((7, 12, *land.shape))
for k, d in enumerate(days):
    F[d.year - 2019, d.month - 1] += fn[k]

# WGLC monthly density -> counted strokes, summed into the quarter-degree cells.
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
G = np.zeros((16, 12, *land.shape))          # WGLC 2010-2025 by year and month
for m, (y, mo) in enumerate(months):
    np.add.at(G[y - 2010, mo - 1], np.ix_(((lat - S[0]) * 4).astype(int), ((lon - W[0]) * 4).astype(int)), k[m])
G7 = G[9:]                                    # 2019-2025, FLASHMAP's years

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

print('quarter-degree cells:', int(land.sum()), '| with height known:', int(ok.sum()),
      '| south', int(south.sum()), '| far north', int(far_north.sum()), '| high', int(high.sum()),
      '| Jos', int(jos.sum()), '| Mambilla/Adamawa', int(mambilla.sum()), '| delta', int(delta.sum()),
      '| Lake Chad shore', int(lake_chad.sum()))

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



ROWS = (('South under 8.5 N against rest', south, land & ~south),
        ('Coast south against rest', coast_south, land & ~coast_south),
        ('South inland against rest', south_inland, land & ~south_inland),
        ('Coast south against south inland', coast_south, south_inland),
        ('Middle Belt against rest', middle, land & ~middle),
        ('North against rest', north, land & ~north),
        ('Sahel far north against rest', far_north, land & ~far_north),
        ('South against far north', south, far_north),
        ('West against east', west, east),
        ('Border strip against interior', border, interior),
        ('Coast border strip against interior', coast_border, interior),
        ('Coast border strip against rest of south', coast_border, south & ~coast_border),
        ('At least 700 m against lower', high, lower),
        ('At least 1000 m against under 1000 m', high1000, ok & ~high1000),
        ('Jos against lower land', jos, lower),
        ('Jos against rest of Middle Belt', jos, middle & ~jos),
        ('Mambilla/Adamawa against lower land', mambilla, lower),
        ('Eastern highlands against lower land', eastern_high, lower),
        ('Niger Delta against rest', delta, land & ~delta),
        ('Delta against rest of coast south', delta, coast_south & ~delta),
        ('Lagos coast against rest', lagos, land & ~lagos),
        ('Confluence against rest', confluence, land & ~confluence),
        ('Lake Chad shore against rest', lake_chad, land & ~lake_chad),
        ('Lake Chad shore against rest of far north', lake_chad, far_north & ~lake_chad),
        ('Abuja country against rest', abuja, land & ~abuja),
        ('Kano country against rest', kano, land & ~kano))
print('| Comparison | Cells | FLASHMAP 2019-2025 | Range, years | WGLC same cells and years | Range, years | WGLC 2010-2025 | Range, years |')
print('|---|---|---|---|---|---|---|---|')
for nm, a, b in ROWS:
    f, flo, fhi = ratio(F, a, b); g, glo, ghi = ratio(G7, a, b); h, hlo, hhi = ratio(G, a, b)
    print(f'| {nm} | {int(a.sum())} | {f:.2f} | {flo:.2f}-{fhi:.2f} | {g:.2f} | {glo:.2f}-{ghi:.2f} | {h:.2f} | {hlo:.2f}-{hhi:.2f} |')
SEASONS = (('December to February', (12, 1, 2)), ('March to May', (3, 4, 5)),
           ('June to August', (6, 7, 8)), ('September to November', (9, 10, 11)),
           ('monsoon June to September', (6, 7, 8, 9)), ('peak July to August', (7, 8)),
           ('shoulder May and October', (5, 10)), ('dry November to April', (11, 12, 1, 2, 3, 4)))
for nm, a, b in (('South against rest', south, land & ~south), ('Far north against rest', far_north, land & ~far_north),
                 ('Coast south against south inland', coast_south, south_inland),
                 ('At least 700 m against lower', high, lower),
                 ('Jos against lower land', jos, lower),
                 ('Mambilla/Adamawa against lower land', mambilla, lower),
                 ('Delta against rest', delta, land & ~delta),
                 ('Lake Chad shore against rest', lake_chad, land & ~lake_chad)):
    for lab, ms_ in SEASONS:
        f, flo, fhi = ratio(F, a, b, ms_); g, glo, ghi = ratio(G7, a, b, ms_)
        print(f'season {nm}, {lab}: FLASHMAP {f:.2f} ({flo:.2f}-{fhi:.2f}) | WGLC {g:.2f} ({glo:.2f}-{ghi:.2f})')
for nm, a, b in (('200 to 400 m against under 200 m', ok & (elev >= 200) & (elev < 400), ok & (elev < 200)),
                 ('400 to 700 m against under 200 m', ok & (elev >= 400) & (elev < 700), ok & (elev < 200)),
                 ('700 to 1000 m against under 200 m', ok & (elev >= 700) & (elev < 1000), ok & (elev < 200)),
                 ('At least 1000 m against under 200 m', ok & (elev >= 1000), ok & (elev < 200))):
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
for lab, reg in (('coast south of 6.5 N', Y < 6.5), ('6.5 to 8.5 N', (Y >= 6.5) & (Y < 8.5)),
                 ('8.5 to 10.5 N', (Y >= 8.5) & (Y < 10.5)), ('10.5 to 12.0 N', (Y >= 10.5) & (Y < 12.0)),
                 ('far north of 12.0 N', Y >= 12.0),
                 ('west of 6.0 E', X < 6.0), ('6.0 to 10.0 E', (X >= 6.0) & (X < 10.0)),
                 ('east of 10.0 E', X >= 10.0)):
    m = land & reg
    print(f'WGLC/FLASHMAP {lab}: {tot(G7, m) / tot(F, m):.2f} | cells {int(m.sum())}')
for nm, C in (('FLASHMAP', F), ('WGLC', G7)):
    d = C.sum((0, 1)) / KM2 / 7
    q = np.unravel_index(np.where(land, d, 0).argmax(), d.shape)
    print(nm, f'far north of 12.0 N {d[land & (Y >= 12.0)].mean():.3f}, south of 8.5 N {d[land & (Y < 8.5)].mean():.3f} '
              f'strokes per km2 a year (mean of cells) | busiest cell centre {Y[q]:.3f} N, {X[q]:.3f} E, {d[q]:.3f}')
print('WGLC strokes by year in Nigeria cells', [(2010 + y, round(float(tot(G[y], land)))) for y in range(16)])
print('FLASHMAP strokes by year in Nigeria cells', [(2019 + y, round(float(tot(F[y], land)))) for y in range(7)])
