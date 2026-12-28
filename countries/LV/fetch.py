"""FMI Nordic lightning observations in a box surrounding Latvia (UTC, end exclusive).

Usage: python3 fetch.py 2025-05-01 2025-10-01 strokes.csv
Optionally set FMI_CACHE to a local directory for successful XML responses.
No credentials. Data: FMI, CC BY 4.0. Country clipping is done by make_grid.py.
"""
import csv
import datetime as dt
import math
import os
from pathlib import Path
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlencode
from urllib.request import urlopen
from urllib.error import HTTPError
import xml.etree.ElementTree as ET

BOX = '20.8,55.5,28.4,58.2'
HEADER = 'time_utc,lat,lon,kind,peak_current_ka,error_km'.split(',')
NS = {'wfs': 'http://www.opengis.net/wfs/2.0',
      'gmlcov': 'http://www.opengis.net/gmlcov/1.0',
      'gml': 'http://www.opengis.net/gml/3.2',
      'swe': 'http://www.opengis.net/swe/2.0'}
UTC = dt.timezone.utc


def stamp(t):
    return t.strftime('%Y-%m-%dT%H:%M:%SZ')


def number(s):
    try:
        return s if math.isfinite(float(s)) else ''
    except ValueError:
        return ''


def parse(raw):
    root = ET.fromstring(raw)
    if root.tag != '{http://www.opengis.net/wfs/2.0}FeatureCollection':
        raise ValueError('Unexpected WFS response: ' + root.tag)
    p = root.findall('.//gmlcov:positions', NS)
    v = root.findall('.//gml:doubleOrNilReasonTupleList', NS)
    if not p and not v and not root.findall('wfs:member', NS):
        return []
    if len(p) != 1 or len(v) != 1:
        raise ValueError('Unexpected WFS coverage structure')
    fields = [f.attrib['name'] for f in root.findall('.//swe:field', NS)]
    if fields != ['multiplicity', 'peak_current', 'cloud_indicator', 'ellipse_major']:
        raise ValueError('Unexpected WFS fields: ' + repr(fields))
    pos = (p[0].text or '').split()
    vals = (v[0].text or '').split()
    if len(pos) % 3 or len(vals) % 4 or len(pos)//3 != len(vals)//4:
        raise ValueError('Mismatched positions/values')
    rows = []
    for i in range(len(pos)//3):
        la, lo, t = pos[3*i:3*i+3]
        _, current, cloud, error = vals[4*i:4*i+4]
        kind = {'0': 'ground', '1': 'cloud'}.get(cloud, 'unknown')
        if not (55.5 <= float(la) <= 58.2 and 20.8 <= float(lo) <= 28.4):
            raise ValueError('Position outside requested box')
        rows.append((stamp(dt.datetime.fromtimestamp(int(t), UTC)), la, lo,
                     kind, number(current), number(error)))
    return rows


def get(window):
    a, b = window
    key = a.strftime('%Y%m%dT%H%M%S') + '_' + b.strftime('%Y%m%dT%H%M%S')
    cache = os.environ.get('FMI_CACHE')
    path = Path(cache)/('lv_' + key + '.xml') if cache else None
    if path and path.exists():
        return parse(path.read_bytes())
    u = 'https://opendata.fmi.fi/wfs?' + urlencode({
        'service': 'WFS', 'version': '2.0.0', 'request': 'getFeature',
        'storedquery_id': 'fmi::observations::lightning::multipointcoverage',
        'starttime': stamp(a), 'endtime': stamp(b-dt.timedelta(seconds=1)),
        'bbox': BOX})
    for k in range(4):
        try:
            with urlopen(u, timeout=90) as resp:
                raw = resp.read()
            rows = parse(raw)
            if path:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(raw)
            return rows
        except (OSError, ET.ParseError, ValueError) as exc:
            if isinstance(exc, HTTPError) and exc.code not in (429, 500, 502, 503, 504):
                raise
            if k == 3:
                raise
            time.sleep(15*(k+1))


def main():
    a, end = (dt.datetime.fromisoformat(x).replace(tzinfo=UTC) for x in sys.argv[1:3])
    if a >= end:
        raise ValueError('End must follow start')
    windows = []
    while a < end:
        b = min(a + dt.timedelta(days=5), end)
        windows.append((a,b))
        a = b
    output = Path(sys.argv[3])
    temp = output.with_suffix(output.suffix + '.partial')
    count = 0
    with ThreadPoolExecutor(4) as pool, temp.open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(HEADER)
        for (a,b), rows in zip(windows, pool.map(get, windows)):
            for row in rows:
                if not stamp(a) <= row[0] < stamp(b):
                    raise ValueError('Timestamp outside window')
            writer.writerows(rows)
            count += len(rows)
            print(a.date(), len(rows), flush=True)
    temp.replace(output)
    print('strokes', count)


if __name__ == '__main__':
    main()
