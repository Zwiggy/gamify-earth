"""Electric field: check every contribution in efield/, and rebuild docs/efield.js and the score in README.md.
Standard library only. usage: python3 tools/efield.py          (exit code 1 if something needs fixing)"""
import os
from layer import finish, need, read, rows, score


def drawn(name, d, c):
    N, H, S = {}, {}, {}
    for r in rows(d + '/normals.csv'):
        k, m, lo, hi = int(r['month']), *(float(r[q]) for q in ('middle', 'low_tenth', 'high_tenth')); need(1 <= k <= 12 and lo <= m <= hi, f'{name}/normals.csv: impossible row {r}'); N.setdefault(r['station'], [0] * 12)[k - 1] = [round(m), round(lo), round(hi)]
    if os.path.exists(d + '/hours.csv'):
        for r in rows(d + '/hours.csv'): H.setdefault(r['station'], [None] * 24)[int(r['hour_utc'])] = [round(100 * float(r[q]) - 100, 1) for q in ('polar_night', 'ships_winter')]
    if os.path.exists(d + '/storm.csv'):
        for r in rows(d + '/storm.csv'): t = r['time_utc']; S.setdefault(r['station'], dict(d=t[:10], v=[]))['v'].append([int(t[11:13]) * 60 + int(t[14:16]), int(r['lowest']), int(r['highest']), int(int(r['strokes_10km']) > 0)])
    A = rows(d + '/stations.csv'); K = {s['id'] for s in A}; need(len(K) == len(A), f'{name}/stations.csv: the same id twice'); need(set(N) == K, f'{name}: every station needs its months in normals.csv'); c['st'] = []
    for s in A:
        need(-90 <= float(s['lat']) <= 90 and -180 <= float(s['lon']) <= 180, f'{name}/stations.csv: impossible place {s}'); i = s['id']
        q = dict(i=i, n=s['name'], y=float(s['lat']), x=float(s['lon']), d=int(s['days']), f=s['first_day'][:4], l=s['last_day'][:4], u=round(float(s['usual'])), lo=int(s['lowest']), hi=int(s['highest']), m=N.get(i))
        if i in H: need(None not in H[i], f'{name}/hours.csv: needs all 24 hours'); q['h'] = H[i]
        if i in S: q['s'] = S[i]
        c['st'].append(q)


P = {}
C = read('efield', drawn)
score('efield', C, P)
finish('efield', 'EFIELD', C, P, 'electric field')
