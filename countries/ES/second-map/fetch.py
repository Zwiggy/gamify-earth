"""Spain: WGLC monthly lightning climatology, open data, no key.

The source is a grid, not individual strokes, so this script has two modes:

  python3 fetch.py 2025-05-01 2025-11-01 sample.csv
      1,000 cell-month aggregates sampled in proportion to estimated
      strokes (deterministic seed), in the shared sample columns. Each row
      is a 5 arc-minute cell centre in a climatology month, NOT one stroke:
      the date is the middle of that month in 2010, kind is unknown, and
      error_km is about half the cell diagonal. The years in the arguments
      only choose the months; the climatology itself is fixed.

  python3 fetch.py --grid 2025-05-01 2025-11-01 grid.csv
      The same months area-weighted onto the shared 0.1 degree grid:
      lat_south,lon_west,strokes, with strokes scaled by the 12 years in
      the file's climatology bounds (2010-2021).

Needs: pip install netCDF4 numpy
The 144 MB NetCDF is downloaded once from Zenodo into a cache
(~/.cache/gamify-earth/, or $WGLC_CACHE) and verified by md5; it is never
downloaded again while the cached copy matches. Raw data stays out of
the repo. Country cells are those whose centre is inside Spain in
../../../data/borders.json, so run it from a checkout of this repository.
"""
import csv, datetime as D, hashlib, json, math, os, shutil, sys, urllib.request

RECORD = "https://zenodo.org/api/records/20277101"
FILENAME = "wglc_climatology_05m_monthly.nc"
MD5 = "b1727fe1ed9f1e39821e1adc29952412"
YEARS = 12
DAYS = {1: 31, 2: 28.25, 3: 31, 4: 30, 5: 31, 6: 30,
        7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}
UA = {"User-Agent": "gamify-earth-ES-fetch/1.0 (open data research)",
      "Accept": "application/json"}


def cached_file():
    path = os.environ.get("WGLC_CACHE") or os.path.join(
        os.path.expanduser("~/.cache/gamify-earth"), FILENAME)
    if os.path.exists(path) and md5(path) == MD5:
        return path
    os.makedirs(os.path.dirname(path), exist_ok=True)
    req = urllib.request.Request(RECORD, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        record = json.load(r)
    url = next(f["links"]["self"] for f in record["files"]
               if f["key"] == FILENAME)
    print("downloading once:", url, file=sys.stderr)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=300) as r, \
            open(path + ".part", "wb") as out:
        shutil.copyfileobj(r, out, 1024 * 1024)
    os.rename(path + ".part", path)
    if md5(path) != MD5:
        raise SystemExit(f"md5 mismatch for {path}; refusing to use it")
    return path


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def inside(lon, lat, rings):
    """Ray casting against the Natural Earth rings in borders.json."""
    for ring in rings:
        hit = False
        for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
            if (y1 > lat) != (y2 > lat) and \
                    lon < (x2 - x1) * (lat - y1) / (y2 - y1) + x1:
                hit = not hit
        if hit:
            return True
    return False


def load(months):
    import numpy as np
    from netCDF4 import Dataset
    ds = Dataset(cached_file())
    lat = np.asarray(ds.variables["lat"][:], float)
    lon = np.asarray(ds.variables["lon"][:], float)
    la = np.where((lat >= 27) & (lat <= 44.5))[0]
    lo = np.where((lon >= -19) & (lon <= 5))[0]
    dens = np.asarray(
        ds.variables["density"][:, la[0]:la[-1] + 1, lo[0]:lo[-1] + 1]
        .filled(np.nan), float)
    here = os.path.dirname(os.path.abspath(__file__))
    rings = json.load(open(os.path.join(
        here, "..", "..", "..", "data", "borders.json")))["ES"]["rings"]
    lats, lons = lat[la], lon[lo]
    mask = np.array([[inside(x, y, rings) for x in lons] for y in lats])
    return np, dens, lats, lons, mask


def write_sample(months, out_path):
    np, dens, lats, lons, mask = load(months)
    cell = 1 / 12
    area = np.broadcast_to(
        (cell * 111.2) ** 2 * np.cos(np.radians(lats))[:, None], mask.shape)
    weights, keys = [], []
    for m in months:
        w = np.where(mask, dens[m - 1] * DAYS[m] * area, 0.0)
        weights.append(np.nan_to_num(w).ravel())
        keys.extend((m, i) for i in range(w.size))
    weights = np.concatenate(weights)
    rng = np.random.default_rng(20261228)
    chosen = rng.choice(len(weights), size=1000, replace=False,
                         p=weights / weights.sum())
    rows = []
    for c in chosen:
        m, flat = keys[c]
        i, j = np.unravel_index(flat, mask.shape)
        rows.append((m, float(lats[i]), float(lons[j])))
    with open(out_path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["time_utc", "lat", "lon", "kind",
                    "peak_current_ka", "error_km"])
        for m, la, lo in sorted(rows):
            w.writerow([f"2010-{m:02d}-15T00:00:00Z", f"{la:.4f}",
                        f"{lo:.4f}", "unknown", "", "6.5"])
    print("sample cell-months", len(rows))


def write_grid(months, out_path):
    np, dens, lats, lons, mask = load(months)
    season = np.nansum(np.stack([dens[m - 1] * DAYS[m] for m in months]),
                        axis=0)  # strokes per km2 per mean season
    here = os.path.dirname(os.path.abspath(__file__))
    rings = json.load(open(os.path.join(
        here, "..", "..", "..", "data", "borders.json")))["ES"]["rings"]
    src = 1 / 12

    def overlaps(edges, centres):
        out = []
        for e in edges:
            lst = []
            for i, c in enumerate(centres):
                ov = min(e + 0.1, c + src / 2) - max(e, c - src / 2)
                if ov > 0:
                    lst.append((i, ov))
            out.append(lst)
        return out

    tlat = np.arange(27.0, 44.5, 0.1)
    tlon = np.arange(-19.0, 5.0, 0.1)
    lat_ov, lon_ov = overlaps(tlat, lats), overlaps(tlon, lons)
    rows = []
    for ti, la_list in enumerate(lat_ov):
        for tj, lo_list in enumerate(lon_ov):
            if not inside(tlon[tj] + 0.05, tlat[ti] + 0.05, rings):
                continue
            num = den = 0.0
            for si, ov_lat in la_list:
                w_lat = ov_lat * math.cos(math.radians(lats[si]))
                for sj, ov_lon in lo_list:
                    w = w_lat * ov_lon
                    num += w * season[si, sj]
                    den += w
            density = num / den if den else 0.0
            area = (0.1 * 111.2) ** 2 * math.cos(
                math.radians(tlat[ti] + 0.05))
            strokes = int(round(density * area * YEARS))
            if strokes > 0:
                rows.append((round(float(tlat[ti]), 1),
                             round(float(tlon[tj]), 1), strokes))
    with open(out_path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["lat_south", "lon_west", "strokes"])
        for a, b, c in sorted(rows):
            w.writerow([f"{a:.1f}", f"{b:.1f}", c])
    print("grid cells", len(rows), "strokes", sum(r[2] for r in rows))


if __name__ == "__main__":
    args = sys.argv[1:]
    grid_mode = bool(args and args[0] == "--grid")
    if grid_mode:
        args = args[1:]
    start, end = (D.date.fromisoformat(x) for x in args[:2])
    months, m = [], start.month
    while m != end.month:
        months.append(m)
        m = m % 12 + 1
    (write_grid if grid_mode else write_sample)(months, args[2])
