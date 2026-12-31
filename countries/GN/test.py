"""Guinea level 5: does lightning prefer the west and north-west coast, the Fouta Djallon high
ground, the forest south-east, or the savanna east - and how does the busy ground move with the
season? Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE   (the FLASHMAP file fetch.py keeps)
Groups were picked from Guinea's geography before any group figures were looked at: latitude and
longitude bands; the four natural regions approximated by boxes (coastal Basse Guinee west of
12.5 W, the Fouta Djallon box, Haute Guinee in the east, Guinee Forestiere in the south-east);
elevation bands separate and pooled; Mount Nimba country; the border strip; and country within
40 km of Conakry, Boke, Kindia, Labe, Mamou, Faranah, Kankan, Siguiri, Kissidougou and
Nzerekore. The test runs on FLASHMAP's native 0.25 degree cells whose centre is inside Guinea,
2019-2025, lat/lon read as south-west cell corners. Each comparison is pooled and as a mean of
yearly ratios, with the years above 1 counted. Ranges come from resampling whole storm days,
whole years and whole months, 2,000 times each, because strokes arrive in storms and single
strokes are not independent. Chance is also checked by moving named outlines to every other
place they fit inside the country (95 % range and maximum reported separately, with the count of
moved outlines as extreme as the real one: many equally extreme means the place only leans) and
by drawing elevation-matched fake sets. Neighbouring countries' bands from the same file are
printed at the end. second.py repeats every comparison in WGLC."""
import csv, datetime as D, math, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read

BOX = -16.75, 6.5, -7.0, 13.5  # wider than Guinea, for the neighbour bands
south, west, days, cube = read(sys.argv[1], BOX)
years = np.array([d.year for d in days]); months = np.array([d.month for d in days])


def mask_of(cc):
    X, Y = np.meshgrid(west + .125, south + .125)
    m = np.zeros(X.shape, bool)
    for ring in BORDERS[cc]['rings']:
        m |= Path(ring).contains_points(np.c_[X.ravel(), Y.ravel()]).reshape(X.shape)
    return m


def cell_area(s):
    return 6371.0088 ** 2 * math.radians(.25) * (math.sin(math.radians(s + .25)) - math.sin(math.radians(s)))


areas_grid = np.array([cell_area(s) for s in south])[:, None] * np.ones((1, len(west)))
mask = mask_of('GN')
cells = np.argwhere(mask)
latc, lonc = south[cells[:, 0]] + .125, west[cells[:, 1]] + .125
ar = areas_grid[mask]
daily = cube[:, mask].astype(float)
total = daily.sum(0)
pos = {tuple(c): k for k, c in enumerate(cells)}
border = np.array([any((i + di, j + dj) not in pos for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)))
                   for i, j in cells])
# Mean elevation of each quarter-degree cell, from the 0.1 degree cells of elevation.csv whose
# centres lie in it (Copernicus DEM GLO-90). One coastal cell has no such tenth-degree cell.
elev = {}
for r in csv.DictReader(open(os.path.join(HERE, 'elevation.csv'))):
    elev[(float(r['lat_south']), float(r['lon_west']))] = (float(r['mean_elev_m']), float(r['max_elev_m']))
emean = np.full(len(cells), np.nan); emax = np.zeros(len(cells))
for k, (i, j) in enumerate(cells):
    vals = [elev.get((round(south[i] + a / 10, 1), round(west[j] + b / 10, 1))) for a in range(2) for b in range(2)]
    vals = [v for v in vals if v]
    if vals:
        emean[k] = np.mean([v[0] for v in vals]); emax[k] = max(v[1] for v in vals)
have_elev = np.isfinite(emean)


def dist(lat, lon):
    return 2 * 6371 * np.arcsin(np.sqrt(np.sin(np.radians(latc - lat) / 2) ** 2
                                        + math.cos(math.radians(lat)) * np.cos(np.radians(latc))
                                        * np.sin(np.radians(lonc - lon) / 2) ** 2))


G = {}
for lo, hi in [(7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13)]:
    G[f'lat {lo}-{hi}'] = (latc >= lo) & (latc < hi)
