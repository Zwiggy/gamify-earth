"""Iceland: the second network, WGLC, on the same quarter-degree cells and years.
Needs netCDF4, numpy and matplotlib.
usage: python3 second.py FLASHMAP_Daily_CG_Strokes_2019_2025.nc wglc_timeseries_05m_monthly.nc
  FLASHMAP  https://zenodo.org/records/18925362 , CC BY 4.0 in the record and file,
            CC BY-SA badge in its README: ground strokes per day, 0.25 degrees,
            2019-2025, lat/lon the south-west corners of its cells (fetch.py).
  WGLC      https://zenodo.org/records/20277101 , CC BY-SA 4.0 followed (the record
            field says CC BY, its text and README say CC BY-SA): strokes in clouds
            and to the ground per km2 per day, monthly, 5 arc-minutes, 2010-2025,
            scaled up by its authors for the strokes WWLLN misses. WWLLN has had a
            station at IMO in Reykjavik since 2013, which may help it here.
Three WGLC cells fit exactly in one FLASHMAP cell, so both networks are compared on
the same ground. The main repeat uses the same years, 2019-2025; WGLC's longer
2010-2025 record is then shown for the same comparisons, so a short FLASHMAP record
cannot hide a longer-run pattern, and so the years of the Eyjafjallajokull (2010)
and Grimsvotn (2011) eruptions are in the longer record and can be seen there.
Groups are test.py's, with the same boxes and thresholds fixed in advance, on the
same quarter-degree cells inside the IS outline as drawn (1 ring, 63.41-66.53 N,
24.48-13.56 W): coast (south under 64.5 N, north at least 65.5 N), adjacent sea,
inland, highlands, central highlands, south, centre, north, west, east, Westfjords,
east fjords, Reykjanes and south-west, south-coast plain, elevation bands and
pooled high ground, the volcano boxes and pooled, and the glacier boxes and pooled.
The DWD monthly grid used as a third network for France and Switzerland covers
5-15 E, 46-56 N and does not reach Iceland, and the Met Eireann ATDnet export
covers about 51-56 N and does not reach Iceland either, so there is no third
network here; EUMETSAT's MTG Lightning Imager covers Iceland at the edge of its
field of view but sits in a Data Store that needs an account and a licence to be
accepted, so it was not used.
Ranges (95 %) resample whole years, 2,000 times, in each network. Also printed: how
much of FLASHMAP WGLC hears, by year, calendar month and latitude and longitude
band, whether the two rank the cells alike, each network's busiest cell, and WGLC
forensics (months present, largest cell-month, negative or capped counts), and
the busiest WGLC year-months in the land, volcano and glacier cells, so the
longer record's volcano and glacier figures can be read against the 2010 and
2011 eruptions."""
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
for r in BORDERS['IS']['rings']:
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
for cc in ('IS', 'GL', 'FO'):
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
south_coast = coast & (Y < 64.5); north_coast = coast & (Y >= 65.5)
adj_sea = sea & near_land
south_sea = adj_sea & (Y < 64.5); north_sea = adj_sea & (Y >= 65.5)
inland = land & ~coast
highlands = inland & ok & (elev >= 600)
central_highlands = inland & (Y >= 64.25) & (Y < 65.25) & (X >= -19.5) & (X < -16.5)
south = land & (Y < 64.5); centre = land & (Y >= 64.5) & (Y < 65.5); north = land & (Y >= 65.5)
west = land & (X < -20); east = land & (X >= -16)
westfjords = land & (Y >= 65.5) & (X < -21.5)
eastfjords = land & (X >= -15)
reykjanes_sw = land & (Y < 64.5) & (X < -21)
south_plain = land & ok & (Y < 64.0) & (X >= -21) & (X < -18) & (elev < 300)
high = ok & (elev >= 600); high1000 = ok & (elev >= 1000)
lower = ok & (elev < 600)
eyja = land & (Y >= 63.25) & (Y < 63.75) & (X >= -20.0) & (X < -19.25)
katla = land & (Y >= 63.25) & (Y < 63.75) & (X >= -19.25) & (X < -18.5)
hekla = land & (Y >= 63.75) & (Y < 64.25) & (X >= -19.75) & (X < -19.0)
grimsvotn = land & (Y >= 64.25) & (Y < 64.75) & (X >= -17.75) & (X < -17.0)
reykjanes_volc = land & (Y >= 63.75) & (Y < 64.25) & (X >= -23.0) & (X < -22.0)
volcanoes = eyja | katla | hekla | grimsvotn | reykjanes_volc
vatnajokull = ok & (Y >= 64.0) & (Y < 64.75) & (X >= -17.75) & (X < -15.75) & (elev >= 600)
vatna_box = land & (Y >= 64.0) & (Y < 64.75) & (X >= -17.75) & (X < -15.75)
langjokull = ok & (Y >= 64.5) & (Y < 65.0) & (X >= -20.5) & (X < -19.5) & (elev >= 600)
hofsjokull = ok & (Y >= 64.75) & (Y < 65.25) & (X >= -19.0) & (X < -18.0) & (elev >= 600)
glaciers = vatnajokull | langjokull | hofsjokull

