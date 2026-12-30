"""Iceland: does lightning prefer the coast or the interior highlands, the south or the north, the volcanoes or the glaciers, and is it winter or summer lightning?
Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the FLASHMAP file that fetch.py keeps)
The map data is FLASHMAP ground strokes per day on 0.25 degree cells (about 28 km
north-south and 12 to 13 km east-west at 63-67 N), 2019-2025, lat/lon read as
south-west cell corners. The test runs on those native quarter-degree cells, not
on the finer 0.1 degree grid.csv, whose blocks only share the same counts out:
nothing here can see a mast, a peak, a crater or a town, and the minimum feature
these cells can show is a coast, a highland or an ice cap tens of kilometres
wide, so there is no mast test: the grid is too coarse for masts and Iceland's
counted strokes are sparse. A cell counts as Iceland if its centre is inside the
repo border outline, taken exactly as drawn: that outline is 1 ring of 453
points spanning 24.48 to 13.56 W and 63.41 to 66.53 N, so small offshore
islands inside no ring as drawn hold no cell and no cell was added by hand.
Its height is the mean of the 0.1 degree cells of elevation.csv whose centres
lie in it (cells with fewer than three such cells are left out of height groups).
Four questions, all picked from the geography before any Iceland group figures
were looked at, boxes and thresholds fixed in advance:
(1) The coast against the interior, and against the sea beside it. A coast cell
is a land cell with a sea cell among its four neighbours (sea is inside no
country outline that reaches this box - Iceland, Greenland and the Faroe
Islands - and connected to the edge of the box, so a sliver between simplified
rings is not sea); the coast is split into the south coast (centre under
64.5 N) and the north coast (at least 65.5 N). The interior is the inland land,
the highlands are inland cells of mean elevation at least 600 m, and the
central highlands are the inland cells of the box 64.25-65.25 N, 19.5-16.5 W.
Each coast cell is paired with its first sea neighbour to the north, east,
south or west, in that order; the swap control flips each pair's land-minus-sea
difference at random. The pooled coast is also compared with all the adjacent
sea cells, each once.
(2) South against north and west against east: south under 64.5 N, centre
64.5-65.5 N, north at least 65.5 N; west under 20 W, east at least 16 W; and
the named parts - the Westfjords (at least 65.5 N, under 21.5 W), the east
fjords (at least 15 W), the Reykjanes and south-west (under 64.5 N, under
21 W) and the south-coast plain (under 64.0 N, 21-18 W, mean elevation under
300 m).
(3) The high ground by elevation band, each band separate so a pooled figure
cannot hide where an effect lives - at least 1000 m, 600-1000 m, 300-600 m and
100-300 m, each against under 100 m - pooled at least 600 m against under
600 m and at least 1000 m against under 1000 m; the volcano boxes, each
against the rest of the land and pooled: Eyjafjallajokull (63.25-63.75 N,
20.0-19.25 W), Katla under Myrdalsjokull (63.25-63.75 N, 19.25-18.5 W), Hekla
(63.75-64.25 N, 19.75-19.0 W), Grimsvotn under Vatnajokull (64.25-64.75 N,
17.75-17.0 W) and the Reykjanes volcanic peninsula (63.75-64.25 N, 23.0-22.0 W).
None of Eyjafjallajokull, Katla, Hekla or Grimsvotn erupted in 2019-2025, so
their boxes test the geography around the volcanoes, not eruption lightning;
Reykjanes did erupt repeatedly in 2021-2025, and any excess there would have to
be read with that volcanic-lightning caveat, and its absence would say only
that these basaltic fissure eruptions added no counted ground strokes at this
cell size. The glacier boxes, mean elevation at least 600 m, each against the
rest and pooled: Vatnajokull (64.0-64.75 N, 17.75-15.75 W), Langjokull
(64.5-65.0 N, 20.5-19.5 W) and Hofsjokull (64.75-65.25 N, 19.0-18.0 W), with
the whole Vatnajokull box, no elevation threshold, beside them.
(4) Winter against summer, for every main comparison: December to February,
March to May, June to August and September to November, because Iceland's
thunderstorms are rare and much of its lightning is winter lightning in
Atlantic lows, so a summer-only map would misread the country.
Method: each comparison is pooled and as a mean of yearly ratios, because
grouping can flip a result, with the years above 1 counted. The ranges (95 %)
come from resampling whole storm days (the daily data's own clusters: strokes
arrive in storms, so single strokes are not independent), and separately whole
years and whole months, 2,000 times each; where a group holds no counted
strokes in a season the ratio is 0 or undefined and is printed as such, not
smoothed. Seasonal, period-half (2019-2022 against 2023-2025) and regional
splits are shown for the main comparisons. Chance: the south, north, coast,
central-highlands, volcanoes-pooled and Vatnajokull outlines are moved to every
other place they fit inside the Iceland outline (95 % range and maximum
reported separately); fake coast sets are same-size sets drawn from all the land
matched on broad elevation bands (under 300 m, 300-600 m, at least 600 m;
the inland alone holds too few low cells to match the coast),
fake highland, volcano and glacier sets from all the land matched band by band
on elevation, and fake south sets from all the land matched on the broad bands.
Each fake is compared with the rest in the same way as the real group. An
outline too large to fit anywhere else inside Iceland is stated rather than a
range invented, and the fake sets carry that control.
Groups overlap each other (volcano cells are glacier and south cells, highland
cells are high cells); no two elevation bands overlap, so no stroke is counted
twice there, and the overlaps are printed. Power framing at the end recomputes,
from the counted strokes, what each group would hold at parity and at the
matching ratio measured in Ireland, Portugal or France, so a sparse null says
what it rules out. Quality forensics (busiest days, empty cells, odd against
even years, duplicates and truncation in the daily counts) are printed last."""
import csv, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
RNG = np.random.default_rng(1)
CC = 'IS'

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

