"""Lithuania: lightning locations from the Finnish Meteorological Institute.

The Lithuanian Hydrometeorological Service operates NORDLIS detectors in
Lithuania (Birzai, Silute and Varena in the network from March 2014, a
fourth at Raseiniai added later); the network data are processed by FMI and
published through FMI open data, CC BY 4.0, with no key.

Usage:
    python3 fetch.py 2025-05-01 2025-10-01 strokes.csv

The end date is not included.  The bounding box covers Lithuania and a small
margin of sea and neighbouring land (Latvia, Belarus, Poland and
Kaliningrad); the grid step keeps only cells whose centre is inside
Lithuania, and strokes are clipped to the Lithuanian polygon in analysis.  Requests are split into five-day windows and at
most four run at once.

Each row is one located stroke, not a flash.  FMI also returns a
multiplicity value (the first stroke of a flash carries the flash's stroke
count, later strokes carry 0); it is not written out, because the output
columns are the project's standard six.  Counting every ground stroke, as
the grid does, gives about 1.8 times the number of ground flashes in Lithuania
(measured May-September 2026; see quality.md).
"""

import csv
import datetime as dt
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

ENDPOINT = "https://opendata.fmi.fi/wfs"
# west, south, east, north: Lithuania (about 21.8-28.2 E, 57.5-59.7 N) + margin
BBOX = "20.7,53.8,27.0,56.6"
WINDOW = dt.timedelta(days=5)


def local_name(tag):
    return tag.rsplit("}", 1)[-1]


def fetch_window(window):
    start, end = window
    params = {
        "service": "WFS",
        "version": "2.0.0",
        "request": "getFeature",
        "storedquery_id": "fmi::observations::lightning::multipointcoverage",
        "starttime": start.strftime("%Y-%m-%dT%H:%M:%SZ"),
        # FMI treats both ends as included, so stop one second before the
        # next window starts; this keeps windows from overlapping.
        "endtime": (end - dt.timedelta(seconds=1)).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "bbox": BBOX,
    }
    url = ENDPOINT + "?" + urllib.parse.urlencode(params)
    payload = None
    for attempt in range(5):
        try:
            request = urllib.request.Request(
                url, headers={"User-Agent": "gamify-earth LT contribution"}
            )
            with urllib.request.urlopen(request, timeout=90) as response:
                payload = response.read()
            break
        except urllib.error.HTTPError as error:
            if error.code not in (429, 500, 502, 503, 504) or attempt == 4:
                raise
            time.sleep(10 * (attempt + 1))
        except OSError:
            if attempt == 4:
                raise
            time.sleep(10 * (attempt + 1))

    root = ET.fromstring(payload)
    positions = None
    values = None
    for element in root.iter():
        name = local_name(element.tag)
        if name == "positions":
            positions = element.text or ""
        elif name == "doubleOrNilReasonTupleList":
            values = element.text or ""
    if positions is None or not positions.strip():
        return []

    points = [line.split() for line in positions.strip().splitlines() if line.strip()]
    tuples = [line.split() for line in (values or "").strip().splitlines() if line.strip()]
    if len(points) != len(tuples):
        raise ValueError(
            f"FMI returned {len(points)} positions but {len(tuples)} value rows "
            f"for {start.date()} to {end.date()}"
        )

    rows = []
    for (lat, lon, epoch), value in zip(points, tuples):
        # Value order: multiplicity, peak current (kA), cloud indicator
        # (1 = cloud, 0 = ground), error-ellipse major axis (km).
        _multiplicity, peak_current, cloud_indicator, error_km = value[:4]
        when = dt.datetime.fromtimestamp(int(epoch), dt.timezone.utc)
        rows.append(
            {
                "time_utc": when.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "lat": lat,
                "lon": lon,
                "kind": "cloud" if float(cloud_indicator) else "ground",
                "peak_current_ka": peak_current,
                "error_km": error_km,
            }
        )
    return rows


def main(argv):
    if len(argv) != 4:
        raise SystemExit(__doc__)
    start = dt.datetime.fromisoformat(argv[1]).replace(tzinfo=dt.timezone.utc)
    end = dt.datetime.fromisoformat(argv[2]).replace(tzinfo=dt.timezone.utc)
    if end <= start:
        raise SystemExit("end date must be after start date")

    windows = []
    cursor = start
    while cursor < end:
        nxt = min(cursor + WINDOW, end)
        windows.append((cursor, nxt))
        cursor = nxt

    total = 0
    fields = ["time_utc", "lat", "lon", "kind", "peak_current_ka", "error_km"]
    with open(argv[3], "w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        with ThreadPoolExecutor(max_workers=4) as pool:
            for rows in pool.map(fetch_window, windows):
                writer.writerows(rows)
                total += len(rows)
    print(f"strokes {total}")


if __name__ == "__main__":
    main(sys.argv)
