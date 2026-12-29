"""Denmark: Danish Meteorological Institute (DMI), open data, no key.
usage: python3 fetch.py 2025-05-01 2025-10-01 strokes.csv      (end date not included; data starts in 2002)
One zip file per calendar year from DMI's bulk download, about 8 to 30 MB each, fetched one at a time and kept
in the folder dmi-bulk beside the output (or in $DMI_BULK), so nothing is downloaded twice.
Each row is one flash: DMI groups the strokes of a flash into one record with one position (1 to 27 strokes, 1.7 on average).
DMI gives no position error, so error_km stays empty. See quality.md."""
import datetime as D, json, os, sys, time, urllib.request, zipfile
U = 'https://opendataapi.dmi.dk/v2/lightningdata/bulk/{0}/{0}.zip'
BOX = 7.0, 54.0, 16.0, 58.0  # west, south, east, north: Denmark with Bornholm. The network sees further, less well.
KIND = {0: 'ground', 1: 'ground', 2: 'cloud'}  # DMI type: 0 cloud to ground negative, 1 cloud to ground positive, 2 cloud to cloud


def year_zip(y, cache):
    p = f'{cache}/{y}.zip'
    this_year = y == D.date.today().year
    if os.path.exists(p) and not (this_year and time.time() - os.path.getmtime(p) > 86400):
        return p
    for k in range(4):
        try:
            with urllib.request.urlopen(U.format(y), timeout=300) as r, open(p + '.part', 'wb') as o:
                while b := r.read(1 << 20):
                    o.write(b)
            os.replace(p + '.part', p)
            time.sleep(1)
            return p
        except OSError:
            if k == 3:
                raise
            time.sleep(10 * (k + 1))


def rows(path, a, end):
    with zipfile.ZipFile(path) as z:
        for name in sorted(z.namelist()):
            try:
                day = D.date.fromisoformat(name[:10])
            except ValueError:
                continue
            if not a <= day < end:
                continue
            with z.open(name) as f:
                for line in f:
                    if not line.strip():
                        continue
                    e = json.loads(line)
                    lon, lat = e['geometry']['coordinates'][:2]
                    if not (BOX[0] <= lon <= BOX[2] and BOX[1] <= lat <= BOX[3]):
                        continue
                    p = e['properties']
                    amp = p.get('amp')
                    if amp is None or abs(amp) > 1000:  # 999999.9 stands for "not measured"
                        amp = ''
                    yield p['observed'][:19] + 'Z', f'{lat:.4f}', f'{lon:.4f}', KIND.get(p.get('type'), 'unknown'), f'{amp:g}' if amp != '' else '', ''


if __name__ == '__main__':
    a, end = (D.date.fromisoformat(x) for x in sys.argv[1:3])
    out = sys.argv[3]
    cache = os.environ.get('DMI_BULK') or os.path.join(os.path.dirname(os.path.abspath(out)), 'dmi-bulk')
    os.makedirs(cache, exist_ok=True)
    n = 0
    with open(out, 'w') as o:
        o.write('time_utc,lat,lon,kind,peak_current_ka,error_km\n')
        for y in range(a.year, (end - D.timedelta(days=1)).year + 1):
            L = sorted(rows(year_zip(y, cache), a, end))
            for r in L:
                o.write(','.join(r) + '\n')
            n += len(L)
    print('strokes', n)
