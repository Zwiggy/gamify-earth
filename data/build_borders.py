"""Shrink Natural Earth 1:50m countries (public domain) to data/borders.json. usage: build_borders.py ne_50m_admin_0_countries.geojson"""
import json, os, sys
out = {}
for f in json.load(open(sys.argv[1]))['features']:
    p, g = f['properties'], f['geometry']
    cc = p.get('ISO_A2_EH')
    if not cc or cc == '-99' or (cc in out and p['TYPE'] != 'Sovereign country' and p['TYPE'] != 'Country'):
        continue
    if cc == 'AU' and p['ADMIN'] != 'Australia':
        continue
    rings = []
    for poly in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]):
        r = []
        for x, y in (c[:2] for c in poly[0]):
            q = [round(x, 2), round(y, 2)]
            if not r or r[-1] != q:
                r.append(q)
        if len(r) > 3:
            rings.append(r)
    out[cc] = dict(name=p['ADMIN'], continent=p['CONTINENT'], rings=rings)
here = os.path.dirname(os.path.abspath(__file__))
json.dump(dict(sorted(out.items())), open(here + '/borders.json', 'w'), separators=(',', ':'), ensure_ascii=False)
print(len(out), 'countries and territories')
