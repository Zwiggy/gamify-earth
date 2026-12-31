"""Volcanoes: check every contribution in volcanoes/, and rebuild docs/volcanoes.js and the score in README.md.
Standard library only. usage: python3 tools/volcanoes.py          (exit code 1 if something needs fixing)"""
from layer import PROOF, finish, need, read, rows, score, ROOT


def drawn(name, d, c):
    V, E = rows(d + '/volcanoes.csv'), rows(d + '/eruptions.csv'); K = {v['id'] for v in V}; need(len(K) == len(V), f'{name}/volcanoes.csv: the same id twice'); L = {}
    for e in E:
        need(e['volcano'] in K, f"{name}/eruptions.csv: {e['volcano']} is not in volcanoes.csv"); need(not e['size'] or 0 <= int(e['size']) <= 8, f'{name}/eruptions.csv: size must be 0 to 8: {e}')
        if 'nconfirmed' not in e['type']: L.setdefault(e['volcano'], []).append([int(e['year']), int(e['month'] or 0), int(e['day'] or 0), int(e['size']) if e['size'] else None])
    few = {e['volcano'] for e in E if e['source'] == 'NOAA'} - {e['volcano'] for e in E if e['source'] == 'catalogue'}      # only the significant eruptions are known
    c['n'] = sum(map(len, L.values())); c['v'] = [dict(i=v['id'], n=v['name'], y=float(v['lat']), x=float(v['lon']), h=int(float(v['height'])), z=v['zone'], e=sorted(L.get(v['id'], [])), **({'s': 1} if v['id'] in few else {})) for v in V]


P = {}
C = read('volcanoes', drawn, {**PROOF, 3: ['volcanoes.csv', 'eruptions.csv', 'map.png']})
score('volcanoes', C, P)
W = [[r['name'], r['country'], round(float(r['lat']), 2), round(float(r['lon']), 2), int(r['eruptions']), int(r['last_year']), int(r['largest'] or -1), int(r['deaths'] or 0)] for r in rows(f'{ROOT}/volcanoes/world.csv')]
finish('volcanoes', 'VOLCANOES', C, P, 'volcanoes', dict(world=W))