G['south under 9 N'] = latc < 9
G['north at least 11 N'] = latc >= 11
for lo, hi in [(-15, -14), (-14, -13), (-13, -12), (-12, -11), (-11, -10), (-10, -9), (-9, -7)]:
    G[f'lon {lo} to {hi}'] = (lonc >= lo) & (lonc < hi)
G['west, west of 12.5 W'] = lonc < -12.5
G['west-north, west of 12.5 W and at least 10.5 N'] = (lonc < -12.5) & (latc >= 10.5)
G['west-south, west of 12.5 W and under 10.5 N'] = (lonc < -12.5) & (latc < 10.5)
G['Basse Guinee approx, west of 12.5 W and under 11 N'] = (lonc < -12.5) & (latc < 11)
G['Boke-Gaoual country, 10.5-12 N, 14.75-13 W'] = (latc >= 10.5) & (latc < 12) & (lonc >= -14.75) & (lonc < -13)
G['Fouta Djallon box, at least 10 N, 13.5-11 W'] = (latc >= 10) & (lonc >= -13.5) & (lonc < -11)
G['Fouta high ground, box and at least 600 m'] = G['Fouta Djallon box, at least 10 N, 13.5-11 W'] & (emean >= 600)
G['rest of the Fouta box'] = G['Fouta Djallon box, at least 10 N, 13.5-11 W'] & ~(emean >= 600)
G['Haute Guinee box, at least 9.5 N, east of 10.5 W'] = (latc >= 9.5) & (lonc >= -10.5)
G['Guinee Forestiere box, under 9 N, east of 10.5 W'] = (latc < 9) & (lonc >= -10.5)
G['Mount Nimba country, 7-8.25 N, 8.75-8 W'] = (latc >= 7) & (latc < 8.25) & (lonc >= -8.75) & (lonc < -8)
G['border strip'] = border
for lo, hi in [(0, 100), (100, 200), (200, 400), (400, 600), (600, 800), (800, 1000)]:
    G[f'elev {lo}-{hi} m'] = have_elev & (emean >= lo) & (emean < hi)
G['elev at least 1000 m'] = have_elev & (emean >= 1000)
for th in (200, 400, 600, 800):
    G[f'elev at least {th} m'] = have_elev & (emean >= th)
    G[f'elev under {th} m'] = have_elev & (emean < th)
for name, la, lo in [('Conakry', 9.51, -13.71), ('Boke', 10.94, -14.29), ('Kindia', 10.06, -12.87),
                     ('Labe', 11.32, -12.28), ('Mamou', 10.38, -12.09), ('Faranah', 10.04, -10.74),
                     ('Kankan', 10.38, -9.31), ('Siguiri', 11.42, -9.17),
                     ('Kissidougou', 9.19, -10.10), ('Nzerekore', 7.76, -8.82)]:
    G[name + ' country, within 40 km'] = dist(la, lo) <= 40

COMPARISONS = []  # (label, group, other group or None for the rest, months or None)
for name in G:
    if name.startswith('elev under') or name == 'rest of the Fouta box':
        continue
    if name == 'elev at least 1000 m' or (name.startswith('elev ') and 'at least' not in name):
        COMPARISONS.append((name + ', against under 200 m', name, 'elev under 200 m', None))
    elif name.startswith('elev at least'):
        th = name.split()[3]
        COMPARISONS.append((name + f', against under {th} m', name, f'elev under {th} m', None))
    else:
        COMPARISONS.append((name + ', against the rest', name, None, None))
COMPARISONS += [
    ('south under 9 N, against north at least 11 N', 'south under 9 N', 'north at least 11 N', None),
    ('west-north, against west-south', 'west-north, west of 12.5 W and at least 10.5 N',
     'west-south, west of 12.5 W and under 10.5 N', None),
    ('Fouta high ground, against the rest of the Fouta box',
     'Fouta high ground, box and at least 600 m', 'rest of the Fouta box', None),
]
SEASONS = {'dry November-April': [11, 12, 1, 2, 3, 4], 'monsoon June-September': [6, 7, 8, 9],
           'peak July-August': [7, 8], 'May': [5], 'October': [10],
           'December-February': [12, 1, 2], 'March-May': [3, 4, 5], 'September-November': [9, 10, 11]}
