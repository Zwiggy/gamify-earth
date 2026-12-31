"""Finland's usual yearly rain and snow in squares, 1991-2025, from the Finnish Meteorological Institute's own monthly 10 km maps (CC BY 4.0, at nic.funet.fi): squares.csv.
usage: python3 rain/FI/make_squares.py FOLDER     needs numpy, rasterio. The maps are fetched into FOLDER (rrmon_YEAR.tif, 0.2 MB each) unless they are there. Squares: 0.1 degree of latitude by 0.2 of longitude"""
import os, sys, urllib.request
import numpy as np, rasterio
from rasterio.warp import transform
U = 'https://www.nic.funet.fi/index/geodata/ilmatiede/10km_monthly_precipitation/geotiff/'; F = sys.argv[1]; S = []
for y in range(1991, 2026):
    p = f'{F}/rrmon_{y}.tif'
    if not os.path.exists(p): urllib.request.urlretrieve(U + f'rrmon_{y}.tif', p)
    with rasterio.open(p) as r: a = r.read().astype(float); t, crs = r.transform, r.crs
    assert a.shape[0] == 12, p; a[(a < -1) | (a > 2000)] = np.nan; S.append(a.sum(0))
U = np.mean(S, 0); la, lo = np.meshgrid(np.arange(59.5, 70.2, .1), np.arange(19, 32, .2), indexing='ij'); X, Y = transform('EPSG:4326', crs, (lo + .1).ravel(), (la + .05).ravel()); n = 0
with open(os.path.dirname(os.path.abspath(__file__)) + '/squares.csv', 'w') as o:
    o.write('lat_south,lon_west,year_mm\n')
    for a, b, x, y in zip(la.ravel(), lo.ravel(), X, Y):
        c, r = (int(np.floor(q)) for q in ~t * (x, y))
        if 0 <= r < U.shape[0] and 0 <= c < U.shape[1] and U[r, c] == U[r, c]: o.write(f'{a:.1f},{b:.1f},{U[r, c]:.0f}\n'); n += 1
print(len(S), 'years,', n, 'squares, mm a year from %.0f to %.0f, average %.0f' % (np.nanmin(U), np.nanmax(U), np.nanmean(U)))
