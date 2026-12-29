"""Luxembourg: Deutscher Wetterdienst (DWD, Germany), Monthly lightning climatology for central Europe. Open, no key, CC BY 4.0.
The German grid covers 5-15 E, 46-56 N, so it holds all of Luxembourg. Same script as countries/DE with another box.
usage: python3 fetch.py 2025-05-01 2025-10-01 strokes.csv      (whole months, end not included; data starts in January 2007)
needs: pip install netCDF4 numpy      (the files are NetCDF 4, which the standard library cannot read)
The source is already a grid: for each month, the number of strokes in each 0.05 degree cell, from the LINET ground network.
This script writes one row per counted stroke, placed at the centre of its cell, with the time set to the start of its month.
Nothing finer is published. DWD does not say in the data set whether cloud strokes are included, so every row is "unknown".
One small file per month, fetched one at a time and kept in the folder dwd-lightning beside the output (or in $DWD_LIGHTNING),
so nothing is downloaded twice. For the map run grid.py, which reads the same folder, not tools/make_grid.py."""
import gzip, os, sys, time, urllib.error, urllib.request
U = 'https://opendata.dwd.de/climate_environment/CDC/grids_europe/monthly/lightning/density/LInumsum{}.nc.gz'
BOX = 5.6, 49.3, 6.7, 50.3  # west, south, east, north. The files cover 5-15 E, 46-56 N.


def month_file(ym, cache):
    """Path of one month's file, or None if DWD has not published that month."""
    p = f'{cache}/LInumsum{ym}.nc.gz'
    if os.path.exists(p):
        return p
    for k in range(4):
        try:
            b = urllib.request.urlopen(U.format(ym), timeout=120).read()
            gzip.decompress(b)
            open(p + '.part', 'wb').write(b); os.replace(p + '.part', p)
            time.sleep(.4)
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


def read(p):
    """(lat, lon, counts[lat, lon]) of one month. lat and lon are cell centres."""
    import netCDF4, numpy as np
    d = netCDF4.Dataset('month', memory=gzip.open(p).read())
    return np.array(d['lat'][:]), np.array(d['lon'][:]), np.ma.filled(d['LInum'][0], 0).round().astype(int)


def months(a, end):
    y, m = int(a[:4]), int(a[5:7])
    while f'{y}-{m:02}' < end[:7] or (f'{y}-{m:02}' == end[:7] and end[8:10] > '01'):
        yield f'{y}{m:02}'
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)


if __name__ == '__main__':
    cache = os.environ.get('DWD_LIGHTNING') or os.path.join(os.path.dirname(os.path.abspath(sys.argv[3])), 'dwd-lightning')
    os.makedirs(cache, exist_ok=True)
    n, none = 0, []
    with open(sys.argv[3], 'w') as o:
        o.write('time_utc,lat,lon,kind,peak_current_ka,error_km\n')
        for ym in months(sys.argv[1], sys.argv[2]):
            p = month_file(ym, cache)
            if not p:
                none.append(ym); continue
            lat, lon, c = read(p)
            for i in [i for i, v in enumerate(lat) if BOX[1] <= v <= BOX[3]]:
                for j in [j for j, v in enumerate(lon) if BOX[0] <= v <= BOX[2]]:
                    if c[i, j] > 0:
                        o.write(f'{ym[:4]}-{ym[4:]}-01T00:00:00Z,{lat[i]:.2f},{lon[j]:.2f},unknown,,\n' * int(c[i, j])); n += int(c[i, j])
    print('strokes', n, '| months not published:', none)
