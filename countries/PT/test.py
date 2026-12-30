"""Portugal: does lightning prefer the Atlantic coast, the northern and central ranges, or the Alentejo plain and the south?
Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the FLASHMAP file that fetch.py keeps)
The map data is FLASHMAP ground strokes per day on 0.25 degree cells (about 28 km
north-south and 21 to 22 km east-west over mainland Portugal), 2019-2025, lat/lon
read as south-west cell corners. The test runs on those native quarter-degree
cells, not on the finer 0.1 degree grid.csv, whose blocks only share the same
counts out: nothing here can see a mast, a peak or a town, and the minimum feature
these cells can show is a coast or a range tens of kilometres wide (the Serra de
Sintra, for example, is inside one cell and cannot be tested). A cell counts as
Portugal if its centre is inside the repo border outline, taken exactly as drawn:
that outline is 9 rings - the mainland (186 points, 37.01 to 42.14 N, 9.48 to
6.21 W), Madeira (12 points) and seven Azores rings. No quarter-degree cell centre
falls inside the Madeira or Azores rings, so the test cells are mainland only;
Madeira and the Azores are in grid.csv as 0.1 degree cells and are read
descriptively at the end from that file, shared out from quarter-degree cells
that are mostly sea, so no island ratio is settled here. The outline as drawn
also has no ring for Porto Santo, Graciosa or Corvo; no cell was added by hand.
Its height is the mean of the 0.1 degree cells of elevation.csv whose centres lie
in it (cells with fewer than three such cells are left out of height groups).
Four questions, all picked from the geography before any Portugal group figures
were looked at, boxes and thresholds fixed in advance:
(1) The Atlantic coast against the inland, and against the sea beside it. A coast
cell is a land cell with a sea cell among its four neighbours (sea is inside no
country outline that reaches this box - Portugal, Spain, Morocco and Algeria -
and connected to the edge of the box, so a sliver between simplified rings is not
sea); the coast is split into the west coast (centre at least 37.5 N) and the
south (Algarve) coast under 37.5 N. Each coast cell is paired with its first sea
neighbour to the north, east, south or west, in that order; the swap control flips
each pair's land-minus-sea difference at random. The pooled coast is also compared
with all the adjacent sea cells, each once.
(2) North against south: land cells with centre at least 40.5 N, the centre
38.5-40.5 N, the south under 38.5 N and the Algarve under 37.5 N, the eastern
interior (inland, centre at least 7.5 W, along the Spanish border) against the
western strip (centre under 8.5 W), and the Alentejo plain (37.5-39.0 N,
8.5-7.0 W, not coast, mean elevation under 300 m) against the rest.
(3) The high ground by elevation band, each band separate so a pooled figure
cannot hide where an effect lives - at least 1000 m, 600-1000 m, 300-600 m and
100-300 m, each against under 100 m - pooled at least 600 m against under 600 m
and at least 1000 m against under 1000 m, and named ranges in boxes fixed in
advance, each against the lower land (under 600 m) and pooled: Peneda-Geres
(at least 41.5 N, 8.5-7.75 W, at least 600 m), the north-east high ground of
Montesinho and Tras-os-Montes (at least 41.5 N, at least 7.75 W, at least 600 m),
Marao and Alvao (41.0-41.5 N, 8.25-7.5 W, at least 600 m), Serra da Estrela
(40.0-40.75 N, 8.0-7.25 W, at least 600 m), Lousa and Acor (39.75-40.25 N,
8.5-8.0 W, at least 600 m), those two pooled as the central ranges, Sao Mamede
(39.0-39.5 N, 7.75-7.0 W, at least 600 m) and Monchique (under 37.5 N,
8.75-8.25 W, at least 300 m).
(4) The islands as drawn: Madeira and Azores tenth-degree grid cells against the
mainland grid cells, from grid.csv, with their counted strokes, so a quiet island
figure is read with its small cell count and not as a settled ratio.
Method: each comparison is pooled and as a mean of yearly ratios, because grouping
can flip a result, with the years above 1 counted. The ranges (95 %) come from
resampling whole storm days (the daily data's own clusters: strokes arrive in
storms, so single strokes are not independent), and separately whole years and
whole months, 2,000 times each. Seasonal, period-half (2019-2022 against
2023-2025) and regional splits are shown for the main comparisons. Chance: the
Estrela, central-ranges, Alentejo, north, south and coast outlines are moved to
every other place they fit inside the mainland outline (95 % range and maximum
reported separately); fake coast sets are same-size sets drawn from the inland
land matched on broad elevation bands (under 300 m, 300-600 m, at least 600 m),
fake range and central-range sets from all the land matched band by band on
elevation (they hold many of the highest cells), fake high grounds from the cells
under 600 m, and fake Alentejo sets from all the land matched on the broad bands.
Each fake is compared with the rest in the same way as the real group. An outline
too large to fit anywhere else inside Portugal is stated rather than a range
invented, and the fake sets carry that control.
Groups overlap each other (range cells are high cells, Alentejo cells are south
cells); no two elevation bands overlap, so no stroke is counted twice there, and
the overlaps are printed. Power framing at the end recomputes, from the counted
strokes, what each group would hold at parity and at the matching ratio measured
in Spain or France. Quality forensics (busiest days, empty cells, odd against
even years, duplicates and truncation in the daily counts) are printed last."""
import csv, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
RNG = np.random.default_rng(1)
CC = 'PT'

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

