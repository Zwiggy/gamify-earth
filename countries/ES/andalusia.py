"""Andalusia, one region of Spain: single flashes, used to check the country map and for the test. NOT the source of the map.
Lightning located by Spain's weather service AEMET, published by the Junta de Andalucia (REDIAM). Open, no key, CC BY 4.0.
usage: python3 andalusia.py 2025-01-01 2026-01-01 strokes.csv      (UTC dates, end not included; data starts in 2000)
Catalogue page: https://portalrediam.cica.es/geonetwork/static/api/records/43b161c4-7323-4433-a156-d6ecd94477ee
Each record is a FLASH, with one position and the number of strokes in it. This script writes one row per flash.
REDIAM's public download folder has two files per year:
  rayos_YEAR.dbf  every year from 2000: time to the second, position to four decimals, number of strokes
  db_YEAR.txt     from 2018 only: the same flashes, with peak current (kA), the long half-axis of the error
                  ellipse (km) and a mark for cloud flashes (TDE = 1). Its positions are cut to two decimals until 2022.
So the position always comes from the .dbf file, and current, error and kind from the .txt file where there is one.
Before 2018 there is no mark; the data model says every record is a flash to ground, so those rows are "ground".
Files are fetched one at a time and kept in the folder rediam beside the output (or in $REDIAM), never downloaded twice.
The folder is a public share on REDIAM's download site; SHARE below is the name of that share, taken from the page
https://portalrediam.cica.es/descargas . It is not a key. If it changes, read the new one from that page.
REDIAM also has a web service (WFS) with the same flashes. It states a limit of 5,000 records per request and has no
cloud mark, so this script does not use it.
The files up to 2015 cover a rectangle, 35.9-38.8 N, 7.6-1.6 W; from 2016 they are cut to the outline of Andalusia."""
import datetime as D, os, struct, sys, time, urllib.error, urllib.request
SHARE = 'mxHMWXyHfrCxyNK'
U = ('https://portalrediam.cica.es/descargas/public.php/dav/files/' + SHARE + '/04_RECURSOS_NATURALES/03_CLIMA/'
     '02_CARACTERIZACION_CLIMATICA/03_PRECIPITACION/03_TORMENTAS/DescargasElectricas/InfGeografica/')
AGENT = 'gamify-earth-lightning/1.0 (+https://github.com/esaruoho/gamify-earth)'


def have(path, cache):
    """Local copy of a file in the folder, or None if the server has no such file."""
    p = f'{cache}/{os.path.basename(path)}'
    if os.path.exists(p):
        return p
    os.makedirs(cache, exist_ok=True)
    for k in range(4):
        try:
            q = urllib.request.Request(U + path, headers={'User-Agent': AGENT, 'X-Requested-With': 'XMLHttpRequest'})
            with urllib.request.urlopen(q, timeout=300) as r, open(p + '.part', 'wb') as o:
                while b := r.read(1 << 20):
                    o.write(b)
            os.replace(p + '.part', p)
            time.sleep(2)
            return p
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if k == 3:
                raise
        except OSError:
            if k == 3:
                raise
        time.sleep(20 * (k + 1))


def dbf(path):
    """Rows of a dBase file as dicts of text."""
    with open(path, 'rb') as f:
        n, head, size = struct.unpack('<IHH', f.read(32)[4:12])
        fields = []
        while (d := f.read(32))[0] != 0x0D:
            fields.append((d[:11].split(b'\0')[0].decode(), d[16]))
        f.seek(head)
        data = f.read(n * size)
    for i in range(n):
        r, o, row = data[i * size:(i + 1) * size], 1, {}
        for name, length in fields:
            row[name] = r[o:o + length].decode('latin1').strip()
            o += length
        yield row


def year(y, cache):
    """Flashes of one year: (time, lat, lon, kind, current, error)."""
    p = have(f'InfVectorial/Shapes/rayos_{y}.dbf', cache)
    if not p:
        return
    extra = None
    if y >= 2018 and (q := have(f'InfAlfanum/db_{y}.txt', cache)):
        with open(q, encoding='latin1') as f:
            name = [c.upper() for c in f.readline().strip().split(';')]
            extra = [dict(zip(name, line.strip().split(';'))) for line in f if line.strip()]
    by_time = {}                                   # second of the year -> flashes in the .txt file not yet used
    for x in extra or []:
        by_time.setdefault((int(x['MM']), int(x['DD']), int(x['HH']), int(x['MI']), int(float(x['SS']))), []).append(x)
    for r in dbf(p):
        t = D.datetime(int(r['ANHO']), int(r['MES']), int(r['DIA']), int(r['HORA']), int(r['MINUTO']), min(int(r['SEGUNDO']), 59))
        la, lo = float(r['LAT']), float(r['LON'])
        kind, cur, err = 'ground', '', ''
        if extra is not None:
            # The two files list the same flashes, nearly always in the same order. Match on the second, then take the
            # first flash not yet used whose position agrees (the .txt positions are cut to two decimals in some years).
            c = by_time.get((int(r['MES']), int(r['DIA']), int(r['HORA']), int(r['MINUTO']), int(r['SEGUNDO'])), [])
            k = next((k for k, x in enumerate(c) if abs(float(x['LAT']) - la) < .011 and abs(float(x['LON']) - lo) < .011), None)
            if k is not None:
                x = c.pop(k)
                kind, cur, err = ('cloud' if x['TDE'] == '1' else 'ground'), f"{float(x['MXI']):g}", f"{float(x['SMA']):g}"
            else:
                kind = 'unknown'                   # no partner in the .txt file: cloud or ground is not known
        yield t, la, lo, kind, cur, err


def main(start, end, out):
    a, b = D.datetime.fromisoformat(start), D.datetime.fromisoformat(end)
    cache = os.environ.get('REDIAM') or os.path.join(os.path.dirname(os.path.abspath(out)), 'rediam')
    n = 0
    with open(out, 'w') as o:
        o.write('time_utc,lat,lon,kind,peak_current_ka,error_km\n')
        for y in range(a.year, (b - D.timedelta(seconds=1)).year + 1):
            for t, la, lo, kind, cur, err in sorted(year(y, cache) or []):
                if a <= t < b:
                    o.write(f'{t:%Y-%m-%dT%H:%M:%SZ},{la:.4f},{lo:.4f},{kind},{cur},{err}\n')
                    n += 1
    print('flashes', n)


if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
