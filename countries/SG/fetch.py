"""Singapore: National Environment Agency (NEA), Lightning Observation, from data.gov.sg. Open, no key.
usage: python3 fetch.py 2026-01-01 2027-01-01 strokes.csv      (UTC dates, end not included; data starts on 2025-01-31)
The API gives 50 minutes per request, so a day takes 29 requests and a year about 10,600. Without a key the limit is
6 requests in 10 seconds; this script sends one every 2 seconds, one at a time, and waits after HTTP 429. A year takes about 6 hours.
Each finished day is kept in the folder sg-days beside the output (or in $SG_DAYS), so nothing is downloaded twice
and a stopped run can be started again. A free key from data.gov.sg, if you have one, is read from $DATA_GOV_SG_KEY.
The API marks events G (cloud to ground) or C (cloud to cloud). It gives no peak current and no position error."""
import datetime as D, json, os, sys, time, urllib.error, urllib.request
U = 'https://api-open.data.gov.sg/v2/real-time/api/weather?api=lightning&date='
SGT = D.timezone(D.timedelta(hours=8))
KEY = os.environ.get('DATA_GOV_SG_KEY')
GAP = 1.0 if KEY else 2.0   # seconds between requests
# The server refuses Python's default client name (HTTP 403, error 1010), so the script says plainly what it is.
AGENT = 'gamify-earth-lightning/1.0 (+https://github.com/esaruoho/gamify-earth)'
last = [0.0]


def ask(when):
    """The 25 two-minute slots ending at this Singapore time."""
    req = urllib.request.Request(U + when, headers={'User-Agent': AGENT, **({'x-api-key': KEY} if KEY else {})})
    for k in range(8):
        time.sleep(max(0, last[0] + GAP - time.time())); last[0] = time.time()
        try:
            j = json.load(urllib.request.urlopen(req, timeout=60))
            if j.get('code') == 0:
                return j['data']['records']
            if j.get('code') == 17:   # "Data not found"
                return []
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504):
                raise
        except (OSError, ValueError):
            pass
        time.sleep(15 * (k + 1))
    raise SystemExit('gave up on ' + when)


def day(d, folder):
    """One Singapore calendar day: {'slots': how many two-minute slots the API returned, 'events': [[time, lat, lon, type], ...]}."""
    p = f'{folder}/{d}.json'
    if os.path.exists(p):
        return json.load(open(p))
    slots = {}
    for k in range(29):
        m = min(48 + 50 * k, 1438)
        for r in ask(f'{d}T{m // 60:02}:{m % 60:02}:00'):
            if r['datetime'][:10] == str(d):
                slots[r['datetime']] = r['item']['readings']
    ev = sorted({(x['datetime'], x['location']['latitude'], x['location']['longitude'], x['type']) for v in slots.values() for x in v})
    out = {'slots': len(slots), 'events': ev}
    if d < D.datetime.now(SGT).date():   # never keep a day that is still going on
        json.dump(out, open(p + '.part', 'w'), separators=(',', ':')); os.replace(p + '.part', p)
    return out


if __name__ == '__main__':
    a, end = (D.datetime.fromisoformat(x).replace(tzinfo=D.timezone.utc) for x in sys.argv[1:3])
    folder = os.environ.get('SG_DAYS') or os.path.join(os.path.dirname(os.path.abspath(sys.argv[3])), 'sg-days')
    os.makedirs(folder, exist_ok=True)
    d, stop, n, short = a.astimezone(SGT).date(), (end - D.timedelta(seconds=1)).astimezone(SGT).date(), 0, 0
    with open(sys.argv[3], 'w') as o:
        o.write('time_utc,lat,lon,kind,peak_current_ka,error_km\n')
        while d <= stop:
            r = day(d, folder)
            short += r['slots'] < 720
            for t, la, lo, ty in r['events']:
                u = D.datetime.fromisoformat(t).astimezone(D.timezone.utc)
                if a <= u < end:
                    o.write(f"{u:%Y-%m-%dT%H:%M:%SZ},{la},{lo},{ {'G': 'ground', 'C': 'cloud'}.get(ty, 'unknown')},,\n"); n += 1
            d += D.timedelta(days=1)
    print('strokes', n, '| days with fewer than 720 two-minute slots:', short)