anyland = np.zeros(land.shape, bool)
for cc in ('PT', 'ES', 'MA', 'DZ'):
    for r in BORDERS[cc]['rings']:
        anyland |= Path(r).contains_points(pts).reshape(X.shape)
sea0 = ~anyland
reach = np.zeros(sea0.shape, bool)
stack = [(i, j) for i in range(sea0.shape[0]) for j in (0, sea0.shape[1] - 1) if sea0[i, j]]
stack += [(i, j) for j in range(sea0.shape[1]) for i in (0, sea0.shape[0] - 1) if sea0[i, j]]
for i, j in stack:
    reach[i, j] = True
while stack:
    i, j = stack.pop()
    for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        a, b = i + di, j + dj
        if 0 <= a < sea0.shape[0] and 0 <= b < sea0.shape[1] and sea0[a, b] and not reach[a, b]:
            reach[a, b] = True; stack.append((a, b))
sea = reach
print('cells inside no outline', int(sea0.sum()), '| of those, sea connected to the box edge', int(sea.sum()))
near_sea = np.zeros(land.shape, bool); near_land = np.zeros(land.shape, bool)
near_sea[1:] |= sea[:-1]; near_sea[:-1] |= sea[1:]; near_sea[:, 1:] |= sea[:, :-1]; near_sea[:, :-1] |= sea[:, 1:]
near_land[1:] |= land[:-1]; near_land[:-1] |= land[1:]; near_land[:, 1:] |= land[:, :-1]; near_land[:, :-1] |= land[:, 1:]
coast = land & near_sea
west_coast = coast & (Y >= 37.5); south_coast = coast & (Y < 37.5)
adj_sea = sea & near_land
west_sea = adj_sea & (Y >= 37.5); south_sea = adj_sea & (Y < 37.5)
inland = land & ~coast
north = land & (Y >= 40.5); centre = land & (Y >= 38.5) & (Y < 40.5); south = land & (Y < 38.5)
algarve = land & (Y < 37.5)
east_interior = inland & (X >= -7.5); west_strip = land & (X < -8.5)
alentejo = land & ~coast & ok & (Y >= 37.5) & (Y < 39.0) & (X >= -8.5) & (X < -7.0) & (elev < 300)
high = ok & (elev >= 600); high1000 = ok & (elev >= 1000)
lower = ok & (elev < 600)
geres = ok & (Y >= 41.5) & (X >= -8.5) & (X < -7.75) & (elev >= 600)
tras = ok & (Y >= 41.5) & (X >= -7.75) & (elev >= 600)
marao = ok & (Y >= 41.0) & (Y < 41.5) & (X >= -8.25) & (X < -7.5) & (elev >= 600)
estrela = ok & (Y >= 40.0) & (Y < 40.75) & (X >= -8.0) & (X < -7.25) & (elev >= 600)
lousa = ok & (Y >= 39.75) & (Y < 40.25) & (X >= -8.5) & (X < -8.0) & (elev >= 600)
sao_mamede = ok & (Y >= 39.0) & (Y < 39.5) & (X >= -7.75) & (X < -7.0) & (elev >= 600)
monchique = ok & (Y < 37.5) & (X >= -8.75) & (X < -8.25) & (elev >= 300)
central_ranges = estrela | lousa
ranges = geres | tras | marao | estrela | lousa | sao_mamede | monchique
print('land cells', int(land.sum()), '| with height known', int(ok.sum()), '| coast', int(coast.sum()),
      '(west', int(west_coast.sum()), 'south', int(south_coast.sum()), ') | adjacent sea', int(adj_sea.sum()),
      '| north of 40.5', int(north.sum()), '| centre', int(centre.sum()), '| south of 38.5', int(south.sum()),
      '| Algarve', int(algarve.sum()), '| eastern interior', int(east_interior.sum()),
      '| western strip', int(west_strip.sum()), '| Alentejo plain', int(alentejo.sum()))
