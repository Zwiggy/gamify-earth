"""United States: downloads the open lightning data, and writes Alaska's single strokes in the shared columns.
usage: python3 fetch.py 2013-01-01 2027-01-01 strokes.csv      (UTC dates, end not included; Alaska, 2012 on)
       python3 fetch.py --all                                  (fetches everything the other scripts here need: 2.3 GB)
Everything is kept in $US_DATA (default: work/us-data in this repository, which git ignores) and never fetched twice. No key, no account.
 - Lower 48 states: the National Lightning Detection Network, counts per 0.1 degree, month and hour, 2003-2025, by Cummins, Cecil and
   Murphy: https://zenodo.org/records/25096706 (CC BY 4.0, 2.1 GB). Single strikes of that network are not open.
 - Alaska: single strokes of the Alaska Lightning Detection Network, Bureau of Land Management: https://fire.ak.blm.gov/predsvcs/maps.php
 - Hawaii has no open network of its own. grid.py takes it from the world grid FLASHMAP (countries/NL/world/fetch.py downloads that).
 - State outlines, rivers, lakes and cities: Natural Earth, public domain."""
import csv, datetime as D, io, os, sys, time, urllib.parse, urllib.request, zipfile
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.environ.get('US_DATA', HERE + '/../../work/us-data')
AGENT = 'gamify-earth-lightning/1.0 (+https://github.com/esaruoho/gamify-earth)'
AK = 'https://fire.ak.blm.gov' + urllib.parse.quote('/content/maps/aicc/Data/Data (zipped text)/')
NE = 'https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/'
FILES = {'nldn.tgz': 'https://zenodo.org/api/records/25096706/files/NLDN_Reclassified_2003-2025_Grid_0.1.tgz/content',
         'alaska.zip': AK + 'Historical_Lightning_2012_forward_as_txt.zip', 'alaska-now.zip': AK + 'CurrentYearLightning_TXT.zip',
         'states.geojson': NE + 'ne_50m_admin_1_states_provinces.geojson', 'rivers.geojson': NE + 'ne_10m_rivers_lake_centerlines.geojson',
         'rivers-na.geojson': NE + 'ne_10m_rivers_north_america.geojson', 'lakes.geojson': NE + 'ne_10m_lakes.geojson',
         'cities.geojson': NE + 'ne_10m_populated_places.geojson'}


def have(name):
    p = f'{DATA}/{name}'
    if not os.path.exists(p):
        os.makedirs(DATA, exist_ok=True)
        for k in range(4):
            try:
                q = urllib.request.Request(FILES[name], headers={'User-Agent': AGENT})
                with urllib.request.urlopen(q, timeout=300) as r, open(p + '.part', 'wb') as o:
                    while b := r.read(1 << 20):
                        o.write(b)
                os.replace(p + '.part', p)
                break
            except OSError:
                if k == 3:
                    raise
                time.sleep(30 * (k + 1))
    return p


def alaska(start, end):
    """Alaska's strokes, ground and cloud, exact repeats dropped. The current year has its own file, which is refreshed more often."""
    seen, a, b = set(), start[:10], end[:10]
    for z in ('alaska.zip', 'alaska-now.zip'):
        with zipfile.ZipFile(have(z)) as f:
            n = next(q for q in f.namelist() if 'TOA' in q and q.endswith('.txt'))
            for r in csv.DictReader(io.TextIOWrapper(f.open(n), 'utf-8-sig')):
                t = r['UTCDATETIME']                                    # 6/5/2013 1:02:03: no leading zeros
                (m, d, y), hms = map(int, t.split()[0].split('/')), t.split()[1].zfill(8)
                day = f'{y}-{m:02}-{d:02}'
                k = (t, r['LATITUDE'], r['LONGITUDE'], r['AMPLITUDE'])
                if a <= day < b and k not in seen:
                    seen.add(k)
                    yield (f'{day}T{hms}Z', float(r['LATITUDE']), float(r['LONGITUDE']), 'ground' if r['STROKETYPE'] == 'GROUND_STROKE' else 'cloud',
                           float(r['AMPLITUDE']) / 1000, r['ERRSEMIMAJOR'])


if __name__ == '__main__':
    if sys.argv[1:] == ['--all']:
        for q in FILES:
            print(q, os.path.getsize(have(q)))
    elif len(sys.argv) == 4:
        n = 0
        with open(sys.argv[3], 'w') as o:
            o.write('time_utc,lat,lon,kind,peak_current_ka,error_km\n')
            for r in alaska(*sys.argv[1:3]):
                o.write('%s,%.4f,%.4f,%s,%.1f,%s\n' % r)
                n += 1
        print('strokes', n)
    else:
        sys.exit(__doc__)
