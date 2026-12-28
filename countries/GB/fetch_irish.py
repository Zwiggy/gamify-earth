"""Download Met Éireann's daily ATDnet exports, start inclusive/end exclusive.

Data: Met Éireann / UK Met Office, UK Open Government Licence v3.0.
Archive timestamps are Irish civil time (verified against the public map JSON);
output is UTC at minute precision. Date arguments refer to local calendar days.
Kind is unknown. Ambiguous clock-change times are rejected rather than guessed.
Use MET_IE_CACHE to keep successful daily exports outside the repository.
The Irish archive may not cover all the UK; do not treat absent areas as zero.
"""
import csv
import datetime as dt
import io
import os
from pathlib import Path
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from zoneinfo import ZoneInfo

BASE = 'https://www.met.ie/climate/what-we-measure/lightning/export/'
HEADER = ['time_utc', 'lat', 'lon', 'kind', 'peak_current_ka', 'error_km']
LOCAL = ZoneInfo('Europe/Dublin')
FIELDS = ['Date', 'Time', 'Latitude', 'Longitude']


def parse_day(raw, day):
    reader = csv.DictReader(io.StringIO(raw.decode('utf-8-sig')))
    if reader.fieldnames != FIELDS:
        raise ValueError(f'{day}: unexpected CSV schema {reader.fieldnames}')
    rows = set()
    total = 0
    for r in reader:
        timestamp = dt.datetime.strptime(r['Date'] + ' ' + r['Time'], '%d-%m-%Y %H:%M:%S')
        if timestamp.date() != day:
            raise ValueError(f'{day}: mismatched date {timestamp}')
        lat, lon = float(r['Latitude']), float(r['Longitude'])
        if not (-90 <= lat <= 90 and -180 <= lon <= 180):
            raise ValueError(f'{day}: invalid coordinates')
        first = timestamp.replace(tzinfo=LOCAL, fold=0)
        second = timestamp.replace(tzinfo=LOCAL, fold=1)
        if first.utcoffset() != second.utcoffset():
            raise ValueError(f'{day}: ambiguous/nonexistent local time {timestamp}')
        utc = first.astimezone(dt.timezone.utc)
        rows.add((utc.strftime('%Y-%m-%dT%H:%M:%SZ'), lat, lon, 'unknown', '', ''))
        total += 1
    return sorted(rows), total


def get_day(day):
    cache = Path(os.environ.get('MET_IE_CACHE', 'work/met-ie-cache'))
    cache.mkdir(parents=True, exist_ok=True)
    path = cache / f'{day}.csv'
    if path.exists():
        raw = path.read_bytes()
        rows, total = parse_day(raw, day)
    else:
        for attempt in range(4):
            try:
                req = Request(BASE + day.strftime('%d-%m-%Y'), headers={'User-Agent': 'gamify-earth-research/1.0'})
                with urlopen(req, timeout=60) as response:
                    raw = response.read()
                rows, total = parse_day(raw, day)
                path.write_bytes(raw)
                time.sleep(0.5)
                break
            except HTTPError as e:
                if e.code in (401, 403, 404):
                    raise
                if attempt == 3:
                    raise
                time.sleep(10 * (attempt + 1))
            except (OSError, ValueError):
                if attempt == 3:
                    raise
                time.sleep(10 * (attempt + 1))
    print(f'{day}: {total} exported rows, {len(rows)} distinct time/location tuples', file=sys.stderr, flush=True)
    return rows


def main():
    if len(sys.argv) != 4:
        raise SystemExit('usage: python3 fetch.py START END strokes.csv')
    start, end = map(dt.date.fromisoformat, sys.argv[1:3])
    if end <= start:
        raise SystemExit('END must follow START')
    days = [start + dt.timedelta(days=i) for i in range((end-start).days)]
    out = Path(sys.argv[3])
    tmp = out.with_suffix(out.suffix + '.partial')
    with tmp.open('w', newline='') as stream, ThreadPoolExecutor(max_workers=3) as pool:
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerow(HEADER)
        for rows in pool.map(get_day, days):
            writer.writerows(rows)
    tmp.replace(out)


if __name__ == '__main__':
    main()