print('high >=600 m', int(high.sum()), '| >=1000 m', int(high1000.sum()),
      '| Geres', int(geres.sum()), '| north-east high', int(tras.sum()), '| Marao', int(marao.sum()),
      '| Estrela', int(estrela.sum()), '| Lousa/Acor', int(lousa.sum()),
      '| central ranges', int(central_ranges.sum()), '| Sao Mamede', int(sao_mamede.sum()),
      '| Monchique', int(monchique.sum()), '| ranges pooled', int(ranges.sum()))
print('overlap: coast and high', int((coast & high).sum()), '| ranges and high', int((ranges & high).sum()),
      '| south and coast', int((south & coast).sum()), '| Alentejo and south', int((alentejo & south).sum()),
      '| Algarve and south coast', int((algarve & south_coast).sum()),
      '| Estrela and central ranges', int((estrela & central_ranges).sum()))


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
           ('June to August', (6, 7, 8)), ('September to November', (9, 10, 11)))
print('| Cells | Cells | Strokes per km2 a year | Other cells | Strokes per km2 a year | Times the other cells | Range, storm days resampled | Range, years resampled | Range, months resampled |')
print('|---|---|---|---|---|---|---|---|---|')
show('**Coast, against the inland**', coast, inland)
show('West coast, against the inland', west_coast, inland)
show('South (Algarve) coast, against the inland', south_coast, inland)
show('**Coast land cells, against the adjacent sea**', coast, adj_sea)
show('West coast, against its adjacent sea', west_coast, west_sea)
show('South coast, against its adjacent sea', south_coast, south_sea)
for label, ms in SEASONS:
    show(f'Coast against inland, {label}', coast, inland, ms)
    show(f'Coast against adjacent sea, {label}', coast, adj_sea, ms)
    show(f'West coast against adjacent sea, {label}', west_coast, west_sea, ms)
    show(f'South coast against adjacent sea, {label}', south_coast, south_sea, ms)
show('**North, at least 40.5 N, against the rest**', north, land & ~north)
show('Centre, 38.5 to 40.5 N, against the rest', centre, land & ~centre)
show('South, under 38.5 N, against the rest', south, land & ~south)
show('Algarve, under 37.5 N, against the rest', algarve, land & ~algarve)
show('North against centre', north, centre)
show('Centre against south', centre, south)
show('North against south', north, south)
show('Eastern interior, against the western strip', east_interior, west_strip)
for label, ms in SEASONS:
    show(f'North against rest, {label}', north, land & ~north, ms)
    show(f'South against rest, {label}', south, land & ~south, ms)
    show(f'North against south, {label}', north, south, ms)
bands = [('At least 1000 m', ok & (elev >= 1000)),
         ('600 to 1000 m', ok & (elev >= 600) & (elev < 1000)),
         ('300 to 600 m', ok & (elev >= 300) & (elev < 600)),
         ('100 to 300 m', ok & (elev >= 100) & (elev < 300)),
         ('Under 100 m', ok & (elev < 100))]
low = bands[-1][1]
for name, m in bands[:-1]:
    show(f'{name}, against under 100 m', m, low)
show('**At least 600 m, pooled, against under 600 m**', high, lower)
show('At least 1000 m, pooled, against under 1000 m', high1000, ok & ~high1000)
show('Peneda-Geres, against the lower land', geres, lower)
show('North-east high ground, against the lower land', tras, lower)
show('Marao/Alvao, against the lower land', marao, lower)
show('Serra da Estrela, against the lower land', estrela, lower)
show('Lousa/Acor, against the lower land', lousa, lower)
show('**Central ranges pooled, against the lower land**', central_ranges, lower)
show('Sao Mamede, against the lower land', sao_mamede, lower)
show('Monchique, against the lower land', monchique, lower)
show('**Named ranges pooled, against the lower land**', ranges, lower)
show('Named ranges pooled, against all the rest', ranges, land & ~ranges)
for label, ms in SEASONS:
    show(f'At least 600 m against lower, {label}', high, lower, ms)
    show(f'Central ranges against lower land, {label}', central_ranges, lower, ms)
    show(f'Estrela against lower land, {label}', estrela, lower, ms)
    show(f'Named ranges against lower land, {label}', ranges, lower, ms)
