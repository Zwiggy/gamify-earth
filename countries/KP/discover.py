"""Discover candidate ISS LIS V3 NetCDF granules, not lightning observations.

Usage: python3 discover.py 2022-05-01 2022-10-01 manifest.json
No account is needed for metadata. Data downloads require Earthdata Login.
The orbit bounding boxes are broad and do not imply coverage of North Korea
in every returned file. No data requests or authentication are made here.
"""
import argparse
import datetime as dt
import json
import pathlib
import sys
import time
import urllib.parse
import urllib.request

COLLECTION = "C3838944284-GHRC_DAAC"
CMR = "https://cmr.earthdata.nasa.gov/search/granules.json"
BBOX = "124,37.6,131,43.1"  # padded project border

def discover(start, end):
    params = {
        "collection_concept_id": COLLECTION, "bounding_box": BBOX,
        "temporal": f"{start}T00:00:00Z,{end}T00:00:00Z",
        "page_size": 2000,
    }
    url = CMR + "?" + urllib.parse.urlencode(params)
    cursor = None
    seen = set()
    files = {}
    expected = None
    while True:
        headers = {"Accept": "application/json", "User-Agent": "GamifyEarth-KP/1.0"}
        if cursor:
            headers["CMR-Search-After"] = cursor
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=90) as res:
            hits = int(res.headers["CMR-Hits"])
            next_cursor = res.headers.get("CMR-Search-After")
            entries = json.load(res)["feed"]["entry"]
        if expected is None:
            expected = hits
        if expected != hits:
            raise RuntimeError("Catalogue changed during pagination; rerun later")
        for entry in entries:
            ident = entry["id"]
            if ident in seen:
                raise RuntimeError("Duplicate catalogue record")
            seen.add(ident)
            name = entry["title"]
            if not name.endswith(".nc"):
                continue
            links = [link["href"] for link in entry.get("links", [])
                     if not link.get("inherited") and link.get("rel", "").endswith("/data#")
                     and link["href"].endswith("/" + name)]
            if len(links) != 1 or name in files:
                raise RuntimeError(f"Ambiguous NetCDF record: {name}")
            files[name] = {
                "name": name, "url": links[0], "cmr_id": ident,
                "orbit_start": entry.get("time_start"),
                "orbit_end": entry.get("time_end"),
                "size_mb": float(entry["granule_size"]),
            }
        if len(seen) == expected:
            break
        if not entries or not next_cursor or next_cursor == cursor or len(seen) > expected:
            raise RuntimeError("Incomplete or repeated CMR page")
        cursor = next_cursor
        time.sleep(1)
    return {
        "collection": COLLECTION, "bbox": BBOX,
        "start": str(start), "end": str(end), "cmr_hits_all_formats": expected,
        "netcdf_candidates": len(files),
        "approx_netcdf_size_mb": round(sum(x["size_mb"] for x in files.values()), 2),
        "files": sorted(files.values(), key=lambda x: x["name"]),
    }

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("start", type=dt.date.fromisoformat)
    p.add_argument("end", type=dt.date.fromisoformat)
    p.add_argument("output", type=pathlib.Path)
    a = p.parse_args()
    if not dt.date(2017, 3, 1) <= a.start < a.end <= dt.date(2023, 11, 17):
        p.error("Choose a nonempty interval in the 2017-03-01 to 2023-11-16 mission")
    if a.output.exists():
        p.error("Output exists; reuse the cached manifest or choose another path")
    manifest = discover(a.start, a.end)
    a.output.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print({k: v for k, v in manifest.items() if k != "files"}, file=sys.stderr)

if __name__ == "__main__":
    main()
