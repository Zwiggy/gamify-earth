"""Morocco: the second network, WGLC, on the same quarter-degree cells and years.
Needs netCDF4, numpy and matplotlib.
usage: python3 second.py FLASHMAP_Daily_CG_Strokes_2019_2025.nc wglc_timeseries_05m_monthly.nc
  FLASHMAP  https://zenodo.org/records/18925362 , CC BY 4.0 in the record and file,
            CC BY-SA badge in its README: ground strokes per day, 0.25 degrees,
            2019-2025, lat/lon the south-west corners of its cells (fetch.py).
  WGLC      https://zenodo.org/records/20277101 , CC BY-SA 4.0 followed (the record
            field says CC BY, its text and README say CC BY-SA): strokes in clouds
            and to the ground per km2 per day, monthly, 5 arc-minutes, 2010-2025,
            scaled up by its authors for the strokes WWLLN misses.
Three WGLC cells fit exactly in one FLASHMAP cell, so both networks are compared on
the same ground. The main repeat uses the same years, 2019-2025; WGLC's longer
2010-2025 record is then shown for the same comparisons, so a short FLASHMAP record
cannot hide a longer-run pattern. Groups are test.py's, with the same boxes and
thresholds fixed in advance, on the same quarter-degree cells inside the MA
outline as drawn (which includes most of Western Sahara; see test.py): coast
(Mediterranean at least 35.0 N and at least 6.0 W, Atlantic the rest), adjacent
sea, south of 30.0 N, deep south, centre, north, desert interior, southern plain,
elevation bands and pooled high ground, the Rif, Middle Atlas, High Atlas, Atlas
pooled and Anti-Atlas boxes, and named ranges pooled.
Ranges (95 %) resample whole years, 2,000 times, in each network. Also printed: how
much of FLASHMAP WGLC hears, by year, calendar month and latitude and longitude
band, whether the two rank the cells alike, each network's busiest cell, and WGLC
forensics (months present, largest cell-month, negative or capped counts)."""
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
for r in BORDERS['MA']['rings']:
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
anyland = np.zeros(land.shape, bool)
for cc in ('MA', 'EH', 'DZ', 'ES', 'MR', 'ML'):
    for r in BORDERS[cc]['rings']:
        anyland |= Path(r).contains_points(pts).reshape(X.shape)
sea0 = ~anyland
reach = np.zeros(sea0.shape, bool)
stack = [(a, b) for a in range(sea0.shape[0]) for b in (0, sea0.shape[1] - 1) if sea0[a, b]]
stack += [(a, b) for b in range(sea0.shape[1]) for a in (0, sea0.shape[0] - 1) if sea0[a, b]]
for a, b in stack:
    reach[a, b] = True
while stack:
    a, b = stack.pop()
    for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        p, q = a + di, b + dj
        if 0 <= p < sea0.shape[0] and 0 <= q < sea0.shape[1] and sea0[p, q] and not reach[p, q]:
            reach[p, q] = True; stack.append((p, q))
sea = reach
near_sea = np.zeros(land.shape, bool); near_land = np.zeros(land.shape, bool)
near_sea[1:] |= sea[:-1]; near_sea[:-1] |= sea[1:]; near_sea[:, 1:] |= sea[:, :-1]; near_sea[:, :-1] |= sea[:, 1:]
near_land[1:] |= land[:-1]; near_land[:-1] |= land[1:]; near_land[:, 1:] |= land[:, :-1]; near_land[:, :-1] |= land[:, 1:]
coast = land & near_sea
med_coast = coast & (Y >= 35.0) & (X >= -6.0); atl_coast = coast & ~med_coast
adj_sea = sea & near_land
med_sea = adj_sea & (Y >= 35.0) & (X >= -6.0); atl_sea = adj_sea & ~med_sea
inland = land & ~coast
south = land & (Y < 30.0); deep = land & (Y < 27.0)
centre = land & (Y >= 30.0) & (Y < 33.0); north = land & (Y >= 33.0)
desert = south & ~coast & ok & (elev < 1000)
plain = south & ~coast & ok & (elev < 600)
high = ok & (elev >= 600); high1000 = ok & (elev >= 1000); high1500 = ok & (elev >= 1500)
lower = ok & (elev < 600)
rif = ok & (Y >= 34.5) & (Y < 36.0) & (X >= -6.0) & (X < -2.0) & (elev >= 600)
middle_atlas = ok & (Y >= 32.5) & (Y < 34.5) & (X >= -6.5) & (X < -3.5) & (elev >= 1000)
high_atlas = ok & (Y >= 30.5) & (Y < 32.5) & (X >= -10.0) & (X < -6.0) & (elev >= 1000)
anti_atlas = ok & (Y >= 29.0) & (Y < 30.75) & (X >= -10.5) & (X < -7.0) & (elev >= 600)
atlas = middle_atlas | high_atlas
ranges = rif | atlas | anti_atlas
print('quarter-degree cells:', int(land.sum()), '| with height known:', int(ok.sum()),
      '| coast', int(coast.sum()), '| south', int(south.sum()), '| high', int(high.sum()),
      '| Atlas', int(atlas.sum()), '| ranges', int(ranges.sum()), '| plain', int(plain.sum()))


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