show('Alentejo plain, against the rest', alentejo, land & ~alentejo)
show('Alentejo plain, against the inland', alentejo, inland)
for label, ms in SEASONS:
    show(f'Alentejo plain against rest, {label}', alentejo, land & ~alentejo, ms)
    show(f'Algarve against rest, {label}', algarve, land & ~algarve, ms)

# Paired land-sea swap: each coast cell with its first sea neighbour, north, east, south, west.
def pairs(cells):
    out = []
    for i, j in zip(*cells.nonzero()):
        for di, dj in ((-1, 0), (0, 1), (1, 0), (0, -1)):
            a, b = i + di, j + dj
            if 0 <= a < sea.shape[0] and 0 <= b < sea.shape[1] and sea[a, b]:
                out.append(((i, j), (a, b))); break
    return out


for nm, cells in (('coast pooled', coast), ('west coast', west_coast), ('south coast', south_coast)):
    pr = pairs(cells)
    dl = np.array([total[i, j] / KM2[i, j] for (i, j), _ in pr]) / len(years)
    ds = np.array([total[i, j] / KM2[i, j] for _, (i, j) in pr]) / len(years)
    diff = dl - ds
    flips = (RNG.choice([-1, 1], size=(2000, len(pr))) * diff).mean(1)
    print(f'paired swap {nm}: {len(pr)} pairs | land busier in {(dl > ds).sum()}, sea busier in {(ds > dl).sum()}, '
          f'level in {(dl == ds).sum()} | mean land {dl.mean():.3f}, mean paired sea {ds.mean():.3f} strokes per km2 a year, '
          f'ratio of means {dl.mean() / ds.mean():.2f} | random-swap 95 % range of the mean difference '
          f'{np.percentile(flips, 2.5):.3f} to {np.percentile(flips, 97.5):.3f}, observed {diff.mean():.3f}, '
          f'swaps as large: {(np.abs(flips) >= abs(diff.mean())).sum()} of 2000')

# Sensitivity: period halves and regions, pooled ratios only.
MAIN = (('coast against inland', coast, inland), ('coast against sea', coast, adj_sea),
        ('west coast against sea', west_coast, west_sea), ('south coast against sea', south_coast, south_sea),
        ('north against rest', north, land & ~north), ('south against rest', south, land & ~south),
        ('north against south', north, south),
        ('high against lower', high, lower), ('central ranges against lower', central_ranges, lower),
        ('ranges against lower', ranges, lower), ('Estrela against lower', estrela, lower),
        ('Alentejo plain against rest', alentejo, land & ~alentejo))
for nm, a, b in MAIN:
    for lab, ys in (('2019-2022', range(0, 4)), ('2023-2025', range(4, 7))):
        A = GY[list(ys)][..., a].sum() / KM2[a].sum(); B = GY[list(ys)][..., b].sum() / KM2[b].sum()
        print(f'sensitivity {nm} {lab}: pooled {A / B:.2f}')
for nm, a, b in MAIN[:9]:
    for lab, reg in (('north, centre at least 40.5 N', Y >= 40.5), ('centre, 38.5 to 40.5 N', (Y >= 38.5) & (Y < 40.5)),
                     ('south, centre under 38.5 N', Y < 38.5), ('west, centre under 8.5 W', X < -8.5),
                     ('east, centre at least 7.5 W', X >= -7.5)):
        aa, bb = a & reg, b & reg
        if aa.sum() and bb.sum() and total[bb].sum():
            A = total[aa].sum() / KM2[aa].sum(); B = total[bb].sum() / KM2[bb].sum()
            print(f'sensitivity {nm} {lab}: pooled {A / B:.2f} | cells {int(aa.sum())} against {int(bb.sum())}')
