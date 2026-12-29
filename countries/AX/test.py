"""Level-5 test for Åland (see test.md for method and results).

Inputs: raw-ax/ax-YYYY.csv season files produced by fetch.py (May-Sep
2005-2026, not committed) and the committed inputs beside this script:
osm-turbines.csv and osm-sites.csv (OpenStreetMap contributors, ODbL 1.0,
extracted 2026-12-29 via Overpass; Långnabba start year 2022 from the
operator's interim report, noted in the CSV). Requires numpy and scipy (chi-square only).
Writes ax_level5_stats.json in the working directory.

Åland has no structure of 150 m or more in OSM (tallest mast inside the
polygon: 94.8 m), so the tall-structure test is the wind turbines: 24 of
the 32 OSM turbines in the archipelago box carry a start year, counting
only strokes from each turbine's start year onward. Ground strokes in the
whole fetch box are used, because several turbine clusters stand offshore
or on islets outside the land polygon.
"""
import csv, json, math, os
import numpy as np
from scipy.stats import chi2

BASE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.abspath(os.path.join(BASE, "..", "..", ".."))
RAW = os.path.join(WORK, "raw-ax")
KX = 111.32 * math.cos(math.radians(60.2)); KY = 110.57
rng = np.random.default_rng(20261229)

def xy(lat, lon):
    return np.column_stack([np.asarray(lon, float) * KX, np.asarray(lat, float) * KY])

def load_ground():
    lat, lon, err, year = [], [], [], []
    for y in range(2005, 2027):
        with open(os.path.join(RAW, f"ax-{y}.csv")) as fh:
            for r in csv.DictReader(fh):
                if r["kind"] != "ground":
                    continue
                lat.append(float(r["lat"])); lon.append(float(r["lon"]))
                err.append(float(r["error_km"])); year.append(y)
    return xy(lat, lon), np.array(err), np.array(year)

def count_time_filtered(strokes, years, sites, start_years, r, err=None, err_max=None):
    """Sum over sites of strokes within r km in/after the site's start year."""
    per_site = []
    for site, sy in zip(sites, start_years):
        m = years >= sy
        if err_max is not None:
            m &= err <= err_max
        d2 = ((strokes[m] - site) ** 2).sum(axis=1)
        per_site.append(int((d2 <= r * r).sum()))
    return sum(per_site), per_site

def shifted(sites):
    ang = rng.uniform(0, 2 * math.pi, len(sites))
    dist = rng.uniform(3, 8, len(sites))
    return sites + np.column_stack([dist * np.cos(ang), dist * np.sin(ang)])

def run(strokes, years, sites, start_years, r=0.3, err=None, err_max=None, shifts=300):
    obs, per_site = count_time_filtered(strokes, years, sites, start_years, r, err, err_max)
    expected = [count_time_filtered(strokes, years, shifted(sites), start_years, r, err, err_max)[0]
                for _ in range(shifts)]
    exp = float(np.mean(expected))
    # 95% Poisson range for the ratio, observed count as Poisson around exp.
    lo = chi2.ppf(0.025, 2 * obs) / 2 / exp if obs else 0.0
    hi = chi2.ppf(0.975, 2 * (obs + 1)) / 2 / exp
    return {"observed": obs, "expected": round(exp, 1), "ratio": round(obs / exp, 2),
            "ratio_ci95": [round(float(lo), 2), round(float(hi), 2)], "per_site": per_site}

def main():
    strokes, err, years = load_ground()
    with open(os.path.join(BASE, "osm-turbines.csv")) as fh:
        turb = list(csv.DictReader(fh))
    dated = [t for t in turb if t["start_year"]]
    sites = xy([t["lat"] for t in dated], [t["lon"] for t in dated])
    starts = [int(t["start_year"]) for t in dated]
    out = {"ground_strokes_bbox": int(len(strokes)), "turbines_total": len(turb),
           "turbines_dated": len(dated)}
    out["primary_300m"] = run(strokes, years, sites, starts, 0.3)
    out["err_le_0.5_300m"] = run(strokes, years, sites, starts, 0.3, err, 0.5)
    out["err_le_0.2_300m"] = run(strokes, years, sites, starts, 0.3, err, 0.2)
    for r in (0.5, 1.0, 2.0):
        out[f"band_{r}km"] = run(strokes, years, sites, starts, r, shifts=200)
    with open(os.path.join(BASE, "osm-sites.csv")) as fh:
        masts = [m for m in csv.DictReader(fh) if float(m["height_m"]) >= 80]
    msites = xy([m["lat"] for m in masts], [m["lon"] for m in masts])
    out["masts_ge80"] = len(masts)
    out["masts_ge80_300m"] = run(strokes, years, msites, [2005] * len(masts), 0.3)
    print(json.dumps(out, indent=1))
    with open("ax_level5_stats.json", "w") as fh:
        json.dump(out, fh, indent=1)

if __name__ == "__main__":
    main()
