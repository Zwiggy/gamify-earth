"""Magnetic field: check every contribution in magnetic/, and rebuild docs/magnetic.js and the score in README.md.
Standard library only. usage: python3 tools/magnetic.py          (exit code 1 if something needs fixing)"""
from common import ROOT
from layer import finish, need, read, rows, score


def drawn(name, d, c):
    N, A = {}, rows(d + '/stations.csv'); K = {s['id'] for s in A}; need(len(K) == len(A), f'{name}/stations.csv: the same id twice')
    for r in rows(d + '/normals.csv'):
        m, h, v = int(r['month']), int(r['hour']), float(r['sixtieths']); need(1 <= m <= 12 and 0 <= h < 24 and abs(v) < 300, f'{name}/normals.csv: impossible row {r}'); N.setdefault(r['station'], [[None] * 24 for _ in range(12)])[m - 1][h] = round(v, 1)
    need(set(N) <= K, f'{name}: a station that is not in stations.csv'); c['st'] = []
    for s in A:
        need(-90 <= float(s['lat']) <= 90 and -180 <= float(s['lon']) <= 180, f'{name}/stations.csv: impossible place {s}'); need(0 < float(s['usual_day_deg']) <= float(s['biggest_turn_deg']) * 3 < 540, f'{name}/stations.csv: is this in degrees? {s}')
        c['st'].append(dict(i=s['id'], n=s['name'], y=float(s['lat']), x=float(s['lon']), f=s['first'][:7], u=float(s['usual_day_deg']), t=[float(s['biggest_turn_deg']), s['biggest_turn_hour']], **({'m': N[s['id']]} if s['id'] in N else {})))


def model(years=(1900, 1910, 1920, 1930, 1940, 1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020, 2025)):
    """IGRF-14 for the page: [years, [[n, m, 0 for g or 1 for h, one value a year, change a year], ...]]"""
    L = [l.split() for l in open(ROOT + '/magnetic/igrf14coeffs.txt') if l.strip() and l[0] != '#']; Y = [float(v) for v in L[1][3:-1]]; num = lambda v: int(float(v)) if float(v) == int(float(v)) else float(v)
    return [list(years), [[int(l[1]), int(l[2]), int(l[0] == 'h')] + [num(l[3 + Y.index(y)]) for y in years] + [num(l[-1])] for l in L[2:]]]


P = {}
C = read('magnetic', drawn)
score('magnetic', C, P)
finish('magnetic', 'MAGNETIC', C, P, 'magnetic field', dict(igrf=model()))