anyland = np.zeros(land.shape, bool)
for cc in ('IS', 'GL', 'FO'):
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
print('land cells', int(land.sum()), '| with height known', int(ok.sum()), '| coast', int(coast.sum()),
      '(south', int(south_coast.sum()), 'north', int(north_coast.sum()), ') | adjacent sea', int(adj_sea.sum()),
      '| inland', int(inland.sum()), '| highlands inland >=600 m', int(highlands.sum()),
      '| central highlands box', int(central_highlands.sum()))
print('south of 64.5', int(south.sum()), '| centre', int(centre.sum()), '| north of 65.5', int(north.sum()),
      '| west of 20 W', int(west.sum()), '| east of 16 W', int(east.sum()),
      '| Westfjords', int(westfjords.sum()), '| east fjords', int(eastfjords.sum()),
      '| Reykjanes/SW', int(reykjanes_sw.sum()), '| south-coast plain', int(south_plain.sum()))
print('high >=600 m', int(high.sum()), '| >=1000 m', int(high1000.sum()),
      '| Eyjafjallajokull', int(eyja.sum()), '| Katla', int(katla.sum()), '| Hekla', int(hekla.sum()),
      '| Grimsvotn', int(grimsvotn.sum()), '| Reykjanes volcano box', int(reykjanes_volc.sum()),
      '| volcanoes pooled', int(volcanoes.sum()))
print('Vatnajokull >=600 m', int(vatnajokull.sum()), '| Vatnajokull box', int(vatna_box.sum()),
      '| Langjokull', int(langjokull.sum()), '| Hofsjokull', int(hofsjokull.sum()),
      '| glaciers pooled', int(glaciers.sum()))
print('overlap: coast and high', int((coast & high).sum()), '| volcanoes and glaciers', int((volcanoes & glaciers).sum()),
      '| volcanoes and south', int((volcanoes & south).sum()), '| glaciers and highlands', int((glaciers & highlands).sum()),
      '| south and coast', int((south & coast).sum()), '| Reykjanes volcano box and Reykjanes/SW', int((reykjanes_volc & reykjanes_sw).sum()))


