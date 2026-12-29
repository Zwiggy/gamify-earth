"""Level-5 test for Lithuania (see test.md for method and results).

Inputs: raw-lt/lt-YYYY.csv season files produced by fetch.py (May-Sep
2014-2026, not committed), raw/ne_10m_admin_0_countries.geojson (Natural
Earth, public domain), and the committed inputs beside this script:
osm-sites.csv and osm-turbines.csv (OpenStreetMap contributors, ODbL 1.0,
extracted 2026-12-29 via Overpass). Requires numpy, pandas, scipy, matplotlib.
Writes lt_level5_stats.json in the working directory.
"""
import csv, json, math, os
import numpy as np
from matplotlib.path import Path
from scipy.spatial import cKDTree

BASE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.abspath(os.path.join(BASE, "..", "..", ".."))
RAW = os.path.join(WORK, "raw-lt")
KX = 111.32 * math.cos(math.radians(55.2)); KY = 110.57
rng = np.random.default_rng(20261229)

def xy(lat, lon):
    return np.column_stack([np.asarray(lon) * KX, np.asarray(lat) * KY])

def load_lt_ground():
    geo = json.load(open(os.path.join(WORK, "raw", "ne_10m_admin_0_countries.geojson")))
    rings = []
    for f in geo["features"]:
        if f["properties"].get("ISO_A2") == "LT" or f["properties"].get("ISO_A2_EH") == "LT":
            g = f["geometry"]
            polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
            rings = [np.array(p[0], float) for p in polys]
    import pandas as pd
    frames = [pd.read_csv(os.path.join(RAW, f"lt-{y}.csv"),
                          usecols=["time_utc", "lat", "lon", "kind", "error_km"])
              for y in range(2014, 2027)]
    df = pd.concat(frames, ignore_index=True)
    lat = df["lat"].to_numpy(); lon = df["lon"].to_numpy()
    kind = df["kind"].to_numpy(); err = df["error_km"].to_numpy()
    year = df["time_utc"].str.slice(0, 4).astype(int).to_numpy()
    pts = np.column_stack([lon, lat]); inside = np.zeros(len(pts), bool)
    for ring in rings:
        inside |= Path(ring).contains_points(pts)
    m = inside & (kind == "ground")
    return xy(lat[m], lon[m]), err[m], year[m]

def count_near(strokes_xy, sites_xy, r):
    tree = cKDTree(strokes_xy)
    counts = tree.query_ball_point(sites_xy, r, return_length=True)
    per_site = [int(c) for c in counts]
    return sum(per_site), per_site

def test(strokes_xy, sites_xy, r=0.3, shifts=300):
    obs, per_site = count_near(strokes_xy, sites_xy, r)
    # Null: move the sites 3-8 km in a random direction (equivalent
    # relative displacement to moving every stroke, one tree build).
    tree = cKDTree(strokes_xy)
    expected = []
    for _ in range(shifts):
        ang = rng.uniform(0, 2 * math.pi, len(sites_xy))
        dist = rng.uniform(3, 8, len(sites_xy))
        moved = sites_xy + np.column_stack([dist * np.cos(ang), dist * np.sin(ang)])
        expected.append(int(tree.query_ball_point(moved, r, return_length=True).sum()))
    exp = float(np.mean(expected)); ratio = obs / exp if exp else float("nan")
    half = 1.96 * math.sqrt(obs) / exp if obs and exp else float("nan")
    return {"sites": int(len(sites_xy)), "strokes": int(len(strokes_xy)), "radius_km": r,
            "observed": obs, "expected_mean": round(exp, 2),
            "expected_sd": round(float(np.std(expected)), 2),
            "ratio": round(ratio, 3), "ratio_ci95": [round(ratio - half, 3), round(ratio + half, 3)],
            "per_site": per_site}

def main():
    strokes, err, year = load_lt_ground()
    sites = list(csv.DictReader(open(os.path.join(BASE, "osm-sites.csv"))))
    non_turbine = [s for s in sites if "power=generator" not in s["type"]]
    # deduplicate physical duplicates within 100 m (Vilnius TV Tower x2)
    def dedup(rows):
        kept = []
        for s in rows:
            p = xy([float(s["lat"])], [float(s["lon"])])[0]
            if all(math.hypot(*(p - xy([float(k["lat"])], [float(k["lon"])])[0])) > 0.1 for k in kept):
                kept.append(s)
        return kept
    tall = dedup([s for s in non_turbine if float(s["height_m"]) >= 150])
    tall100 = dedup([s for s in non_turbine if float(s["height_m"]) >= 100])
    def sxy(rows): return xy([float(s["lat"]) for s in rows], [float(s["lon"]) for s in rows])
    out = {}
    out["primary_ge150_r0.3"] = test(strokes, sxy(tall), 0.3)
    out["primary_sites"] = [{"name": s["name"], "height_m": float(s["height_m"]),
                             "lat": float(s["lat"]), "lon": float(s["lon"])} for s in tall]
    for r in (0.5, 1.0, 2.0):
        out[f"ge150_r{r}"] = test(strokes, sxy(tall), r)
    for e in (0.5, 0.2):
        out[f"ge150_err_le_{e}"] = test(strokes[err <= e], sxy(tall), 0.3)
    out["ge100_r0.3"] = test(strokes, sxy(tall100), 0.3)
    turbines = list(csv.DictReader(open(os.path.join(BASE, "osm-turbines.csv"))))
    out["turbines_all_unfiltered"] = test(strokes, sxy(turbines), 0.3, shifts=200)
    dated = [t for t in turbines if t["start_date"][:4].isdigit()]
    # time-filtered: group dated turbines by start year; for each group
    # count only strokes from that year onward, null shifts the same sets.
    from collections import defaultdict
    groups = defaultdict(list)
    for t in dated:
        groups[int(t["start_date"][:4])].append(t)
    obs = 0; group_sets = []
    for y0, ts in sorted(groups.items()):
        ss = strokes[year >= y0]
        obs += count_near(ss, sxy(ts), 0.3)[0]
        group_sets.append((ts, ss))
    trees = [(ts, cKDTree(ss)) for ts, ss in group_sets]
    exp_counts = []
    for _ in range(200):
        total = 0
        for ts, tree in trees:
            sites_xy = sxy(ts)
            ang = rng.uniform(0, 2 * math.pi, len(sites_xy)); dist = rng.uniform(3, 8, len(sites_xy))
            moved = sites_xy + np.column_stack([dist * np.cos(ang), dist * np.sin(ang)])
            total += int(tree.query_ball_point(moved, 0.3, return_length=True).sum())
        exp_counts.append(total)
    exp = float(np.mean(exp_counts)); ratio = obs / exp if exp else float("nan")
    half = 1.96 * math.sqrt(obs) / exp if obs and exp else float("nan")
    out["turbines_dated_time_filtered"] = {"sites": len(dated), "observed": obs,
        "expected_mean": round(exp, 2), "ratio": round(ratio, 3),
        "ratio_ci95": [round(ratio - half, 3), round(ratio + half, 3)]}
    with open(os.path.join(WORK, "raw-lt", "lt_level5_stats.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps(out, indent=1))

if __name__ == "__main__":
    main()
