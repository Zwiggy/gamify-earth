"""Download Met Eireann's daily ATDnet lightning exports for Ireland.

usage: python3 fetch.py 2018-01-01 2026-01-01 strokes.csv
(start inclusive, end exclusive; dates are Irish local calendar days)

Data: Met Eireann / UK Met Office ATDnet, public sector information licensed
under the UK Open Government Licence v3.0, as stated on
https://www.met.ie/climate/what-we-measure/lightning . The public date list
(https://www.met.ie/api/lightning/dates?extended=1) advertises daily exports
from 21 October 2017; each day is one CSV at
https://www.met.ie/climate/what-we-measure/lightning/export/DD-MM-YYYY with
columns Date,Time,Latitude,Longitude. The export footprint is about
51-56 N, 11-5 W, which covers Ireland whole and also Northern Ireland and
parts of western Scotland and Wales; strokes outside Ireland are kept in the
output and the grid step keeps only cells whose centre is inside Ireland.

The CSV clock is Irish civil time (Europe/Dublin), verified against the
public map JSON in countries/GB/second-map; output is UTC at minute
precision. On the October clock-change day the repeated 01:00-01:59 hour is
read as its first pass (Irish Standard Time, UTC+1); the spring-forward hour
does not exist locally and any such timestamp would be dropped and counted
on stderr. Exact duplicate rows are collapsed: the export repeats each
distinct minute/location tuple many times (see quality.md), so one output
row is one distinct tuple. That may also collapse real strokes that share a
minute and a rounded position; the export has no stroke id, peak current,
cloud/ground class or per-stroke error, so kind is unknown and the last two
columns are empty. ATDnet is optimised for cloud-to-ground strokes.

Use MET_IE_CACHE to keep the unchanged daily exports outside the repository.
At most four requests run at once, as AGENTS.md asks.
"""
import csv
import datetime as dt
import io
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import sys
import time
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

BASE = 'https://www.met.ie/climate/what-we-measure/lightning/export/'
HEADER = ['time_utc', 'lat', 'lon', 'kind', 'peak_current_ka', 'error_km']
LOCAL = ZoneInfo('Europe/Dublin')
FIELDS = ['Date', 'Time', 'Latitude', 'Longitude']


def parse_day(raw, day):
    """One daily export -> (sorted distinct output rows, exported rows, dropped)."""
    reader = csv.DictReader(io.StringIO(raw.decode('utf-8-sig')))
    if reader.fieldnames != FIELDS:
        raise ValueError(f'{day}: unexpected CSV schema {reader.fieldnames}')
    rows = set()
    total = dropped = 0
    for r in reader:
        timestamp = dt.datetime.strptime(r['Date'] + ' ' + r['Time'], '%d-%m-%Y %H:%M:%S')
        if timestamp.date() not in (day, day + dt.timedelta(days=1)):
            raise ValueError(f'{day}: mismatched date {timestamp}')
        # Some exports spill a few tuples into the first minutes of the next
        # local day (58 of the 2,922 days of 2018-2025); they are kept, and
        # they do not reappear in the next day's export.
        lat, lon = float(r['Latitude']), float(r['Longitude'])
        if not (-90 <= lat <= 90 and -180 <= lon <= 180):
            raise ValueError(f'{day}: invalid coordinates')
        first = timestamp.replace(tzinfo=LOCAL, fold=0)
        second = timestamp.replace(tzinfo=LOCAL, fold=1)
        if first.utcoffset() != second.utcoffset():
            # Repeated or skipped local hour. Round-tripping tells them apart:
            # a skipped time does not come back as itself.
            back = first.astimezone(dt.timezone.utc).astimezone(LOCAL).replace(tzinfo=None)
            if back != timestamp:
                dropped += 1
                total += 1
                continue
        utc = first.astimezone(dt.timezone.utc)
        rows.add((utc.strftime('%Y-%m-%dT%H:%M:%SZ'), lat, lon, 'unknown', '', ''))
        total += 1
    return sorted(rows), total, dropped


def get_day(day):
    cache = Path(os.environ.get('MET_IE_CACHE', 'work/met-ie-cache'))
    cache.mkdir(parents=True, exist_ok=True)
    path = cache / f'{day}.csv'
    if path.exists():
        raw = path.read_bytes()
        rows, total, dropped = parse_day(raw, day)
    else:
        for attempt in range(4):
            try:
                req = Request(BASE + day.strftime('%d-%m-%Y'),
                              headers={'User-Agent': 'gamify-earth-research/1.0'})
                with urlopen(req, timeout=60) as response:
                    raw = response.read()
                rows, total, dropped = parse_day(raw, day)
                path.write_bytes(raw)
                break
            except HTTPError as e:
                if e.code in (401, 403, 404) or attempt == 3:
                    raise
                time.sleep(10 * (attempt + 1))
            except (OSError, ValueError):
                if attempt == 3:
                    raise
                time.sleep(10 * (attempt + 1))
    print(f'{day}: {total} exported rows, {len(rows)} distinct time/location tuples'
          + (f', {dropped} skipped-hour rows dropped' if dropped else ''),
          file=sys.stderr, flush=True)
    return rows


def main():
    if len(sys.argv) != 4:
        raise SystemExit('usage: python3 fetch.py START END strokes.csv')
    start, end = map(dt.date.fromisoformat, sys.argv[1:3])
    if end <= start:
        raise SystemExit('END must follow START')
    days = [start + dt.timedelta(days=i) for i in range((end - start).days)]
    out = Path(sys.argv[3])
    tmp = out.with_suffix(out.suffix + '.partial')
    with tmp.open('w', newline='') as stream, ThreadPoolExecutor(max_workers=4) as pool:
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerow(HEADER)
        for rows in pool.map(get_day, days):
            writer.writerows(rows)
    tmp.replace(out)


if __name__ == '__main__':
    main()
