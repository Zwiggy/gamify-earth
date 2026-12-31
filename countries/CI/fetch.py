"""Ivory Coast (Cote d'Ivoire): FLASHMAP, a world grid of lightning strokes to ground, by Vrije Universiteit Amsterdam and University of East Anglia. Open, no key.
usage: python3 fetch.py 2025-01-01 2026-01-01 strokes.csv      (UTC dates, end not included; data covers 2019-2025)
needs: pip install netCDF4 numpy      (the file is NetCDF 4, which the standard library cannot read)
Ivory Coast's national weather service is SODEXAM (Societe d'Exploitation et de Developpement Aeroportuaire, Aeronautique et
Meteorologique, sodexam.com). Its VIGICLIMM modernisation includes lightning detection and forecasting, but no open archive of
located strokes, download or licence was found (see source.json).
So the country map comes from a world grid: for each day and each 0.25 degree cell (about 28 km), the number of strokes to
ground located by Vaisala's GLD360 network. Record: https://zenodo.org/records/18925362 . Licence: CC BY 4.0 in the record
and in the file; the README shows a CC BY-SA 4.0 badge.
This script writes one row per counted stroke, placed at the centre of its cell, with the time set to the start of its
UTC day. Nothing finer is published. Every row is "ground": the file holds ground strokes only. A year of the box around Ivory Coast is
millions of rows: the box is large and holds neighbours and sea as well.
The whole world is ONE file of 2.2 GB. It is fetched once and kept in the folder flashmap beside the output (or in
$FLASHMAP), so it is never downloaded twice; a broken download is picked up where it stopped. For another country, change BOX.
For the map run grid.py, which reads the same file, not tools/make_grid.py."""
import datetime as D, os, sys, time, urllib.error, urllib.request
U = 'https://zenodo.org/api/records/18925362/files/FLASHMAP_Daily_CG_Strokes_2019_2025.nc/content'
NAME = 'FLASHMAP_Daily_CG_Strokes_2019_2025.nc'
BOX = -9.0, 4.0, -2.0, 11.0  # west, south, east, north, in whole quarter degrees, a little outside the border
AGENT = 'gamify-earth-lightning/1.0 (+https://github.com/esaruoho/gamify-earth)'


def have(cache):
    """Path of the downloaded file. Downloads it if it is not there, continuing a part file if there is one."""
    p = f'{cache}/{NAME}'
    if os.path.exists(p):
        return p
    os.makedirs(cache, exist_ok=True)
    for k in range(6):
        try:
            done = os.path.getsize(p + '.part') if os.path.exists(p + '.part') else 0
            q = urllib.request.Request(U, headers={'User-Agent': AGENT, 'Range': f'bytes={done}-'})
            with urllib.request.urlopen(q, timeout=300) as r:
                if done and r.status != 206:       # the server did not continue: start again
                    done = 0
                with open(p + '.part', 'ab' if done else 'wb') as o:
                    while b := r.read(1 << 20):
                        o.write(b)
            os.replace(p + '.part', p)
            return p
        except (urllib.error.URLError, OSError):
            if k == 5:
                raise
            time.sleep(60 * (k + 1))               # Zenodo answered 504 once while this was written; waiting helped


def read(path, box=BOX):
    """South edges and west edges of the cells, days as dates, ground strokes per (day, lat, lon).
    The file's lat and lon are the south-west corners of its cells: read that way, its map fits other networks best (found
    when other countries were done from this file)."""
    import netCDF4
    import numpy as np
    ds = netCDF4.Dataset(path)
    la, lo = np.array(ds['lat'][:], float), np.array(ds['lon'][:], float)
    i, j = int(np.argmin(abs(la - box[1]))), int(np.argmin(abs(lo - box[0])))
    ny, nx = int(round((box[3] - box[1]) * 4)), int(round((box[2] - box[0]) * 4))
    t = netCDF4.num2date(ds['time'][:], ds['time'].units)
    days = [D.date(d.year, d.month, d.day) for d in t]
    n = np.zeros((len(days), ny, nx), np.float32)
    for k in range(0, len(days), 285):             # the file is stored in blocks of 285 days
        for v in ('CG_positive_stroke_count', 'CG_negative_stroke_count'):
            n[k:k + 285] += np.nan_to_num(np.ma.filled(ds[v][k:k + 285, i:i + ny, j:j + nx], 0))
    return la[i:i + ny], lo[j:j + nx], days, n


def main(start, end, out):
    cache = os.environ.get('FLASHMAP') or os.path.join(os.path.dirname(os.path.abspath(out)), 'flashmap')
    S, W, days, n = read(have(cache))
    a, b = D.date.fromisoformat(start[:10]), D.date.fromisoformat(end[:10])
    rows = 0
    with open(out, 'w') as o:
        o.write('time_utc,lat,lon,kind,peak_current_ka,error_km\n')
        for k, d in enumerate(days):
            if not a <= d < b:
                continue
            c = n[k].round().astype(int)
            for i, j in zip(*c.nonzero()):
                o.write(f'{d}T00:00:00Z,{S[i] + .125:.3f},{W[j] + .125:.3f},ground,,\n' * int(c[i, j]))
                rows += int(c[i, j])
    print('strokes', rows)


if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
