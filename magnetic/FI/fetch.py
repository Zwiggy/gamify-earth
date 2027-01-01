"""The Earth's magnetic field at Finland's open magnetometers, every ten minutes, from the Finnish Meteorological Institute's open data (CC BY 4.0, no key).
usage: python3 magnetic/FI/fetch.py FOLDER [FIRST_YEAR LAST_YEAR]
Standard library only, one request at a time, one day each. One file a month, FOLDER/YYYY-MM.csv.gz: lat,lon,time (UTC),x,y,z (nanotesla, minute means, as the institute gives them). Finished months are kept."""
import csv, datetime as dt, gzip, io, os, re, sys, time, urllib.request
B = 'https://opendata.fmi.fi/wfs?service=WFS&version=2.0.0&request=getFeature&storedquery_id=fmi::observations::magnetometer::simple&timestep=10&parameters=MAGNX_PT1M_AVG,MAGNY_PT1M_AVG,MAGNZ_PT1M_AVG'
ROW = re.compile(r'<gml:pos>\s*([\d.-]+)\s+([\d.-]+)\s*</gml:pos>[\s\S]*?<BsWfs:Time>([^<]*)</BsWfs:Time>\s*<BsWfs:ParameterName>MAGN([XYZ])_PT1M_AVG</BsWfs:ParameterName>\s*<BsWfs:ParameterValue>([^<]*)<')


def day(d):
    q = urllib.request.Request(f'{B}&starttime={d}T00:00:00Z&endtime={d}T23:59:00Z', headers={'Accept-Encoding': 'gzip'})
    for k in range(6):
        time.sleep(.4)
        try: t = urllib.request.urlopen(q, timeout=90).read(); break
        except OSError as e:
            err = e
            if getattr(e, 'code', 0) == 400: raise
            time.sleep(60 if getattr(e, 'code', 0) == 429 else 2 ** k)
    else: raise RuntimeError(f'{d}: {err}')
    t = (gzip.decompress(t) if t[:2] == b'\x1f\x8b' else t).decode(); R = {}
    for la, lo, w, c, v in ROW.findall(t):
        if v.strip() != 'NaN': R.setdefault((la, lo, w[:16]), {})[c] = float(v)
    return [(*k, *(v.get(c, '') for c in 'XYZ')) for k, v in sorted(R.items())]


if __name__ == '__main__':
    D = sys.argv[1]; now = dt.datetime.now(dt.timezone.utc).date(); a, b = map(int, sys.argv[2:4]) if len(sys.argv) > 3 else (2014, now.year); os.makedirs(D, exist_ok=True)
    for y in range(b, a - 1, -1):
        for m in range(12, 0, -1):
            f, d = f'{D}/{y}-{m:02}.csv.gz', dt.date(y, m, 1)
            if d > now or os.path.exists(f) and (y, m) != (now.year, now.month): continue
            R = []
            while d.month == m and d <= now: R += day(d); d += dt.timedelta(days=1)
            o = io.StringIO(); w = csv.writer(o, lineterminator='\n'); w.writerow('lat lon time x y z'.split()); w.writerows(R); open(f, 'wb').write(gzip.compress(o.getvalue().encode())); print(f'{y}-{m:02}', len(R), len({r[:2] for r in R}), flush=True)
