"""United States: mean land height and share of land in each 0.1 degree cell of the lower 48, to $US_DATA/height.npz. Needs numpy, Pillow.
From the open terrain tiles on AWS (https://registry.opendata.aws/terrain-tiles/), zoom 7, about 1 km between points: 308 small pictures."""
import io, math, os, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image
from fetch import AGENT, DATA
Z, W, S, E, N = 7, -126., 23., -66., 52.


def tile(t):
    p = f'{DATA}/tiles/{Z}-{t[0]}-{t[1]}.png'
    if not os.path.exists(p):
        q = urllib.request.Request(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{t[0]}/{t[1]}.png', headers={'User-Agent': AGENT})
        b = urllib.request.urlopen(q, timeout=60).read()
        open(p, 'wb').write(b)
    a = np.asarray(Image.open(p).convert('RGB')).astype(float)
    return a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768


if __name__ == '__main__':
    os.makedirs(DATA + '/tiles', exist_ok=True)
    f = lambda lat: int((1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * 2 ** Z)
    x0, x1, y0, y1 = int((W + 180) / 360 * 2 ** Z), int((E + 180) / 360 * 2 ** Z), f(N), f(S)
    with ThreadPoolExecutor(4) as p:
        R = list(p.map(tile, [(x, y) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)]))
    nx = x1 - x0 + 1
    A = np.vstack([np.hstack(R[i * nx:(i + 1) * nx]) for i in range(y1 - y0 + 1)])
    lon = (x0 + (np.arange(A.shape[1]) + .5) / 256) / 2 ** Z * 360 - 180
    lat = np.degrees(np.arctan(np.sinh(math.pi * (1 - 2 * (y0 + (np.arange(A.shape[0]) + .5) / 256) / 2 ** Z))))
    iy, ix = np.floor((lat - S) * 10 + 1e-9).astype(int), np.floor((lon - W) * 10 + 1e-9).astype(int)
    a, b = (iy >= 0) & (iy < 290), (ix >= 0) & (ix < 600)
    B, k = A[a][:, b], (iy[a][:, None] * 600 + ix[b][None]).ravel()
    n = np.bincount(k, minlength=174000)
    mean = lambda v: (np.bincount(k, v.ravel(), 174000) / n).reshape(290, 600)
    H = np.maximum(B, 0)                                                       # the sea floor counts as 0 m
    m = mean(H)
    np.savez(DATA + '/height', mean=m, sd=np.sqrt(np.maximum(mean(H ** 2) - m ** 2, 0)), land=mean((B > 0).astype(float)))
    print('highest cell %.0f m, points per cell %d to %d' % (m.max(), n.min(), n.max()))
