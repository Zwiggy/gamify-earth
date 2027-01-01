"""Radiation: check every contribution in radiation/, and rebuild docs/radiation.js and the score in README.md.
Standard library only. usage: python3 tools/radiation.py          (exit code 1 if something needs fixing)"""
import os
from layer import finish, need, read, rows, score


def drawn(name, d, c):
    N, A = {}, rows(d + '/stations.csv'); K = {s['id'] for s in A}; need(len(K) == len(A), f'{name}/stations.csv: the same id twice'); k3 = lambda v: round(1000 * float(v))       # the page counts in nanosieverts
    for r in rows(d + '/normals.csv'):
        k, m, lo, hi = int(r['month']), *(k3(r[q]) for q in ('middle', 'low_tenth', 'high_tenth')); need(1 <= k <= 12 and 0 < lo <= m <= hi, f'{name}/normals.csv: impossible row {r}'); N.setdefault(r['station'], [None] * 12)[k - 1] = [m, lo, hi]
    need(set(N) <= K, f'{name}/normals.csv: a station that is not in stations.csv'); c['st'] = []
    for s in A:
        need(-90 <= float(s['lat']) <= 90 and -180 <= float(s['lon']) <= 180, f'{name}/stations.csv: impossible place {s}'); need(0 < float(s['usual']) < 5, f'{name}/stations.csv: is this microsieverts an hour? {s}')
        q = dict(i=s['id'], n=s['name'], y=float(s['lat']), x=float(s['lon']), f=s['first_day'][:4], l=s['last_day'], u=k3(s['usual']), t=k3(s['high_thousandth']))
        if None not in N.get(s['id'], [None]): q['m'] = N[s['id']]
        c['st'].append(q)
    if os.path.exists(d + '/volunteers.csv'): c['v'] = [[float(r['lat']), float(r['lon']), round(float(r['counts_a_minute'])), int(r['readings']), int(r['people']), int(r['last_year'])] for r in rows(d + '/volunteers.csv')]
    if os.path.exists(d + '/years.csv'): c['yr'] = [[int(r['year']), round(float(r['value']) - 100, 1)] for r in rows(d + '/years.csv')]
    if os.path.exists(d + '/snow.csv'): c['sn'] = [[int(r['from_cm']), int(r['to_cm']), float(r['percent_of_bare_ground'])] for r in rows(d + '/snow.csv')]


P = {}
C = read('radiation', drawn)
score('radiation', C, P)
finish('radiation', 'RADIATION', C, P, 'radiation')
