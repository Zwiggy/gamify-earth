"""Mongolia: reads the WGLC world grid (WWLLN network), used only as a third opinion in check.py. NOT the source of the map.
The file is wglc_timeseries_05m_monthly.nc from https://zenodo.org/records/20277101 (896 MB, CC BY-SA 4.0); it is fetched once by hand
(or by countries/VE/fetch.py, where that country is in the repo). read() below is the same as there."""
import calendar, math, os, sys, time, urllib.error, urllib.request
U = 'https://zenodo.org/api/records/20277101/files/wglc_timeseries_05m_monthly.nc/content'
NAME = 'wglc_timeseries_05m_monthly.nc'
BOX = 87.5, 41.5, 120.25, 52.25  # west, south, east, north
AGENT = 'gamify-earth-lightning/1.0 (+https://github.com/esaruoho/gamify-earth)'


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