print('quarter-degree cells:', int(land.sum()), '| with height known:', int(ok.sum()),
      '| coast', int(coast.sum()), '| south', int(south.sum()), '| north', int(north.sum()),
      '| highlands', int(highlands.sum()), '| volcanoes', int(volcanoes.sum()),
      '| glaciers', int(glaciers.sum()))


def ratio(C, a, b, ms=range(1, 13)):
    """Pooled ratio and year-resampled range for cube C (year, month, lat, lon)."""
    if not a.sum() or not b.sum():
        return float('nan'), float('nan'), float('nan')
    A = C[:, [m - 1 for m in ms]][..., a].sum(axis=(1, 2)) / KM2[a].sum()
    B = C[:, [m - 1 for m in ms]][..., b].sum(axis=(1, 2)) / KM2[b].sum()
    if not B.sum():
        return float('nan'), float('nan'), float('nan')
    pick = RNG.multinomial(len(A), np.full(len(A), 1 / len(A)), 2000)
    den = pick @ B; rr = (pick @ A)[den > 0] / den[den > 0]
    lo, hi = np.percentile(rr, [2.5, 97.5]) if len(rr) else (float('nan'), float('nan'))
    return A.sum() / B.sum(), lo, hi


ROWS = (('Coast against inland', coast, inland),
        ('South coast against inland', south_coast, inland),
        ('North coast against inland', north_coast, inland),
        ('Coast land against adjacent sea', coast, adj_sea),
        ('South coast against adjacent sea', south_coast, south_sea),
        ('North coast against adjacent sea', north_coast, north_sea),
        ('Highlands against rest', highlands, land & ~highlands),
        ('Central highlands against rest', central_highlands, land & ~central_highlands),
        ('South against rest', south, land & ~south),
        ('Centre against rest', centre, land & ~centre),
        ('North against rest', north, land & ~north),
        ('South against north', south, north),
        ('West against rest', west, land & ~west),
        ('East against rest', east, land & ~east),
        ('West against east', west, east),
        ('Westfjords against rest', westfjords, land & ~westfjords),
        ('East fjords against rest', eastfjords, land & ~eastfjords),
        ('Reykjanes and south-west against rest', reykjanes_sw, land & ~reykjanes_sw),
        ('South-coast plain against rest', south_plain, land & ~south_plain),
        ('At least 600 m against lower', high, lower),
        ('At least 1000 m against under 1000 m', high1000, ok & ~high1000),
        ('Eyjafjallajokull box against rest', eyja, land & ~eyja),
        ('Katla box against rest', katla, land & ~katla),
        ('Hekla box against rest', hekla, land & ~hekla),
        ('Grimsvotn box against rest', grimsvotn, land & ~grimsvotn),
        ('Reykjanes volcano box against rest', reykjanes_volc, land & ~reykjanes_volc),
        ('Volcano boxes pooled against rest', volcanoes, land & ~volcanoes),
        ('Vatnajokull at least 600 m against rest', vatnajokull, land & ~vatnajokull),
        ('Vatnajokull box against rest', vatna_box, land & ~vatna_box),
        ('Langjokull against rest', langjokull, land & ~langjokull),
        ('Hofsjokull against rest', hofsjokull, land & ~hofsjokull),
        ('Glacier boxes pooled against rest', glaciers, land & ~glaciers))
print('| Comparison | Cells | FLASHMAP 2019-2025 | Range, years | WGLC same cells and years | Range, years | WGLC 2010-2025 | Range, years |')
print('|---|---|---|---|---|---|---|---|')
for nm, a, b in ROWS:
    if not a.sum():
        print(f'| {nm} | 0 | no quarter-degree cell at this threshold | - | - | - | - | - |'); continue
    f, flo, fhi = ratio(F, a, b); g, glo, ghi = ratio(G7, a, b); h, hlo, hhi = ratio(G, a, b)
    print(f'| {nm} | {int(a.sum())} | {f:.2f} | {flo:.2f}-{fhi:.2f} | {g:.2f} | {glo:.2f}-{ghi:.2f} | {h:.2f} | {hlo:.2f}-{hhi:.2f} |')
SEASONS = (('December to February', (12, 1, 2)), ('March to May', (3, 4, 5)),
           ('June to August', (6, 7, 8)), ('September to November', (9, 10, 11)))
for nm, a, b in (('Coast against inland', coast, inland), ('Coast against adjacent sea', coast, adj_sea),
                 ('South coast against adjacent sea', south_coast, south_sea),
                 ('North coast against adjacent sea', north_coast, north_sea),
                 ('Highlands against rest', highlands, land & ~highlands),
                 ('Central highlands against rest', central_highlands, land & ~central_highlands),
                 ('South against rest', south, land & ~south), ('North against rest', north, land & ~north),
                 ('South against north', south, north), ('West against east', west, east),
                 ('At least 600 m against lower', high, lower),
                 ('Volcano boxes pooled against rest', volcanoes, land & ~volcanoes),
                 ('Glacier boxes pooled against rest', glaciers, land & ~glaciers),
                 ('Vatnajokull box against rest', vatna_box, land & ~vatna_box),
                 ('Reykjanes volcano box against rest', reykjanes_volc, land & ~reykjanes_volc)):
    for lab, ms in SEASONS:
        f, flo, fhi = ratio(F, a, b, ms); g, glo, ghi = ratio(G7, a, b, ms)
        print(f'season {nm}, {lab}: FLASHMAP {f:.2f} ({flo:.2f}-{fhi:.2f}) | WGLC {g:.2f} ({glo:.2f}-{ghi:.2f})')