def ratio_range(a, b, months=None):
    """Strokes per km2 in cells a against cells b: pooled ratio with storm-day, year and month ranges."""
    ka, kb = KM2[a].sum(), KM2[b].sum()
    sel = np.ones(len(days), bool) if months is None else np.isin(mo, list(months))
    A = n[sel][:, a].sum(1); B = n[sel][:, b].sum(1)
    da, db = A.sum() / ka / len(years), B.sum() / kb / len(years)
    r = (A.sum() / ka) / (B.sum() / kb) if B.sum() else float('nan')
    pick = RNG.multinomial(sel.sum(), np.full(sel.sum(), 1 / sel.sum()), 2000)
    den = pick @ B / kb; rr = (pick @ A / ka)[den > 0] / den[den > 0]
    dlo, dhi = np.percentile(rr, [2.5, 97.5]) if len(rr) else (float('nan'), float('nan'))
    ms = list(range(1, 13)) if months is None else list(months)
    Ay = GY[:, [m - 1 for m in ms]][..., a].sum(axis=(1, 2)); By = GY[:, [m - 1 for m in ms]][..., b].sum(axis=(1, 2))
    pick = RNG.multinomial(len(years), np.full(len(years), 1 / len(years)), 2000)
    den = pick @ By / kb; rr = (pick @ Ay / ka)[den > 0] / den[den > 0]
    ylo, yhi = np.percentile(rr, [2.5, 97.5]) if len(rr) else (float('nan'), float('nan'))
    Am = GY[:, [m - 1 for m in ms]][..., a].sum(axis=2).ravel(); Bm = GY[:, [m - 1 for m in ms]][..., b].sum(axis=2).ravel()
    pick = RNG.multinomial(len(Am), np.full(len(Am), 1 / len(Am)), 2000)
    den = pick @ Bm / kb; rr = (pick @ Am / ka)[den > 0] / den[den > 0]
    mlo, mhi = np.percentile(rr, [2.5, 97.5]) if len(rr) else (float('nan'), float('nan'))
    return da, db, r, dlo, dhi, ylo, yhi, mlo, mhi


def show(name, a, b, months=None):
    if not a.sum() or not b.sum():
        print(f'| {name} | {a.sum()} | - | {b.sum()} | - | - | - | - | - |'); return float('nan')
    da, db, r, dlo, dhi, ylo, yhi, mlo, mhi = ratio_range(a, b, months)
    print(f'| {name} | {a.sum()} | {da:.4f} | {b.sum()} | {db:.4f} | {r:.2f} | {dlo:.2f}-{dhi:.2f} | {ylo:.2f}-{yhi:.2f} | {mlo:.2f}-{mhi:.2f} |')
    return r


SEASONS = (('December to February', (12, 1, 2)), ('March to May', (3, 4, 5)),
           ('June to August', (6, 7, 8)), ('September to November', (9, 10, 11)))
print('| Cells | Cells | Strokes per km2 a year | Other cells | Strokes per km2 a year | Times the other cells | Range, storm days resampled | Range, years resampled | Range, months resampled |')
print('|---|---|---|---|---|---|---|---|---|')
show('**Coast, against the inland**', coast, inland)
show('South coast, against the inland', south_coast, inland)
show('North coast, against the inland', north_coast, inland)
show('**Coast land cells, against the adjacent sea**', coast, adj_sea)
show('South coast, against its adjacent sea', south_coast, south_sea)
show('North coast, against its adjacent sea', north_coast, north_sea)
show('**Highlands (inland, at least 600 m), against the rest**', highlands, land & ~highlands)
show('Central highlands box, against the rest', central_highlands, land & ~central_highlands)
for label, ms in SEASONS:
    show(f'Coast against inland, {label}', coast, inland, ms)
    show(f'Coast against adjacent sea, {label}', coast, adj_sea, ms)
    show(f'South coast against adjacent sea, {label}', south_coast, south_sea, ms)
    show(f'North coast against adjacent sea, {label}', north_coast, north_sea, ms)
    show(f'Highlands against rest, {label}', highlands, land & ~highlands, ms)
    show(f'Central highlands against rest, {label}', central_highlands, land & ~central_highlands, ms)
