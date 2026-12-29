"""NEA/MSS Singapore lightning observations (Singapore ODL v1.0).
Usage: python3 fetch.py 2025-04-01 2025-06-01 strokes.csv
Dates are SGT calendar dates, end exclusive. Output times are UTC.
Cache raw API pages (SG_CACHE); keep cache/raw CSV outside git.
Use --sample-days for a few evenly spaced full days, NOT a season.
Public rate limit: 6 calls/10 seconds; at most 4 outstanding.
"""
import collections
import concurrent.futures
import csv
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import sys
import threading
import time
from urllib.parse import urlencode
from urllib.error import HTTPError
from urllib.request import urlopen, Request

BASE = 'https://api-open.data.gov.sg/v2/real-time/api/weather'
CACHE = Path(os.environ.get('SG_CACHE', 'work/sg-cache'))
HEADER = 'time_utc,lat,lon,kind,peak_current_ka,error_km'.split(',')
SGT = dt.timezone(dt.timedelta(hours=8))
LOCK = threading.Lock()
CALLS = collections.deque()
PAUSE_UNTIL = 0.0


def throttle():
    with LOCK:
        while True:
            now = time.monotonic()
            while CALLS and now - CALLS[0] >= 10.5:
                CALLS.popleft()
            wait = max(PAUSE_UNTIL - now, 10.5 - (now-CALLS[0]) if len(CALLS) >= 6 else 0)
            if wait <= 0:
                CALLS.append(now)
                return
            time.sleep(wait)


def get(url):
    global PAUSE_UNTIL
    CACHE.mkdir(parents=True, exist_ok=True)
    p = CACHE / (hashlib.sha256(url.encode()).hexdigest() + '.json')
    if p.exists():
        return json.loads(p.read_bytes())['data']
    for attempt in range(3):
        throttle()
        try:
            with urlopen(Request(url, headers={'User-Agent':'gamify-earth-research/1.0'}), timeout=90) as f:
                raw = f.read()
            obj = json.loads(raw)
            if obj.get('code') != 0 or not isinstance(obj.get('data'),dict):
                raise ValueError('API returned an error')
            if not isinstance(obj['data'].get('records'),list):
                raise ValueError('Invalid records')
            p.write_bytes(raw)
            return obj['data']
        except HTTPError as exc:
            if exc.code in (400,401,403,404) or attempt == 2:
                raise
            with LOCK:
                PAUSE_UNTIL = max(PAUSE_UNTIL,time.monotonic()+max(15*(attempt+1),int(exc.headers.get('Retry-After','0')) if exc.headers.get('Retry-After','').isdigit() else 0))
        except (OSError,ValueError):
            if attempt == 2:
                raise
            with LOCK:
                PAUSE_UNTIL=max(PAUSE_UNTIL,time.monotonic()+15*(attempt+1))


def day_records(day):
    token = None
    tokens = set()
    batch = {}
    events = set()
    pages = 0
    duplicate_events = 0
    raw_events = 0
    for _ in range(1000):
        args = {'api':'lightning','date':day.isoformat()}
        if token is not None:
            args['paginationToken'] = token
        res = get(BASE+'?'+urlencode(args))
        pages += 1
        for rec in res['records']:
            when = dt.datetime.fromisoformat(rec['datetime'])
            if when.astimezone(SGT).date() != day:
                raise ValueError('batch outside requested date')
            key = when.isoformat()
            items = rec['item']['readings']
            if key in batch and batch[key] != items:
                raise ValueError('conflicting duplicate batch')
            if key in batch:
                continue
            batch[key] = items
            for r in items:
                instant = dt.datetime.fromisoformat(r['datetime']).astimezone(dt.timezone.utc)
                lat,lon = float(r['location']['latitude']),float(r['location']['longitude'])
                kind = {'G':'ground','C':'cloud'}.get(r['type'],'unknown')
                if not (-90 <= lat <= 90 and -180 <= lon <= 180):
                    raise ValueError('invalid coordinate')
                raw_events += 1
                event = (instant,lat,lon,kind)
                if event in events:
                    duplicate_events += 1
                events.add(event)
        token = res.get('paginationToken')
        if not token:
            break
        if token in tokens:
            raise ValueError('pagination token repeated')
        tokens.add(token)
    else:
        raise RuntimeError('pagination limit reached')
    print(f'{day} pages={pages} batches={len(batch)} raw={raw_events} unique={len(events)} duplicate={duplicate_events}',file=sys.stderr,flush=True)
    return events


def main():
    if len(sys.argv) not in (4,5) or len(sys.argv)==5 and sys.argv[4]!='--sample-days':
        raise SystemExit(__doc__)
    start,end=map(dt.date.fromisoformat,sys.argv[1:3])
    n=(end-start).days
    if n<1:
        raise SystemExit('end must follow start')
    idx=range(n)
    if len(sys.argv)==5:
        idx=sorted({0,n//2,n-1})
    days=[start+dt.timedelta(days=i) for i in idx]
    events=set()
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        for rows in pool.map(day_records,days):
            events.update(rows)
    target=Path(sys.argv[3]); tmp=target.with_suffix(target.suffix+'.partial')
    with tmp.open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(HEADER)
        for t,la,lo,k in sorted(events):
            # Shared schema mandates whole-second timestamps; deduplicate
            # before dropping milliseconds so distinct strokes survive.
            w.writerow((t.strftime('%Y-%m-%dT%H:%M:%SZ'),la,lo,k,'',''))
    tmp.replace(target)


if __name__=='__main__':
    main()