for nm, a, b in (('300 to 600 m against under 100 m', ok & (elev >= 300) & (elev < 600), ok & (elev < 100)),
                 ('100 to 300 m against under 100 m', ok & (elev >= 100) & (elev < 300), ok & (elev < 100)),
                 ('600 to 1000 m against under 100 m', ok & (elev >= 600) & (elev < 1000), ok & (elev < 100)),
                 ('At least 1000 m against under 100 m', ok & (elev >= 1000), ok & (elev < 100))):
    if not a.sum():
        print(f'band {nm}: no quarter-degree cell at this threshold | cells 0'); continue
    f, flo, fhi = ratio(F, a, b); g, glo, ghi = ratio(G7, a, b)
    print(f'band {nm}: FLASHMAP {f:.2f} ({flo:.2f}-{fhi:.2f}) | WGLC {g:.2f} ({glo:.2f}-{ghi:.2f}) | cells {int(a.sum())}')

tot = lambda C, m: C[..., m].sum()
print('WGLC over FLASHMAP ground strokes, 2019-2025:', round(tot(G7, land) / tot(F, land), 2) if tot(F, land) else 'nan',
      '| by year', [round(float(tot(G7[y], land) / tot(F[y], land)), 2) if tot(F[y], land) else None for y in range(7)])
print('by calendar month', [round(float(tot(G7[:, m], land) / max(tot(F[:, m], land), 1)), 2) for m in range(12)])
print('share of strokes by calendar month, FLASHMAP %', [round(100 * float(tot(F[:, m], land) / tot(F, land)), 1) if tot(F, land) else 0 for m in range(12)])
print('share of strokes by calendar month, WGLC %', [round(100 * float(tot(G7[:, m], land) / tot(G7, land)), 1) if tot(G7, land) else 0 for m in range(12)])
print('strokes per km2 a year: FLASHMAP', round(tot(F, land) / KM2[land].sum() / 7, 4),
      'WGLC', round(tot(G7, land) / KM2[land].sum() / 7, 4),
      'WGLC 2010-2025', round(tot(G, land) / KM2[land].sum() / 16, 4))
a_, b_ = F.sum((0, 1))[land], G7.sum((0, 1))[land]
print('do the two rank the cells alike? rank correlation',
      round(float(np.corrcoef(a_.argsort().argsort(), b_.argsort().argsort())[0, 1]), 2))
for lab, reg in (('south of 64.5 N', Y < 64.5), ('64.5 to 65.5 N', (Y >= 64.5) & (Y < 65.5)),
                 ('north of 65.5 N', Y >= 65.5),
                 ('west of 20 W', X < -20), ('20 to 16 W', (X >= -20) & (X < -16)),
                 ('east of 16 W', X >= -16)):
    m = land & reg
    print(f'WGLC/FLASHMAP {lab}: {tot(G7, m) / tot(F, m) if tot(F, m) else float("nan"):.2f} | cells {int(m.sum())}')
for nm, C in (('FLASHMAP', F), ('WGLC', G7)):
    d = C.sum((0, 1)) / KM2 / 7
    q = np.unravel_index(np.where(land, d, 0).argmax(), d.shape)
    print(nm, f'south of 64.5 N {d[land & (Y < 64.5)].mean():.4f}, north of 65.5 N {d[land & (Y >= 65.5)].mean():.4f} '
              f'strokes per km2 a year (mean of cells) | busiest cell centre {Y[q]:.3f} N, {X[q]:.3f} E, {d[q]:.4f}, counted {round(float(C.sum((0, 1))[q]))}')
print('WGLC strokes by year in Iceland cells', [(2010 + y, round(float(tot(G[y], land)))) for y in range(16)])
print('FLASHMAP strokes by year in Iceland cells', [(2019 + y, round(float(tot(F[y], land)))) for y in range(7)])
# Longer-record eruption check: the busiest WGLC year-months in the land,
# volcano and glacier cells, so the 2010-2025 volcano/glacier figures can be
# read against the Eyjafjallajokull (2010) and Grimsvotn (2011) eruptions.
for nm, m in (('land', land), ('volcano boxes', volcanoes), ('glacier boxes', glaciers), ('Grimsvotn box', grimsvotn)):
    ym = [(round(float(G[y, mo][m].sum())), 2010 + y, mo + 1) for y in range(16) for mo in range(12)]
    print(f'WGLC busiest year-months {nm}:', sorted(ym, reverse=True)[:6])
