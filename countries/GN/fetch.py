"""Guinea: FLASHMAP, a world grid of lightning strokes to ground, by Vrije Universiteit Amsterdam and
University of East Anglia. Open, no key.
usage: python3 fetch.py 2025-01-01 2026-01-01 strokes.csv   (UTC dates, end not included; data covers 2019-2025)
needs: pip install netCDF4 numpy   (the file is NetCDF 4, which the standard library cannot read)
Guinea's national weather service is the Agence Nationale de la Meteorologie (ANM, anmeteo.gov.gn),
created in December 2022 from the Direction Nationale de la Meteorologie. A 12-sensor Earth Networks
total-lightning network was installed for it in 2013, and a 2025 SOFF readiness request still lists
12 lightning detectors, but no open archive of located strokes, download or licence was found, and no
lightning totals by region for any year (see source.json). So the map comes from a world grid: for each
day and each 0.25 degree cell (about 28 km), the number of strokes to ground located by Vaisala's
GLD360 network. Record: https://zenodo.org/records/18925362 . Licence: CC BY 4.0 in the record and in
the file; the README in the record shows a CC BY-SA 4.0 badge, so the stricter reading is followed.
This script writes one row per counted stroke, at the centre of its cell, timed at the start of its
UTC day. Nothing finer is published. Every row is "ground": the file holds ground strokes only.
The whole world is one file of about 2.2 GB. It is fetched once and kept in the folder flashmap beside
the output (or in $FLASHMAP), so it is never downloaded twice; a broken download is picked up where it
stopped. For another country, change BOX. For the map run grid.py, which reads the same file."""
import datetime as D, os, sys, time, urllib.error, urllib.request
URL = 'https://zenodo.org/api/records/18925362/files/FLASHMAP_Daily_CG_Strokes_2019_2025.nc/content'
NAME = 'FLASHMAP_Daily_CG_Strokes_2019_2025.nc'
BOX = -15.5, 7.0, -7.5, 13.0  # west, south, east, north in whole quarter degrees, a little outside Guinea
AGENT = 'gamify-earth-lightning/1.0 (+https://github.com/esaruoho/gamify-earth)'


def have(cache):
    """Path of the downloaded file, downloading it first if needed and resuming a part file."""
    path = os.path.join(cache, NAME)
    if os.path.exists(path):
        return path
    os.makedirs(cache, exist_ok=True)
    for attempt in range(6):
        try:
            done = os.path.getsize(path + '.part') if os.path.exists(path + '.part') else 0
            req = urllib.request.Request(URL, headers={'User-Agent': AGENT, 'Range': f'bytes={done}-'})
            with urllib.request.urlopen(req, timeout=300) as r:
                if done and r.status != 206:
                    done = 0
                with open(path + '.part', 'ab' if done else 'wb') as o:
                    while chunk := r.read(1 << 20):
                        o.write(chunk)
            os.replace(path + '.part', path)
            return path
        except (urllib.error.URLError, OSError):
            if attempt == 5:
                raise
            time.sleep(60 * (attempt + 1))


def read(path, box=BOX):
    """South and west edges of the cells, the days, and ground strokes per (day, lat, lon).
    The file's lat and lon are the south-west corners of its cells, not their centres: read that way
    its map fits other networks best, as found when other countries were lit from this file."""
    import netCDF4
    import numpy as np
    ds = netCDF4.Dataset(path)
    la, lo = np.array(ds['lat'][:], float), np.array(ds['lon'][:], float)
    i = int(np.argmin(abs(la - box[1]))); j = int(np.argmin(abs(lo - box[0])))
    ny, nx = int(round((box[3] - box[1]) * 4)), int(round((box[2] - box[0]) * 4))
    days = [D.date(1970, 1, 1) + D.timedelta(days=int(x)) for x in ds['time'][:]]
    n = np.zeros((len(days), ny, nx), np.float32)
    for k in range(0, len(days), 365):
        for v in ('CG_positive_stroke_count', 'CG_negative_stroke_count'):
            n[k:k + 365] += np.nan_to_num(np.ma.filled(ds[v][k:k + 365, i:i + ny, j:j + nx], 0))
    ds.close()
    return la[i:i + ny], lo[j:j + nx], days, n


def main(start, end, out):
    cache = os.environ.get('FLASHMAP') or os.path.join(os.path.dirname(os.path.abspath(out)), 'flashmap')
    south, west, days, n = read(have(cache))
    a, b = D.date.fromisoformat(start[:10]), D.date.fromisoformat(end[:10])
    rows = 0
    with open(out, 'w') as o:
        o.write('time_utc,lat,lon,kind,peak_current_ka,error_km\n')
        for k, d in enumerate(days):
            if not a <= d < b:
                continue
            c = n[k].round().astype(int)
            for i, j in zip(*c.nonzero()):
                o.write(f'{d}T00:00:00Z,{south[i] + .125:.3f},{west[j] + .125:.3f},ground,,\n' * int(c[i, j]))
                rows += int(c[i, j])
    print('strokes', rows)


if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