show('**South, under 64.5 N, against the rest**', south, land & ~south)
show('Centre, 64.5 to 65.5 N, against the rest', centre, land & ~centre)
show('North, at least 65.5 N, against the rest', north, land & ~north)
show('South against north', south, north)
show('West, under 20 W, against the rest', west, land & ~west)
show('East, at least 16 W, against the rest', east, land & ~east)
show('West against east', west, east)
show('Westfjords, against the rest', westfjords, land & ~westfjords)
show('East fjords, against the rest', eastfjords, land & ~eastfjords)
show('Reykjanes and south-west, against the rest', reykjanes_sw, land & ~reykjanes_sw)
show('South-coast plain, against the rest', south_plain, land & ~south_plain)
for label, ms in SEASONS:
    show(f'South against rest, {label}', south, land & ~south, ms)
    show(f'North against rest, {label}', north, land & ~north, ms)
    show(f'South against north, {label}', south, north, ms)
    show(f'West against east, {label}', west, east, ms)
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
for label, ms in SEASONS:
    show(f'At least 600 m against lower, {label}', high, lower, ms)
show('Eyjafjallajokull box, against the rest', eyja, land & ~eyja)
show('Katla box, against the rest', katla, land & ~katla)
show('Hekla box, against the rest', hekla, land & ~hekla)
show('Grimsvotn box, against the rest', grimsvotn, land & ~grimsvotn)
show('Reykjanes volcano box, against the rest', reykjanes_volc, land & ~reykjanes_volc)
show('**Volcano boxes pooled, against the rest**', volcanoes, land & ~volcanoes)
show('Vatnajokull at least 600 m, against the rest', vatnajokull, land & ~vatnajokull)
show('Vatnajokull box, against the rest', vatna_box, land & ~vatna_box)
show('Langjokull at least 600 m, against the rest', langjokull, land & ~langjokull)
show('Hofsjokull at least 600 m, against the rest', hofsjokull, land & ~hofsjokull)
show('**Glacier boxes pooled, against the rest**', glaciers, land & ~glaciers)
for label, ms in SEASONS:
    show(f'Volcano boxes pooled against rest, {label}', volcanoes, land & ~volcanoes, ms)
    show(f'Glacier boxes pooled against rest, {label}', glaciers, land & ~glaciers, ms)
    show(f'Vatnajokull box against rest, {label}', vatna_box, land & ~vatna_box, ms)
    show(f'Reykjanes volcano box against rest, {label}', reykjanes_volc, land & ~reykjanes_volc, ms)

# Paired land-sea swap: each coast cell with its first sea neighbour, north, east, south, west.
def pairs(cells):
    out = []
    for i, j in zip(*cells.nonzero()):
        for di, dj in ((-1, 0), (0, 1), (1, 0), (0, -1)):
            a, b = i + di, j + dj
            if 0 <= a < sea.shape[0] and 0 <= b < sea.shape[1] and sea[a, b]:
                out.append(((i, j), (a, b))); break
    return out


for nm, cells in (('coast pooled', coast), ('south coast', south_coast), ('north coast', north_coast)):
    pr = pairs(cells)
    dl = np.array([total[i, j] / KM2[i, j] for (i, j), _ in pr]) / len(years)
    ds = np.array([total[i, j] / KM2[i, j] for _, (i, j) in pr]) / len(years)
    diff = dl - ds
    flips = (RNG.choice([-1, 1], size=(2000, len(pr))) * diff).mean(1)
    print(f'paired swap {nm}: {len(pr)} pairs | land busier in {(dl > ds).sum()}, sea busier in {(ds > dl).sum()}, '
          f'level in {(dl == ds).sum()} | mean land {dl.mean():.4f}, mean paired sea {ds.mean():.4f} strokes per km2 a year, '
          f'ratio of means {dl.mean() / ds.mean() if ds.mean() else float("nan"):.2f} | random-swap 95 % range of the mean difference '
          f'{np.percentile(flips, 2.5):.4f} to {np.percentile(flips, 97.5):.4f}, observed {diff.mean():.4f}, '
          f'swaps as large: {(np.abs(flips) >= abs(diff.mean())).sum()} of 2000')

