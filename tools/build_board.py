"""Rebuild the game board from the files: docs/board.js, GAPS.md and the scores in README.md. Standard library only."""
import csv, hashlib, json, math, os, re
from common import BORDERS, CELL, LEVELS, ROOT, country_folders, folder, level, load
C = load(ROOT + '/data/clues.json')
REPO = 'https://github.com/esaruoho/gamify-earth'


def clue(cc):
    r = C['regions'].get(BORDERS[cc]['continent'], C['regions']['*'])
    return {**r, **C['countries'].get(cc, {})}


# Brightness 0 to 89 of each square as one letter; a space is an empty square. Neither \" nor \\ is used, so JSON stays short.
LETTERS = [chr(c) for c in range(35, 127) if c != 92][:90]


def pack(cells):
    """Rows of the map from west to east: [south edge, west edge, letters, ...], edges in tenths of a degree."""
    g, last = [], None
    for y, x, v in sorted(cells):
        if last and last[0] == y and x - last[1] <= 8:
            g[-1] += ' ' * (x - last[1] - 1) + LETTERS[v]
        else:
            g += [y, x, LETTERS[v]]
        last = y, x
    return g


out, started = {}, set(country_folders())
for cc, b in BORDERS.items():
    k, n = clue(cc), level(cc)
    e = dict(n=b['name'], c=b['continent'], l=n, d=k['difficulty'], k=k['clue'], r=b['rings'])
    if cc in started and n == 0:
        e['tried'] = 1
    if n:
        s = load(folder(cc) + '/source.json')
        e['s'] = dict(a=s['attribution'], p=s.get('grid_period', ''), u=s['url'])
        if s.get('coverage_note'):
            e['s']['cn'] = s['coverage_note']
        if s.get('count_label'):
            e['s']['count_label'] = s['count_label']
    if n >= 3:
        R = [(int(round(float(r['lon_west']) / CELL)), int(round(float(r['lat_south']) / CELL)), int(r['strokes'])) for r in csv.DictReader(open(folder(cc) + '/grid.csv'))]
        den = [math.log(v / math.cos(math.radians(y * CELL + .05))) for x, y, v in R]
        o = sorted(den); lo, hi = o[len(o) // 50], o[int(len(o) * .995)]
        e['g'] = pack([(y, x, round(89 * min(1, max(0, (t - lo) / ((hi - lo) or 1))))) for (x, y, _), t in zip(R, den)])
        e['t'] = sum(v for *_, v in R)
    if os.path.exists(folder(cc) + '/fine.json') and os.path.exists(f'{ROOT}/docs/fine/{cc}.png'):
        f = load(folder(cc) + '/fine.json')                                # the sharp map (tools/make_fine.py)
        v = hashlib.md5(open(f'{ROOT}/docs/fine/{cc}.png', 'rb').read()).hexdigest()[:8]
        e['f'] = dict(b=f['box'], km=f['square_km'], p=f['period'], out=f['strikes_left_out'], n=f['strikes_counted'], v=v, **({'w': f['where']} if f.get('where') else {}), c=[v for xy in f['cells_left_coarse'] for v in xy])
    if n >= 3 and os.path.exists(folder(cc) + '/states.json'):
        e['st'] = load(folder(cc) + '/states.json')                        # figures and outlines of its states (countries/US/grid.py)
    out[cc] = e

people = {}
for f in sorted(os.listdir(ROOT + '/credits')):
    if f.endswith('.json'):
        c = load(f'{ROOT}/credits/{f}')
        p = people.setdefault(c['human'], dict(human=c['human'], agents=set(), points=0, tokens=0, unrecorded=0, countries=set()))
        k = clue(c['country'])['difficulty']
        p['points'] += k * (10 * (c['level_to'] - c['level_from']) or 5)
        p['agents'].add(c['agent']); p['countries'].add(c['country'])
        if c.get('tokens') is None:
            p['unrecorded'] += 1
        else:
            p['tokens'] += c['tokens']
P = [{**p, 'agents': sorted(p['agents']), 'countries': sorted(p['countries'])} for p in sorted(people.values(), key=lambda p: -p['points'])]
json_ = lambda v: json.dumps(v, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
open(ROOT + '/docs/board.js', 'w', encoding='utf-8').write(f'const REPO={json_(REPO)},LEVELS={json_(LEVELS)},EARTH={json_(out)},PEOPLE={json_(P)};\n')

lit = [cc for cc in out if out[cc]['l'] >= 3]
gaps = sorted((cc for cc in out if out[cc]['l'] < 3), key=lambda cc: (out[cc]['d'], out[cc]['n']))
D = {1: 'Easy', 2: 'Medium', 3: 'Hard'}
with open(ROOT + '/GAPS.md', 'w', encoding='utf-8') as o:
    o.write(f'# Dark countries\n\nBuilt by `tools/build_board.py`; do not edit by hand. {len(lit)} of {len(out)} countries and territories are lit. '
            'Pick any row and follow [AGENTS.md](AGENTS.md). Clues are hints, not confirmed sources; improve them in `data/clues.json`.\n\n'
            '| Code | Country | Level now | Difficulty | Clue |\n|---|---|---|---|---|\n')
    for cc in gaps:
        e = out[cc]
        o.write(f"| {cc} | {e['n']} | {e['l']} {LEVELS[e['l']]} | {D[e['d']]} | {e['k']} |\n")
tok = lambda p: ' + '.join(x for x in (f"{p['tokens']:,}" if p['tokens'] else '', 'not recorded' if p['unrecorded'] else '') if x) or '0'
score = f'**{len(lit)} of {len(out)} countries and territories are lit.**\n\n| Player | Agent | Countries | Points | Tokens given |\n|---|---|---|---|---|\n' + ''.join(
    f"| {p['human']} | {', '.join(p['agents'])} | {', '.join(p['countries'])} | {p['points']} | {tok(p)} |\n" for p in P)
t = open(ROOT + '/README.md', encoding='utf-8').read()
t = re.sub(r'(<!-- SCORE -->).*?(<!-- /SCORE -->)', lambda m: m[1] + '\n' + score + m[2], t, flags=re.S)
open(ROOT + '/README.md', 'w', encoding='utf-8').write(t)
print(len(lit), 'lit,', len(gaps), 'dark')