for sname, ms in SEASONS.items():
    for gname in ['south under 9 N', 'north at least 11 N', 'west, west of 12.5 W',
                  'Fouta Djallon box, at least 10 N, 13.5-11 W',
                  'Guinee Forestiere box, under 9 N, east of 10.5 W',
                  'Haute Guinee box, at least 9.5 N, east of 10.5 W',
                  'elev at least 400 m']:
        other = 'elev under 400 m' if gname.startswith('elev') else None
        COMPARISONS.append((f'{gname}, {sname}', gname, other, ms))

rng = np.random.default_rng(7)
all_days = np.arange(len(days))
month_id = (years - 2019) * 12 + months
# Resampling whole days, years and months: for each season and unit kind, the resampled totals
# of every group (2000 x groups) and of all cells, computed once and reused by every comparison.
group_names = list(G)
day_group = np.column_stack([daily[:, G[n]].sum(1) for n in group_names])
boot = {}
for sname, ms in [(None, None)] + list(SEASONS.items()):
    sel_days = all_days if ms is None else all_days[np.isin(months, ms)]
    for kind, unit in (('days', all_days), ('years', years), ('months', month_id)):
        units = np.unique(unit[sel_days])
        unit_group = np.array([day_group[sel_days][unit[sel_days] == u].sum(0) for u in units])
        unit_total = np.array([daily[sel_days][unit[sel_days] == u].sum() for u in units])
        picks = rng.integers(0, len(units), size=(2000, len(units)))
        counts = np.zeros((2000, len(units)))
        np.add.at(counts, (np.arange(2000)[:, None], picks), 1)
        boot[(sname, kind)] = (counts @ unit_group, counts @ unit_total)


def ratio_of(a_total, a_area, b_total, b_area):
    return (a_total / a_area) / (b_total / b_area)


print(f'GN cells {len(cells)} strokes {int(total.sum())} area_km2 {ar.sum():.0f} '
      f'density {total.sum() / (ar.sum() * 7):.3f} per km2 a year')
print(f'cells with elevation {int(have_elev.sum())} mean elev {np.nanmean(emean):.0f} m '
      f'highest sampled point {emax.max():.0f} m at {latc[np.argmax(emax)]:.3f} N {-lonc[np.argmax(emax)]:.3f} W')
dens = total / (ar * 7)
for tag, k in [('busiest', int(np.argmax(dens))), ('quietest', int(np.argmin(dens)))]:
    print(f'{tag} cell centre {latc[k]:.3f} N {-lonc[k]:.3f} W density {dens[k]:.3f} '
          f'strokes {int(total[k])} mean elev {emean[k]:.0f} m')
print('strokes by year', {int(y): int(daily[years == y].sum()) for y in range(2019, 2026)})
print('share by month %', {int(m): round(100 * daily[months == m].sum() / daily.sum(), 2) for m in range(1, 13)})
bd = daily.sum(1)
print(f'busiest day {days[int(np.argmax(bd))]} {int(bd.max())} strokes; '
      f'days with no stroke in Guinea {int((bd == 0).sum())} of {len(days)}; '
      f'ten busiest days hold {100 * np.sort(bd)[-10:].sum() / bd.sum():.2f} %')
copied = daily[days.index(D.date(2022, 10, 2))].sum()
print(f'copied day 2022-10-02 strokes {int(copied)} share {100 * copied / daily.sum():.3f} % '
      f'identical to 2022-10-01: {bool((daily[days.index(D.date(2022, 10, 2))] == daily[days.index(D.date(2022, 10, 1))]).all())}')
odd = daily[np.isin(years, [2019, 2021, 2023, 2025])].sum(0)
even = daily[np.isin(years, [2020, 2022, 2024])].sum(0)
rank = lambda a: np.argsort(np.argsort(a))
print(f'odd/even years cell rank correlation {np.corrcoef(rank(odd), rank(even))[0, 1]:.2f}')
print()
print('| Cells | Cells | Strokes per km2 a year | Other cells | Strokes per km2 a year | Times the other cells | '
      'Range, storm days resampled | Range, years resampled | Range, months resampled | Years above 1 | Mean of yearly ratios |')
