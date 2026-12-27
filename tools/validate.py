"""Check every contribution. Standard library only. It never runs anyone's fetch script. usage: python3 tools/validate.py"""
import csv, json, os, re, sys
from common import BORDERS, PROOF, ROOT, STROKE_COLUMNS, country_folders, folder, level, load
bad = []
SOURCE = ['country', 'source', 'url', 'licence', 'licence_url', 'attribution', 'access', 'data_from', 'strokes_are', 'found_how']
CREDIT = ['date', 'country', 'human', 'agent', 'level_from', 'level_to', 'what']


def need(ok, msg):
    if not ok:
        bad.append(msg)


for cc in country_folders():
    d = folder(cc)
    need(cc in BORDERS, f'{cc}: not a two-letter country code in data/borders.json')
    if cc not in BORDERS:
        continue
    have = set(os.listdir(d))
    need(have & {'source.json', 'dead-ends.md'}, f'{cc}: needs source.json or dead-ends.md')
    for k, files in PROOF.items():
        if k > level(cc) + 1 and any(f in have for f in files):
            bad.append(f'{cc}: has files for level {k} but level {level(cc) + 1} is not complete')
            break
    try:
        s = load(d + '/source.json')
        if s:
            for k in SOURCE + (['years_in_grid', 'grid_period'] if 'grid.csv' in have else []):
                need(s.get(k), f'{cc}/source.json: "{k}" is empty')
            need(s.get('country') == cc, f'{cc}/source.json: country should be {cc}')
            for k in ('url', 'licence_url'):
                need(str(s.get(k, '')).startswith('https://') or str(s.get(k, '')).startswith('http://'), f'{cc}/source.json: {k} is not a web address')
        if 'sample.csv' in have:
            L = list(csv.reader(open(d + '/sample.csv')))
            need(','.join(L[0]) == STROKE_COLUMNS, f'{cc}/sample.csv: columns must be {STROKE_COLUMNS}')
            need(1 <= len(L) - 1 <= 1000, f'{cc}/sample.csv: 1 to 1000 rows')
            for r in L[1:]:
                if not (re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ', r[0]) and -90 <= float(r[1]) <= 90 and -180 <= float(r[2]) <= 180 and r[3] in ('ground', 'cloud', 'unknown')):
                    bad.append(f'{cc}/sample.csv: bad row {r}')
                    break
        if 'grid.csv' in have:
            P = [p for r in BORDERS[cc]['rings'] for p in r]
            x0, x1, y0, y1 = min(p[0] for p in P), max(p[0] for p in P), min(p[1] for p in P), max(p[1] for p in P)
            R = list(csv.DictReader(open(d + '/grid.csv')))
            need(R, f'{cc}/grid.csv: empty')
            need(all(y0 - .2 <= float(r['lat_south']) <= y1 + .2 and x0 - .2 <= float(r['lon_west']) <= x1 + .2 and int(r['strokes']) > 0 for r in R),
                 f'{cc}/grid.csv: a cell is outside the country or has no strokes')
    except (ValueError, KeyError, IndexError, TypeError) as e:
        bad.append(f'{cc}: {type(e).__name__}: {e}')
    for f in have:
        need(os.path.getsize(f'{d}/{f}') < 5e6, f'{cc}/{f}: over 5 MB. Raw strokes stay out of the repo')
credited = {}
for f in sorted(os.listdir(ROOT + '/credits')):
    if not f.endswith('.json'):
        continue
    try:
        c = load(f'{ROOT}/credits/{f}')
        for k in CREDIT:
            need(c.get(k) not in (None, ''), f'credits/{f}: "{k}" is empty')
        need(c.get('tokens') is None or (isinstance(c['tokens'], int) and c['tokens'] >= 0), f'credits/{f}: tokens is a whole number or null')
        need(c.get('tokens_how') in ('measured', 'estimated', 'not recorded'), f'credits/{f}: tokens_how is measured, estimated or not recorded')
        credited[c['country']] = max(credited.get(c['country'], 0), c['level_to'])
        need(c['country'] not in BORDERS or c['level_to'] <= level(c['country']), f"credits/{f}: claims level {c['level_to']}, the files show {level(c['country'])}")
    except (ValueError, KeyError, TypeError) as e:
        bad.append(f'credits/{f}: {type(e).__name__}: {e}')
for cc in country_folders():
    need(cc not in BORDERS or cc in credited, f'{cc}: nobody is credited. Add a file in credits/')
print('\n'.join('FIX  ' + b for b in bad) or f'OK: {len(country_folders())} countries, all checks pass')
sys.exit(bool(bad))
