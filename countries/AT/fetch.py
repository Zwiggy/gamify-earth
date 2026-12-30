"""Austria: hours with lightning to the ground, 1992-2024, from the national network ALDIS, on squares of 0.25 degree. Open, no key.
usage: python3 fetch.py 2024-05-01 2024-10-01 strokes.csv      (UTC dates, end not included)
needs: pip install pandas pyarrow      (the file is Parquet, which the standard library cannot read)
Record: https://zenodo.org/records/16761852 (Mayr, Wieser and others, CC BY 4.0). For each hour and square it says only yes or no:
was there at least one flash to the ground? So one row here is one HOUR with lightning in one square, not one stroke. It is placed at
the middle of the square. The file is fetched once and kept in $ALDIS (default: work/aldis in this repository, which git ignores)."""
import os, sys, urllib.request
NAME = 'all_currents_1992_2024.parquet'
U = f'https://zenodo.org/api/records/16761852/files/{NAME}/content'
AGENT = 'gamify-earth-lightning/1.0 (+https://github.com/esaruoho/gamify-earth)'
CACHE = os.environ.get('ALDIS', os.path.dirname(os.path.abspath(__file__)) + '/../../work/aldis')


def read():
    """Table of the hours with lightning: time, latitude, longitude (middles of the squares, on whole quarters of a degree)."""
    import pandas as pd
    p = f'{CACHE}/{NAME}'
    if not os.path.exists(p):
        os.makedirs(CACHE, exist_ok=True)
        with urllib.request.urlopen(urllib.request.Request(U, headers={'User-Agent': AGENT}), timeout=300) as r, open(p + '.part', 'wb') as o:
            while b := r.read(1 << 20):
                o.write(b)
        os.replace(p + '.part', p)
    d = pd.read_parquet(p, filters=[('flash_hour', '>', 0)])
    return d.sort_values(['time', 'latitude', 'longitude'])[['time', 'latitude', 'longitude']]


if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    d = read()
    d = d[(d.time >= sys.argv[1]) & (d.time < sys.argv[2])]
    with open(sys.argv[3], 'w') as o:
        o.write('time_utc,lat,lon,kind,peak_current_ka,error_km\n')
        for t, a, b in d.itertuples(index=False):
            o.write(f'{t:%Y-%m-%dT%H:%M:%SZ},{a:.2f},{b:.2f},ground,,\n')
    print('hours with lightning, all squares together', len(d))