ROWS = (('Coast against inland', coast, inland),
        ('Atlantic coast against inland', atl_coast, inland),
        ('Mediterranean coast against inland', med_coast, inland),
        ('Coast land against adjacent sea', coast, adj_sea),
        ('Atlantic coast against adjacent sea', atl_coast, atl_sea),
        ('Mediterranean coast against adjacent sea', med_coast, med_sea),
        ('South of 30.0 N against rest', south, land & ~south),
        ('Deep south against rest', deep, land & ~deep),
        ('Deep south against rest of south', deep, south & ~deep),
        ('Centre against rest', centre, land & ~centre),
        ('North against rest', north, land & ~north),
        ('Coast against desert interior', coast, desert),
        ('At least 600 m against lower', high, lower),
        ('At least 1000 m against lower', high1000, ok & ~high1000),
        ('At least 1500 m against lower', high1500, ok & ~high1500),
        ('Rif against lower land', rif, lower),
        ('Middle Atlas against lower land', middle_atlas, lower),
        ('High Atlas against lower land', high_atlas, lower),
        ('Atlas pooled against lower land', atlas, lower),
        ('Anti-Atlas against lower land', anti_atlas, lower),
        ('Anti-Atlas against rest of south', anti_atlas, south & ~anti_atlas),
        ('Named ranges pooled against lower land', ranges, lower),
        ('Southern plain against rest', plain, land & ~plain))
print('| Comparison | Cells | FLASHMAP 2019-2025 | Range, years | WGLC same cells and years | Range, years | WGLC 2010-2025 | Range, years |')
print('|---|---|---|---|---|---|---|---|')
for nm, a, b in ROWS:
    f, flo, fhi = ratio(F, a, b); g, glo, ghi = ratio(G7, a, b); h, hlo, hhi = ratio(G, a, b)
    print(f'| {nm} | {int(a.sum())} | {f:.2f} | {flo:.2f}-{fhi:.2f} | {g:.2f} | {glo:.2f}-{ghi:.2f} | {h:.2f} | {hlo:.2f}-{hhi:.2f} |')
SEASONS = (('December to February', (12, 1, 2)), ('March to May', (3, 4, 5)),
           ('June to August', (6, 7, 8)), ('September to November', (9, 10, 11)))
for nm, a, b in (('Coast against inland', coast, inland), ('Coast against adjacent sea', coast, adj_sea),
                 ('Atlantic coast against adjacent sea', atl_coast, atl_sea),
                 ('Mediterranean coast against adjacent sea', med_coast, med_sea),
                 ('South against rest', south, land & ~south), ('Coast against desert interior', coast, desert),
                 ('At least 600 m against lower', high, lower),
                 ('Atlas against lower land', atlas, lower),
                 ('Rif against lower land', rif, lower),
                 ('Anti-Atlas against lower land', anti_atlas, lower),
                 ('Southern plain against rest', plain, land & ~plain)):
    for lab, ms in SEASONS:
        f, flo, fhi = ratio(F, a, b, ms); g, glo, ghi = ratio(G7, a, b, ms)
        print(f'season {nm}, {lab}: FLASHMAP {f:.2f} ({flo:.2f}-{fhi:.2f}) | WGLC {g:.2f} ({glo:.2f}-{ghi:.2f})')
for nm, a, b in (('300 to 600 m against under 100 m', ok & (elev >= 300) & (elev < 600), ok & (elev < 100)),
                 ('100 to 300 m against under 100 m', ok & (elev >= 100) & (elev < 300), ok & (elev < 100)),
                 ('600 to 1000 m against under 100 m', ok & (elev >= 600) & (elev < 1000), ok & (elev < 100)),
                 ('1000 to 1500 m against under 100 m', ok & (elev >= 1000) & (elev < 1500), ok & (elev < 100)),
                 ('1500 to 2000 m against under 100 m', ok & (elev >= 1500) & (elev < 2000), ok & (elev < 100)),
                 ('At least 2000 m against under 100 m', ok & (elev >= 2000), ok & (elev < 100))):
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
for lab, reg in (('south of 27.0 N', Y < 27.0), ('27.0 to 30.0 N', (Y >= 27.0) & (Y < 30.0)),
                 ('30.0 to 33.0 N', (Y >= 30.0) & (Y < 33.0)), ('north of 33.0 N', Y >= 33.0),
                 ('west of 12.0 W', X < -12.0), ('12.0 to 8.0 W', (X >= -12.0) & (X < -8.0)),
                 ('8.0 to 4.0 W', (X >= -8.0) & (X < -4.0)), ('east of 4.0 W', X >= -4.0)):
    m = land & reg
    print(f'WGLC/FLASHMAP {lab}: {tot(G7, m) / tot(F, m):.2f} | cells {int(m.sum())}')
for nm, C in (('FLASHMAP', F), ('WGLC', G7)):
    d = C.sum((0, 1)) / KM2 / 7
    q = np.unravel_index(np.where(land, d, 0).argmax(), d.shape)
    print(nm, f'north of 33.0 N {d[land & (Y >= 33.0)].mean():.3f}, south of 30.0 N {d[land & (Y < 30.0)].mean():.3f} '
              f'strokes per km2 a year (mean of cells) | busiest cell centre {Y[q]:.3f} N, {X[q]:.3f} E, {d[q]:.3f}')
print('WGLC strokes by year in Morocco cells', [(2010 + y, round(float(tot(G[y], land)))) for y in range(16)])
print('FLASHMAP strokes by year in Morocco cells', [(2019 + y, round(float(tot(F[y], land)))) for y in range(7)])
