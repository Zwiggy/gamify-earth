"""Read NASA's lightning files into one table. usage: python3 countries/US/repeat/read.py FOLDER     needs numpy, pandas. Writes FOLDER/all.pkl
The files are not behind a plain address: ask for them on the data request page of https://kscweather.ksc.nasa.gov/wxarchive/ (CGLSS and MERLIN cloud-to-ground). Links come by e-mail within a day, free. Put the zip files, unopened, in FOLDER as CGLSS-*.zip and MerlinCG-*.zip.
Also needed, both open, in FOLDER/geo/: https://aeronav.faa.gov/Obst_Data/DAILY_DOF_CSV.ZIP as dof.zip, and from https://www2.census.gov/geo/tiger/TIGER2024/ COUSUB/tl_2024_12_cousub.zip as county.zip and AREAWATER/tl_2024_12009, 12095, 12117 and 12127_areawater.zip as w12009.zip and so on."""
import glob, os, sys, zipfile
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd


def deg(s):
    """Three ways of writing a place in the same archive: 28:00:01, '29.1658' and 29.42499900. Older files leave out the minus of the west"""
    s = s.str.strip("'")
    if not s.str.contains(':').any(): return pd.to_numeric(s)
    q = s.str.extract(r'^(-?)(\d+):(\d+):([\d.]+)$'); v = (q[1].astype(float) + q[2].astype(float) / 60 + q[3].astype(float) / 3600) * np.where(q[0] == '-', -1, 1); return v.where(q[1].notna(), pd.to_numeric(s, errors='coerce'))


def one(f):
    z = zipfile.ZipFile(f); R = [l.decode('latin1').rstrip().split(',', 8) for l in z.open(z.namelist()[0])]; assert all(len(r) == 9 for r in R), f
    d = pd.DataFrame(R, columns=['t', 'lat', 'lon', 'ka', 'kind', 'a', 'b', 'ang', 'sensors']).drop(columns='sensors'); d['lat'] = deg(d.lat); d['lon'] = -deg(d.lon).abs()
    for c in ('ka', 'a', 'b', 'ang'): d[c] = pd.to_numeric(d[c])
    d['t'] = pd.to_datetime(d.t, format='mixed'); d['net'] = os.path.basename(f)[:5]; return d


if __name__ == '__main__':
    P = sys.argv[1].rstrip('/') + '/'
    with ProcessPoolExecutor(6) as X: d = pd.concat(list(X.map(one, sorted(glob.glob(P + '*.zip'), key=os.path.getsize, reverse=True))))
    d = d.sort_values('t', kind='stable').reset_index(drop=True); d.to_pickle(P + 'all.pkl'); print(len(d), 'strikes,', d.t.min(), 'to', d.t.max())