# Pooled against mean of yearly ratios, and years above 1.
for nm, a, b in MAIN + (('west coast against inland', west_coast, inland), ('south coast against inland', south_coast, inland),
                        ('Algarve against rest', algarve, land & ~algarve),
                        ('eastern interior against western strip', east_interior, west_strip),
                        ('Geres against lower', geres, lower), ('north-east high against lower', tras, lower),
                        ('Marao against lower', marao, lower), ('Lousa/Acor against lower', lousa, lower),
                        ('Sao Mamede against lower', sao_mamede, lower), ('Monchique against lower', monchique, lower),
                        ('centre against rest', centre, land & ~centre)):
    if not a.sum():
        print(f'{nm} cells 0 | not testable at this threshold'); continue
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
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside Portugal'); return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % range {np.percentile(R, 2.5):.2f} to {np.percentile(R, 97.5):.2f}, maximum {R.max():.2f} | '
          f'as high as the real one: {(R >= real).sum()} | as low: {(R <= real).sum()}')


chance('Estrela outline against the rest', estrela)
chance('central ranges outline against the rest', central_ranges)
chance('Alentejo outline against the rest', alentejo)
chance('north outline against the rest', north)
chance('south outline against the rest', south)
chance('coast outline against the rest', coast)

ELEV_BANDS = [(1000, 1e9), (600, 1000), (300, 600), (100, 300), (0, 100), (-1e9, 0)]


def fake(name, feat, pool_mask, matched):
    real = dens(feat) / dens(land & ~feat)
    strata = []
    if matched in ('elevation', 'broad'):
        for lo_e, hi_e in (ELEV_BANDS if matched == 'elevation' else [(600, 1e9), (300, 600), (-1e9, 300)]):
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


fake('coast sets, broad elevation matched, from the inland land', coast, inland, 'broad')
fake('high grounds, from the cells under 600 m', high, lower, None)
fake('ranges sets, elevation matched, from all the land (they hold many of the highest cells)', ranges, land, 'elevation')
fake('central ranges sets, elevation matched, from all the land', central_ranges, land, 'elevation')
fake('Estrela sets, elevation matched, from all the land', estrela, land, 'elevation')
fake('Alentejo sets, broad elevation matched, from all the land', alentejo, land, 'broad')

