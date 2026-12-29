"""Shrink Natural Earth 1:50m countries (public domain) to data/borders.json.
usage: build_borders.py ne_50m_admin_0_countries.geojson ne_10m_admin_0_countries.geojson
The 1:50m outline leaves out many small islands. Where that costs a small country (under 30,000 km2) more than 5 % of its land,
or makes it more than 5 % too big, its outline comes from the finer 1:10m file instead.
Natural Earth draws Somaliland and Northern Cyprus on their own but gives them no country code, because ISO has none. They get codes
from the range ISO leaves free for such use, as Kosovo's XK is: XS and XN. They are this project's codes, not official ones.
Being on this map says nothing about who should govern a place."""
import json, math, os, sys
OWN = {'Somaliland': 'XS', 'Northern Cyprus': 'XN'}


def code(p):
    return OWN.get(p['ADMIN'], p.get('ISO_A2_EH'))


def shrink(g, places=2):
    """A country's outer rings, to a hundredth of a degree (a thousandth for the finer outlines)."""
    rings = []
    for poly in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]):
        r = []
        for x, y in (c[:2] for c in poly[0]):
            q = [round(x, places), round(y, places)]
            if not r or r[-1] != q:
                r.append(q)
        if len(r) > 3:
            rings.append(r)
    return rings


def km2(rings):
    return sum(abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(r, r[1:]))) / 2 * math.cos(math.radians(r[0][1])) * 111.19 ** 2 for r in rings)


out = {}
for f in json.load(open(sys.argv[1]))['features']:
    p, g = f['properties'], f['geometry']
    cc = code(p)
    if not cc or cc == '-99' or (cc in out and p['TYPE'] != 'Sovereign country' and p['TYPE'] != 'Country'):
        continue
    if cc == 'AU' and p['ADMIN'] != 'Australia':
        continue
    out[cc] = dict(name={'Aland': 'Åland'}.get(p['ADMIN'], p['ADMIN']), continent=p['CONTINENT'], rings=shrink(g))
fine = {}
for f in json.load(open(sys.argv[2]))['features']:
    fine.setdefault(code(f['properties']), []).extend(shrink(f['geometry'], 3))
for cc, b in out.items():
    a = km2(fine.get(cc, []))
    if 0 < a < 30000 and not .95 <= km2(b['rings']) / a <= 1.05:
        b['rings'] = fine[cc]
here = os.path.dirname(os.path.abspath(__file__))
json.dump(dict(sorted(out.items())), open(here + '/borders.json', 'w'), separators=(',', ':'), ensure_ascii=False)
print(len(out), 'countries and territories')