# Sensitivity: period halves and regions, pooled ratios only.
MAIN = (('coast against inland', coast, inland), ('coast against sea', coast, adj_sea),
        ('south coast against sea', south_coast, south_sea), ('north coast against sea', north_coast, north_sea),
        ('highlands against rest', highlands, land & ~highlands),
        ('central highlands against rest', central_highlands, land & ~central_highlands),
        ('south against rest', south, land & ~south), ('north against rest', north, land & ~north),
        ('south against north', south, north), ('west against east', west, east),
        ('high against lower', high, lower),
        ('volcanoes pooled against rest', volcanoes, land & ~volcanoes),
        ('glaciers pooled against rest', glaciers, land & ~glaciers),
        ('Vatnajokull box against rest', vatna_box, land & ~vatna_box))
for nm, a, b in MAIN:
    for lab, ys in (('2019-2022', range(0, 4)), ('2023-2025', range(4, 7))):
        A = GY[list(ys)][..., a].sum() / KM2[a].sum(); B = GY[list(ys)][..., b].sum() / KM2[b].sum()
        print(f'sensitivity {nm} {lab}: pooled {A / B if B else float("nan"):.2f}')
for nm, a, b in MAIN[:10]:
    for lab, reg in (('south, centre under 64.5 N', Y < 64.5), ('centre, 64.5 to 65.5 N', (Y >= 64.5) & (Y < 65.5)),
                     ('north, centre at least 65.5 N', Y >= 65.5), ('west, centre under 20 W', X < -20),
                     ('east, centre at least 16 W', X >= -16)):
        aa, bb = a & reg, b & reg
        if aa.sum() and bb.sum() and total[bb].sum():
            A = total[aa].sum() / KM2[aa].sum(); B = total[bb].sum() / KM2[bb].sum()
            print(f'sensitivity {nm} {lab}: pooled {A / B:.2f} | cells {int(aa.sum())} against {int(bb.sum())}')
# Pooled against mean of yearly ratios, and years above 1.
for nm, a, b in MAIN + (('south coast against inland', south_coast, inland), ('north coast against inland', north_coast, inland),
                        ('centre against rest', centre, land & ~centre), ('west against rest', west, land & ~west),
                        ('east against rest', east, land & ~east), ('Westfjords against rest', westfjords, land & ~westfjords),
                        ('east fjords against rest', eastfjords, land & ~eastfjords),
                        ('Reykjanes/SW against rest', reykjanes_sw, land & ~reykjanes_sw),
                        ('south-coast plain against rest', south_plain, land & ~south_plain),
                        ('Eyjafjallajokull against rest', eyja, land & ~eyja), ('Katla against rest', katla, land & ~katla),
                        ('Hekla against rest', hekla, land & ~hekla), ('Grimsvotn against rest', grimsvotn, land & ~grimsvotn),
                        ('Reykjanes volcano box against rest', reykjanes_volc, land & ~reykjanes_volc),
                        ('Vatnajokull >=600 m against rest', vatnajokull, land & ~vatnajokull),
                        ('Langjokull against rest', langjokull, land & ~langjokull),
                        ('Hofsjokull against rest', hofsjokull, land & ~hofsjokull)):
    if not a.sum():
        print(f'{nm} cells 0 | not testable at this threshold'); continue
    A = GY[..., a].sum(axis=(1, 2)) / KM2[a].sum()
    B = GY[..., b].sum(axis=(1, 2)) / KM2[b].sum()
    yr_ = np.where(B > 0, A / np.maximum(B, 1e-12), np.nan)
    print(f'{nm} cells {int(a.sum())} | pooled {A.sum() / B.sum() if B.sum() else float("nan"):.2f} | mean of yearly ratios {np.nanmean(yr_):.2f} '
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
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside Iceland'); return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % range {np.percentile(R, 2.5):.2f} to {np.percentile(R, 97.5):.2f}, maximum {R.max():.2f} | '
          f'as high as the real one: {(R >= real).sum()} | as low: {(R <= real).sum()}')


