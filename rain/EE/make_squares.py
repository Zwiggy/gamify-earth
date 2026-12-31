"""Estonia's usual year of precipitation in squares of 0.1 degree of latitude
by 0.2 of longitude: squares.csv. Worked out between the stations, not
measured in the squares: each square centre inside the repo's Estonia outline
takes the stations' usual year (the twelve months of normals.csv added up),
weighted by one over distance squared.
usage: python3 rain/EE/make_squares.py [BORDERS.json]
BORDERS.json defaults to the repo's data/borders.json. Standard library only."""
import csv, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def inside(lon, lat, rings):
    hit = False
    for ring in rings:
        for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
            if (y1 > lat) != (y2 > lat) and lon < (x2 - x1) * (lat - y1) / (y2 - y1) + x1:
                hit = not hit
    return hit


if __name__ == '__main__':
    borders = json.load(open(sys.argv[1] if len(sys.argv) > 1
                             else HERE + '/../../../data/borders.json',
                             encoding='utf-8'))
    rings = borders['EE']['rings']
    year = {}
    for r in csv.DictReader(open(HERE + '/normals.csv', encoding='utf-8')):
        year[r['station']] = year.get(r['station'], 0.) + float(r['rain_mm'])
    st = [(float(r['lat']), float(r['lon']), year[r['id']])
          for r in csv.DictReader(open(HERE + '/stations.csv', encoding='utf-8'))
          if r['id'] in year]
    rows = []
    lat = 57.5
    while lat < 59.7:
        lon = 21.6
        while lon < 28.3:
            cy, cx = lat + .05, lon + .1
            if inside(cx, cy, rings):
                num = den = 0.
                for y, x, v in st:
                    d2 = ((y - cy) * 111.2) ** 2 + ((x - cx) * 111.2 *
                                                    math.cos(math.radians(cy))) ** 2
                    w = 1 / max(d2, 25)
                    num += w * v
                    den += w
                rows.append((round(lat, 1), round(lon, 1), round(num / den)))
            lon += .2
        lat += .1
    with open(HERE + '/squares.csv', 'w', newline='', encoding='utf-8') as o:
        w = csv.writer(o, lineterminator='\n')
        w.writerow(['lat_south', 'lon_west', 'year_mm'])
        w.writerows(rows)
    print(len(rows), 'squares, mm from', min(r[2] for r in rows),
          'to', max(r[2] for r in rows))