print('|---|---|---|---|---|---|---|---|---|---|---|')
for label, gname, oname, ms in COMPARISONS:
    sel = G[gname]
    other = ~sel if oname is None else G[oname]
    if gname.startswith('elev') or (oname or '').startswith('elev'):
        other = other & have_elev
        sel = sel & have_elev
    sname = None if ms is None else [k for k, v in SEASONS.items() if v == ms][0]
    day_sel = np.ones(len(days), bool) if ms is None else np.isin(months, ms)
    a_tot, b_tot = daily[day_sel][:, sel].sum(), daily[day_sel][:, other].sum()
    yrs = []
    for y in range(2019, 2026):
        m = day_sel & (years == y)
        yrs.append(ratio_of(daily[m][:, sel].sum(), ar[sel].sum(), daily[m][:, other].sum(), ar[other].sum()))
    rest_boot = {}
    for kind in ('days', 'years', 'months'):
        grp_boot, tot_boot = boot[(sname, kind)]
        a_boot = grp_boot[:, group_names.index(gname)]
        # elevation groups exclude the one cell without elevation; its strokes are in the
        # all-cells total, so "the rest" there is taken from the named under-threshold group
        b_boot = grp_boot[:, group_names.index(oname)] if oname else tot_boot - a_boot
        rest_boot[kind] = np.percentile((a_boot / ar[sel].sum()) / (b_boot / ar[other].sum()), [2.5, 97.5])
    span = 7 if ms is None else 7 * len(ms) / 12
    print(f'| {label} | {int(sel.sum())} | {a_tot / (ar[sel].sum() * span):.3f} | {int(other.sum())} | '
          f'{b_tot / (ar[other].sum() * span):.3f} | {ratio_of(a_tot, ar[sel].sum(), b_tot, ar[other].sum()):.2f} | '
          f'{rest_boot["days"][0]:.2f}-{rest_boot["days"][1]:.2f} | {rest_boot["years"][0]:.2f}-{rest_boot["years"][1]:.2f} | '
          f'{rest_boot["months"][0]:.2f}-{rest_boot["months"][1]:.2f} | {sum(x > 1 for x in yrs)} of 7 | {np.mean(yrs):.2f} |')
print()
# Period halves for the headline groups
for gname in ['west, west of 12.5 W', 'west-north, west of 12.5 W and at least 10.5 N',
              'north at least 11 N', 'south under 9 N', 'Fouta Djallon box, at least 10 N, 13.5-11 W',
              'Guinee Forestiere box, under 9 N, east of 10.5 W', 'elev at least 400 m',
              'Boke-Gaoual country, 10.5-12 N, 14.75-13 W']:
    sel = G[gname]; other = ~sel
    if gname.startswith('elev'):
        other = G['elev under 400 m']
    h = [ratio_of(daily[m][:, sel].sum(), ar[sel].sum(), daily[m][:, other].sum(), ar[other].sum())
         for m in (years <= 2022, years >= 2023)]
    print(f'halves {gname}: 2019-2022 {h[0]:.2f} 2023-2025 {h[1]:.2f}')
print()
# Moved outlines: every translation of the shape that fits inside Guinea
def moved(gname):
    sel = G[gname]
    shape = cells[sel]
    offs = shape - shape.min(0)
    real = ratio_of(total[sel].sum(), ar[sel].sum(), total[~sel].sum(), ar[~sel].sum())
    vals = []
    for di in range(cells[:, 0].min() - offs[:, 0].max(), cells[:, 0].max() + 1):
        for dj in range(cells[:, 1].min() - offs[:, 1].max(), cells[:, 1].max() + 1):
            placed = offs + (di, dj)
            if all(tuple(p) in pos for p in placed):
                idx = np.array([pos[tuple(p)] for p in placed])
                if (idx == np.where(sel)[0]).all():
                    continue
                keep = np.ones(len(cells), bool); keep[idx] = False
                vals.append(ratio_of(total[idx].sum(), ar[idx].sum(), total[keep].sum(), ar[keep].sum()))
    vals = np.array(vals)
    if len(vals):
        print(f'moved outline {gname}: real {real:.2f}, {len(vals)} other places, '
              f'95 % range {np.percentile(vals, 2.5):.2f}-{np.percentile(vals, 97.5):.2f}, '
              f'maximum {vals.max():.2f}, as extreme as real in its direction '
              f'{int((vals >= real).sum()) if real >= 1 else int((vals <= real).sum())} '
              f'({100 * ((vals >= real).mean() if real >= 1 else (vals <= real).mean()):.1f} %)')
    else:
        print(f'moved outline {gname}: real {real:.2f}, no other place fits')


