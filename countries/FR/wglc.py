"""France: WWLLN Global Lightning Climatology and time series (WGLC), Kaplan and Lau, on Zenodo. Open, no key, CC BY-SA 4.0.
usage: python3 wglc.py 2025-01-01 2026-01-01 strokes.csv      (whole months, end not included; data covers 2010-2025)
needs: pip install netCDF4 numpy      (the file is NetCDF 4, which the standard library cannot read)
The source is already a grid, for the whole world: for each month and each cell of 5 arc-minutes (1/12 degree, about 9 km),
the strokes per km2 per day heard by the worldwide WWLLN radio network, scaled up by the authors for the strokes the network
misses. This script turns that back into a number of strokes (density x days in the month x area of the cell), rounds it,
and writes one row per stroke, placed at the centre of its cell, with the time set to the start of its month.
Nothing finer is published. WWLLN does not separate cloud from ground, so every row is "unknown".
The whole world is ONE file of 896 MB. It is fetched once and kept in the folder wglc beside the output (or in $WGLC),
so it is never downloaded twice; a broken download is picked up where it stopped. For another country, change BOX.
For the map run wglc_grid.py, which reads the same file and shares each source cell among the 0.1 degree cells it overlaps;
tools/make_grid.py would put a whole 5 arc-minute cell into whichever 0.1 degree cell its centre falls in."""
import calendar, math, os, sys, time, urllib.error, urllib.request
U = 'https://zenodo.org/api/records/20277101/files/wglc_timeseries_05m_monthly.nc/content'
NAME = 'wglc_timeseries_05m_monthly.nc'
BOX = -5.5, 41.0, 10.2, 51.6  # west, south, east, north: metropolitan France and Corsica and a margin of neighbours and sea.
# The repo outline for France also holds overseas departments far outside this box (see quality.md);
# they are not in this grid, and that is stated plainly rather than hidden.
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
            time.sleep(30 * (k + 1))


def read(path, box=BOX):
    """lat, lon (cell centres), months as (year, month), strokes per cell and month (month, lat, lon), area of a cell by lat in km2."""
    import netCDF4
    import numpy as np
    ds = netCDF4.Dataset(path)
    lat, lon = np.array(ds['lat'][:]), np.array(ds['lon'][:])
    i, j = np.where((lat > box[1]) & (lat < box[3]))[0], np.where((lon > box[0]) & (lon < box[2]))[0]
    t = netCDF4.num2date(ds['time'][:], ds['time'].units)
    months = [(d.year, d.month) for d in t]
    dens = np.ma.filled(ds['density'][:, i[0]:i[-1] + 1, j[0]:j[-1] + 1], 0).astype(float)   # strokes per km2 per day
    lat, lon = lat[i], lon[j]
    h = 1 / 24                                                                                    # half a cell, in degrees
    area = 6371.0088 ** 2 * math.radians(2 * h) * (np.sin(np.radians(lat + h)) - np.sin(np.radians(lat - h)))
    days = np.array([calendar.monthrange(y, m)[1] for y, m in months])
    return lat, lon, months, dens * days[:, None, None] * area[None, :, None], area


def main(start, end, out):
    cache = os.environ.get('WGLC') or os.path.join(os.path.dirname(os.path.abspath(out)), 'wglc')
    lat, lon, months, n, _ = read(have(cache))
    a, b = (int(start[:4]), int(start[5:7])), (int(end[:4]), int(end[5:7]))
    rows = 0
    with open(out, 'w') as o:
        o.write('time_utc,lat,lon,kind,peak_current_ka,error_km\n')
        for k, (y, m) in enumerate(months):
            if not a <= (y, m) < b:
                continue
            c = n[k].round().astype(int)
            for i, j in zip(*c.nonzero()):
                o.write(f'{y}-{m:02}-01T00:00:00Z,{lat[i]:.4f},{lon[j]:.4f},unknown,,\n' * int(c[i, j]))
                rows += c[i, j]
    print('strokes', rows)


if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
