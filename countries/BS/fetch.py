"""The Bahamas: NOAA's Severe Weather Data Inventory, daily counts of lightning seen by the US ground network (Vaisala NLDN). Open, no key.
usage: python3 fetch.py 2025-05-01 2025-10-01 strokes.csv      (UTC dates, end not included; data starts in 1986)
The source is already a grid: one line per day and 0.1 degree cell, with a count. This script writes one row per counted
event, placed at the centre of its cell, with the time set to the start of its UTC day. Nothing finer is published.
One file per year (per month for the newest year), about 10 MB each, fetched one at a time and kept in the folder
nldn-tiles beside the output (or in $NLDN_TILES), so nothing is downloaded twice. Then run grid.py, not tools/make_grid.py."""
import datetime as D, gzip, os, sys, time, urllib.error, urllib.request
U = 'https://www.ncei.noaa.gov/pub/data/swdi/database-csv/v2/nldn-tiles-{}.csv.gz'
BOX = -80.5, 20.3, -72.0, 27.6  # west, south, east, north
# On these three days every count in the file is a multiple of ten and far too high. They are left out; see quality.md.
FAULTY = {'20220121', '20220122', '20220123'}


def have(name, cache):
    """Path of a downloaded file, or None if the server has no such file."""
    p = f'{cache}/nldn-tiles-{name}.csv.gz'
    if os.path.exists(p):
        return p
    for k in range(4):
        try:
            with urllib.request.urlopen(U.format(name), timeout=300) as r, open(p + '.part', 'wb') as o:
                while b := r.read(1 << 20):
                    o.write(b)
            os.replace(p + '.part', p)
            time.sleep(1)
            return p
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if k == 3:
                raise
        except OSError:
            if k == 3:
                raise
        time.sleep(10 * (k + 1))


def files(y, cache):
    p = have(str(y), cache)
    return [p] if p else [q for q in (have(f'{y}{m:02}', cache) for m in range(1, 13)) if q]


if __name__ == '__main__':
    a, end = (x.replace('-', '')[:8] for x in sys.argv[1:3])
    cache = os.environ.get('NLDN_TILES') or os.path.join(os.path.dirname(os.path.abspath(sys.argv[3])), 'nldn-tiles')
    os.makedirs(cache, exist_ok=True)
    n = 0
    with open(sys.argv[3], 'w') as o:
        o.write('time_utc,lat,lon,kind,peak_current_ka,error_km\n')
        for y in range(int(a[:4]), int((D.date.fromisoformat(sys.argv[2][:10]) - D.timedelta(days=1)).year) + 1):
            for p in files(y, cache):
                with gzip.open(p, 'rt') as f:
                    for line in f:
                        if not line[:1].isdigit():
                            continue
                        day, lon, lat, c = line.split(',')
                        if a <= day < end and day not in FAULTY and BOX[0] <= float(lon) <= BOX[2] and BOX[1] <= float(lat) <= BOX[3]:
                            o.write(f'{day[:4]}-{day[4:6]}-{day[6:8]}T00:00:00Z,{float(lat):.1f},{float(lon):.1f},ground,,\n' * int(c)); n += int(c)
    print('strokes', n)