for gname in ['west, west of 12.5 W', 'west-north, west of 12.5 W and at least 10.5 N',
              'Boke-Gaoual country, 10.5-12 N, 14.75-13 W',
              'Fouta Djallon box, at least 10 N, 13.5-11 W',
              'Guinee Forestiere box, under 9 N, east of 10.5 W',
              'Haute Guinee box, at least 9.5 N, east of 10.5 W',
              'south under 9 N', 'north at least 11 N', 'Boke country, within 40 km',
              'Labe country, within 40 km', 'Conakry country, within 40 km']:
    moved(gname)
print()
# Elevation-matched fakes
bands = [(0, 200), (200, 400), (400, 600), (600, 1e9)]


def fakes(gname):
    sel = G[gname] & have_elev
    real = ratio_of(total[sel].sum(), ar[sel].sum(), total[~sel].sum(), ar[~sel].sum())
    pools = []
    for lo, hi in bands:
        pool = np.where(have_elev & (emean >= lo) & (emean < hi))[0]
        pools.append((pool, int((sel & (emean >= lo) & (emean < hi)).sum())))
    hits = 0; vals = []
    for _ in range(2000):
        idx = np.concatenate([rng.choice(pool, size=k, replace=False) for pool, k in pools if k])
        keep = np.ones(len(cells), bool); keep[idx] = False
        v = ratio_of(total[idx].sum(), ar[idx].sum(), total[keep].sum(), ar[keep].sum())
        vals.append(v); hits += v >= real
    vals = np.array(vals)
    print(f'elevation-matched fakes {gname}: real {real:.2f}, fakes reaching it {hits} of 2000, '
          f'fake 95 % range {np.percentile(vals, 2.5):.2f}-{np.percentile(vals, 97.5):.2f}')


for gname in ['west, west of 12.5 W', 'west-north, west of 12.5 W and at least 10.5 N',
              'Boke-Gaoual country, 10.5-12 N, 14.75-13 W',
              'Fouta Djallon box, at least 10 N, 13.5-11 W',
              'Guinee Forestiere box, under 9 N, east of 10.5 W']:
    fakes(gname)
print()
# Power framing for quiet / null groups: counted strokes against parity and against a 1.5x lead
for gname, oname in [('elev at least 800 m', 'elev under 800 m'),
                     ('Fouta high ground, box and at least 600 m', None),
                     ('Mount Nimba country, 7-8.25 N, 8.75-8 W', None),
                     ('Labe country, within 40 km', None),
                     ('Guinee Forestiere box, under 9 N, east of 10.5 W', None)]:
    sel = G[gname]; other = ~sel if oname is None else G[oname]
    parity = total[other].sum() / ar[other].sum() * ar[sel].sum()
    print(f'power {gname}: counted {int(total[sel].sum())} strokes, parity would be {parity:.0f}, '
          f'a 1.5x lead would be {1.5 * parity:.0f}')
print()
# Neighbour bands from the same file
for cc in ['GN', 'CI', 'ML', 'SL', 'LR', 'GW', 'SN']:
    m = mask_of(cc)
    for lo, hi in [(7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13)]:
        band = m & ((south + .125 >= lo) & (south + .125 < hi))[:, None]
        if band.sum():
            print(f'neighbour {cc} {lo}-{hi} N cells {int(band.sum())} '
                  f'density {cube[:, band].sum() / (areas_grid[band].sum() * 7):.3f}')
    for lo, hi in [(-15, -14), (-14, -13), (-13, -12), (-12, -11), (-11, -10), (-10, -9), (-9, -8)]:
        band = m & ((west + .125 >= lo) & (west + .125 < hi))[None, :]
        if band.sum():
            print(f'neighbour {cc} lon {lo} to {hi} cells {int(band.sum())} '
                  f'density {cube[:, band].sum() / (areas_grid[band].sum() * 7):.3f}')