chance('south outline against the rest', south)
chance('north outline against the rest', north)
chance('coast outline against the rest', coast)
chance('central highlands outline against the rest', central_highlands)
chance('volcanoes pooled outline against the rest', volcanoes)
chance('Vatnajokull box outline against the rest', vatna_box)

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


fake('coast sets, broad elevation matched, from all the land', coast, land, 'broad')
fake('high grounds, from the cells under 600 m', high, lower, None)
fake('highlands sets, elevation matched, from all the land', highlands, land, 'elevation')
fake('volcano sets, elevation matched, from all the land', volcanoes, land, 'elevation')
fake('glacier sets, elevation matched, from all the land (they hold many of the highest cells)', glaciers, land, 'elevation')
fake('south sets, broad elevation matched, from all the land', south, land, 'broad')

t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: centre {Y[k]:.3f} N, {X[k]:.3f} E, {t[k]:.4f} strokes per km2 a year, mean elevation {elev[k]:.0f} m, counted {round(float(total[k]))}')
k = np.unravel_index(np.where(land, t, 1e9).argmin(), t.shape)
print(f'quietest cell: centre {Y[k]:.3f} N, {X[k]:.3f} E, {t[k]:.4f} strokes per km2 a year, mean elevation {elev[k]:.0f} m, counted {round(float(total[k]))}')
for nm, m in (('coast', coast), ('south coast', south_coast), ('north coast', north_coast), ('inland', inland),
              ('adjacent sea', adj_sea), ('highlands', highlands), ('central highlands', central_highlands),
              ('south', south), ('centre', centre), ('north', north), ('west', west), ('east', east),
              ('Westfjords', westfjords), ('east fjords', eastfjords), ('Reykjanes/SW', reykjanes_sw),
              ('south-coast plain', south_plain), ('high', high), ('Eyjafjallajokull', eyja), ('Katla', katla),
              ('Hekla', hekla), ('Grimsvotn', grimsvotn), ('Reykjanes volcano box', reykjanes_volc),
              ('volcanoes', volcanoes), ('Vatnajokull >=600 m', vatnajokull), ('Vatnajokull box', vatna_box),
              ('Langjokull', langjokull), ('Hofsjokull', hofsjokull), ('glaciers', glaciers), ('land', land)):
    cells = total[m]
    if not m.sum():
        print(nm, 'cells 0 | no quarter-degree cell centre in this pre-picked box at this threshold'); continue
    print(nm, 'cells', int(m.sum()), 'counted strokes', round(float(cells.sum())),
          'area km2', round(float(KM2[m].sum())), 'area share of land', round(float(KM2[m].sum() / KM2[land].sum()), 3),
          'strokes per km2 a year', round(float(cells.sum() / KM2[m].sum() / len(years)), 4),
          'mean elevation', round(float(elev[m].mean())) if m is not adj_sea else '-',
          'zero cells', int((cells < 0.5).sum()), 'cells under 10 strokes in 7 years', int((cells < 10).sum()),
          'median cell strokes', round(float(np.median(cells)), 1))
print('quarter-degree land cells', int(land.sum()), 'strokes', round(float(total[land].sum())), 'years', len(years),
      'days', len(days), days[0], 'to', days[-1])