t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: centre {Y[k]:.3f} N, {X[k]:.3f} E, {t[k]:.3f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
k = np.unravel_index(np.where(land, t, 1e9).argmin(), t.shape)
print(f'quietest cell: centre {Y[k]:.3f} N, {X[k]:.3f} E, {t[k]:.3f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
for nm, m in (('coast', coast), ('west coast', west_coast), ('south coast', south_coast), ('inland', inland),
              ('adjacent sea', adj_sea), ('north', north), ('centre', centre), ('south', south),
              ('Algarve', algarve), ('eastern interior', east_interior), ('western strip', west_strip),
              ('Alentejo plain', alentejo), ('high', high), ('Geres', geres), ('north-east high', tras),
              ('Marao', marao), ('Estrela', estrela), ('Lousa/Acor', lousa),
              ('central ranges', central_ranges), ('Sao Mamede', sao_mamede),
              ('Monchique', monchique), ('ranges', ranges), ('land', land)):
    cells = total[m]
    if not m.sum():
        print(nm, 'cells 0 | no quarter-degree cell centre in this pre-picked box at this threshold'); continue
    print(nm, 'cells', int(m.sum()), 'counted strokes', round(float(cells.sum())),
          'area km2', round(float(KM2[m].sum())), 'area share of land', round(float(KM2[m].sum() / KM2[land].sum()), 3),
          'strokes per km2 a year', round(float(cells.sum() / KM2[m].sum() / len(years)), 3),
          'mean elevation', round(float(elev[m].mean())) if m is not adj_sea else '-',
          'zero cells', int((cells < 0.5).sum()), 'cells under 100 strokes in 7 years', int((cells < 100).sum()),
          'median cell strokes', round(float(np.median(cells)), 1))
print('quarter-degree land cells', int(land.sum()), 'strokes', round(float(total[land].sum())), 'years', len(years),
      'days', len(days), days[0], 'to', days[-1])
print('strokes by calendar month %', [round(100 * float(n[mo == mm][:, land].sum() / total[land].sum()), 1) for mm in range(1, 13)])
print('strokes by year', [(y, round(float(n[yr == y][:, land].sum()))) for y in years])
print('strokes by latitude band %', [(f'{a}-{a + 1} N', round(100 * float(total[land & (Y >= a) & (Y < a + 1)].sum() / total[land].sum()), 1)) for a in range(37, 43)])
print('strokes by longitude band %', [(f'{a} to {a + 1}', round(100 * float(total[land & (X >= a) & (X < a + 1)].sum() / total[land].sum()), 1)) for a in range(-10, -5)])
# Islands as drawn, from grid.csv tenth-degree cells (shared out from quarter-degree
# cells that are mostly sea; no quarter-degree centre falls in these rings).
import math
grid_rows = list(csv.DictReader(open(HERE + '/grid.csv')))
def grid_group(lab, keep):
    rr = [r for r in grid_rows if keep(float(r['lat_south']), float(r['lon_west']))]
    area = sum((0.1 * 111.2) ** 2 * math.cos(math.radians(float(r['lat_south']) + .05)) for r in rr)
    strokes = sum(int(r['strokes']) for r in rr)
    print(f'islands {lab}: tenth-degree cells {len(rr)} | counted strokes {strokes} | '
          f'strokes per km2 a year {strokes / area / len(years):.3f}' if rr else f'islands {lab}: no cells')
    return strokes, area
main_strokes, main_area = grid_group('mainland grid cells', lambda la, lo: lo > -10)
mad_strokes, mad_area = grid_group('Madeira grid cells', lambda la, lo: -18 < lo < -16)
az_strokes, az_area = grid_group('Azores grid cells', lambda la, lo: lo < -24)
for lab, st, ar in (('Madeira', mad_strokes, mad_area), ('Azores', az_strokes, az_area)):
    if ar:
        print(f'islands {lab} against mainland grid density: {(st / ar) / (main_strokes / main_area):.2f} | '
              f'counted {st} | at mainland density {round(main_strokes / main_area * ar)}')
print('grid cells total', len(grid_rows), 'strokes', sum(int(r['strokes']) for r in grid_rows))
# Power framing, recomputed from the counted strokes above: what each group would hold
# at parity with its comparison ground, and at the matching ratio measured in a
# neighbour (Spain pooled peaks 1.31 and Maestrazgo 1.82, France high ground 2.32
# and Atlantic coast 0.30, all FLASHMAP or WGLC 2019-2025 in their test.md; the
# France figures are WGLC with FLASHMAP repeats 1.53 high and 0.43 Atlantic coast).
for nm, a, b, ref, refname in (
        ('high ground against lower', high, lower, 1.53, "France's high ground, FLASHMAP repeat"),
        ('named ranges against lower land', ranges, lower, 1.31, "Spain's pooled peaks"),
        ('central ranges against lower land', central_ranges, lower, 1.82, "Spain's Maestrazgo"),
        ('Estrela against lower land', estrela, lower, 1.82, "Spain's Maestrazgo"),
        ('coast against inland', coast, inland, 0.43, "France's Atlantic coast, FLASHMAP repeat"),
        ('west coast against inland', west_coast, inland, 0.43, "France's Atlantic coast, FLASHMAP repeat"),
        ('south coast against inland', south_coast, inland, 0.43, "France's Atlantic coast, FLASHMAP repeat"),
        ('coast against adjacent sea', coast, adj_sea, 1.0, 'parity'),
        ('Alentejo plain against rest', alentejo, land & ~alentejo, 1.0, 'parity'),
        ('north against south', north, south, 1.0, 'parity'),
        ('Geres against lower land', geres, lower, 1.31, "Spain's pooled peaks"),
        ('north-east high ground against lower land', tras, lower, 1.31, "Spain's pooled peaks")):
    parity = dens(b) * KM2[a].sum()
    print(f'power {nm}: counted {round(float(total[a].sum()))} | at parity {round(float(parity))} '
          f'| at {refname} {ref}: {round(float(parity * ref))}')
# Quality forensics: busiest days, empty cells, odd against even years, and whether the
# daily counts show truncation (a cap such as 65535) or duplicated days.
day_tot = n[:, land].sum(1)
order = np.argsort(day_tot)[::-1]
print('forensics: days', len(days), '| days with no stroke in mainland Portugal', int((day_tot == 0).sum()),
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
print('forensics: duplicated non-empty days in the mainland Portugal cells', dups,
      '| most strokes on any duplicated day', dup_max)
odd = np.isin(yr, (2019, 2021, 2023, 2025))
a_, b_ = n[odd][:, land].sum(0) / KM2[land], n[~odd][:, land].sum(0) / KM2[land]
print('forensics: rank correlation, odd years against even years',
      round(float(np.corrcoef(a_.argsort().argsort(), b_.argsort().argsort())[0, 1]), 2),
      '| empty land cells', int((total[land] == 0).sum()), 'of', int(land.sum()))
