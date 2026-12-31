"""Finland's usual snow depth in the middle of March, 1991-2025, from the Finnish Meteorological Institute's own daily 10 km maps (CC BY 4.0, at nic.funet.fi): squares.csv.
usage: python3 snow/FI/make_squares.py FOLDER     needs numpy, rasterio. The maps are fetched into FOLDER (snow_YEAR.tif, 3 MB each) unless they are there. Squares: 0.1 degree of latitude by 0.2 of longitude"""
import calendar, os, sys, urllib.request
import numpy as np, rasterio
from rasterio.warp import transform
U = 'https://www.nic.funet.fi/index/geodata/ilmatiede/10km_daily_snow/geotiff/'; F = sys.argv[1]; S = []
for y in range(1991, 2026):
    p = f'{F}/snow_{y}.tif'
    if not os.path.exists(p): urllib.request.urlretrieve(U + f'snow_{y}.tif', p)
    with rasterio.open(p) as r:
        if r.count != 365 + calendar.isleap(y): print(y, 'left out: only', r.count, 'days, and the file does not say which'); continue
        a = r.read([68 + calendar.isleap(y) + i for i in range(1, 12)]).astype(float); t, crs = r.transform, r.crs      # 10-20 March
        a[(a < -2) | (a > 500)] = np.nan; S.append(np.clip(a, 0, None).mean(0))
U = np.mean(S, 0); la, lo = np.meshgrid(np.arange(59.5, 70.2, .1), np.arange(19, 32, .2), indexing='ij'); X, Y = transform('EPSG:4326', crs, (lo + .1).ravel(), (la + .05).ravel()); n = 0
with open(os.path.dirname(os.path.abspath(__file__)) + '/squares.csv', 'w') as o:
    o.write('lat_south,lon_west,march_cm\n')
    for a, b, x, y in zip(la.ravel(), lo.ravel(), X, Y):
        c, r = (int(np.floor(q)) for q in ~t * (x, y))
        if 0 <= r < U.shape[0] and 0 <= c < U.shape[1] and U[r, c] == U[r, c]: o.write(f'{a:.1f},{b:.1f},{U[r, c]:.0f}\n'); n += 1
print(len(S), 'years,', n, 'squares, cm from %.0f to %.0f, average %.0f' % (np.nanmin(U), np.nanmax(U), np.nanmean(U)))