print('strokes by calendar month %', [round(100 * float(n[mo == mm][:, land].sum() / total[land].sum()), 1) if total[land].sum() else 0 for mm in range(1, 13)])
print('strokes by year', [(y, round(float(n[yr == y][:, land].sum()))) for y in years])
print('strokes by latitude band %', [(f'{a}-{a + 1} N', round(100 * float(total[land & (Y >= a) & (Y < a + 1)].sum() / total[land].sum()), 1)) for a in range(63, 67)])
print('strokes by longitude band %', [(f'{a} to {a + 1}', round(100 * float(total[land & (X >= a) & (X < a + 1)].sum() / total[land].sum()), 1)) for a in range(-25, -13, 2)])
grid_rows = list(csv.DictReader(open(HERE + '/grid.csv')))
print('grid cells total', len(grid_rows), 'strokes', sum(int(r['strokes']) for r in grid_rows))
# Power framing, recomputed from the counted strokes above: what each group would hold
# at parity with its comparison ground, and at the matching ratio measured in a
# neighbour (Ireland winter high ground 2.10 and winter coast 1.91, ATDnet 2018-2025;
# Portugal summer high ground 2.26 and winter coast against inland 2.47, FLASHMAP
# 2019-2025; France high ground FLASHMAP repeat 1.53 and Atlantic coast 0.43, as
# quoted in countries/PT/test.md).
for nm, a, b, ref, refname in (
        ('high ground against lower', high, lower, 1.53, "France's high ground, FLASHMAP repeat"),
        ('highlands against rest', highlands, land & ~highlands, 2.10, "Ireland's winter high ground"),
        ('coast against inland', coast, inland, 1.91, "Ireland's winter coast"),
        ('south coast against inland', south_coast, inland, 2.47, "Portugal's winter coast against inland"),
        ('coast against adjacent sea', coast, adj_sea, 1.0, 'parity'),
        ('south against north', south, north, 1.0, 'parity'),
        ('volcanoes pooled against rest', volcanoes, land & ~volcanoes, 2.0, 'twice the rest'),
        ('glaciers pooled against rest', glaciers, land & ~glaciers, 2.0, 'twice the rest'),
        ('Vatnajokull box against rest', vatna_box, land & ~vatna_box, 2.0, 'twice the rest'),
        ('Reykjanes volcano box against rest', reykjanes_volc, land & ~reykjanes_volc, 2.0, 'twice the rest'),
        ('central highlands against rest', central_highlands, land & ~central_highlands, 2.0, 'twice the rest')):
    parity = dens(b) * KM2[a].sum()
    print(f'power {nm}: counted {round(float(total[a].sum()))} | at parity {round(float(parity))} '
          f'| at {refname} {ref}: {round(float(parity * ref))}')
# Quality forensics: busiest days, empty cells, odd against even years, and whether the
# daily counts show truncation (a cap such as 65535) or duplicated days.
day_tot = n[:, land].sum(1)
order = np.argsort(day_tot)[::-1]
print('forensics: days', len(days), '| days with no stroke in Iceland', int((day_tot == 0).sum()),
      '| share on the ten busiest days %', round(100 * float(day_tot[order[:10]].sum() / day_tot.sum()), 1) if day_tot.sum() else 0,
      '| busiest day', days[order[0]], round(float(day_tot[order[0]])),
      '| ten busiest days', [(str(days[k]), round(float(day_tot[k]))) for k in order[:10]],
      '| largest cell-day in box', round(float(n.max())), '| negative counts', int((n < 0).sum()),
      '| non-integer counts', int((n != np.round(n)).sum()))
seen = {}
dups = 0; dup_max = 0
for k in range(len(days)):
    key = n[k, land].tobytes()
    if key in seen and day_tot[k] > 0:
        dups += 1; dup_max = max(dup_max, int(day_tot[k]))
    seen[key] = k
print('forensics: duplicated non-empty days in the Iceland cells', dups,
      '| most strokes on any duplicated day', dup_max)
odd = np.isin(yr, (2019, 2021, 2023, 2025))
a_, b_ = n[odd][:, land].sum(0) / KM2[land], n[~odd][:, land].sum(0) / KM2[land]
print('forensics: rank correlation, odd years against even years',
      round(float(np.corrcoef(a_.argsort().argsort(), b_.argsort().argsort())[0, 1]), 2),
      '| empty land cells', int((total[land] == 0).sum()), 'of', int(land.sum()))
