"""Where the Sun and the Moon are, and how much of the Sun is hidden, for many places at once. Needs numpy and astronomy-engine (MIT)."""
import datetime as D, functools
import numpy as np, astronomy as A
AU, RE, RSUN, RMOON = 149597870.69, 6378.137, 695700., 1737.4


@functools.lru_cache(200000)
def bodies(t):
    """Unix seconds -> Sun and Moon in km in the Earth's turning frame (x to 0 N 0 E), and how much of the Moon's disc centre is off the shadow's axis."""
    d = D.datetime.fromtimestamp(t, D.timezone.utc); q = A.Time.Make(d.year, d.month, d.day, d.hour, d.minute, d.second + d.microsecond / 1e6)
    R = A.Rotation_EQJ_EQD(q); g = np.radians(A.SiderealTime(q) * 15); c, s = np.cos(g), np.sin(g); out = []
    for b in (A.Body.Sun, A.Body.Moon):
        v = A.RotateVector(R, A.GeoVector(b, q, True)); out.append(np.array([c * v.x + s * v.y, -s * v.x + c * v.y, v.z]) * AU)
    return out


def place(lat, lon):
    a, o = np.radians(lat), np.radians(lon); e2 = .00669438; n = RE / np.sqrt(1 - e2 * np.sin(a) ** 2)
    up = np.stack([np.cos(a) * np.cos(o), np.cos(a) * np.sin(o), np.sin(a)], -1)
    return np.stack([n * np.cos(a) * np.cos(o), n * np.cos(a) * np.sin(o), n * (1 - e2) * np.sin(a)], -1), up


def look(t, lat, lon):
    """For one moment and many places: height of the Sun and of the Moon in degrees, share of the Sun's disc hidden (0 when the Sun is down)."""
    P, up = place(np.asarray(lat, float), np.asarray(lon, float)); sun, moon = bodies(t); u, h, r = [], [], []
    for b, R in ((sun, RSUN), (moon, RMOON)):
        v = b - P; d = np.linalg.norm(v, axis=-1); v = v / d[..., None]; u.append(v); h.append(np.degrees(np.arcsin(np.clip((v * up).sum(-1), -1, 1)))); r.append(np.arcsin(R / d))
    s = np.arccos(np.clip((u[0] * u[1]).sum(-1), -1, 1)); a, b = r; hid = np.zeros_like(s); inside = s <= abs(a - b); hid[inside] = np.minimum(1, (b / a) ** 2)[inside]
    k = (s < a + b) & ~inside
    if k.any():
        S, x, y = s[k], a[k], b[k]; p, q = np.arccos(np.clip((S * S + x * x - y * y) / (2 * S * x), -1, 1)), np.arccos(np.clip((S * S + y * y - x * x) / (2 * S * y), -1, 1))
        hid[k] = (x * x * (p - np.sin(2 * p) / 2) + y * y * (q - np.sin(2 * q) / 2)) / (np.pi * x * x)
    return h[0], h[1], np.where(h[0] > -.83, hid, 0)
