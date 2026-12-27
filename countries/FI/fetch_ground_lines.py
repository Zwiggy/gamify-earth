"""Finland's fault lines, 1:200,000, Geological Survey of Finland (GTK), open licence compatible with CC BY 4.0. Writes ground-lines.json."""
import json, os, urllib.parse, urllib.request
U = 'https://gtkdata.gtk.fi/arcgis/rest/services/Rajapinnat/GTK_Kalliopera_WFS/MapServer/64/query?'
lines, off = [], 0
while True:
    q = dict(where='1=1', outFields='', returnGeometry='true', outSR=4326, geometryPrecision=3, maxAllowableOffset=.004,
             resultOffset=off, resultRecordCount=5000, f='json')
    r = json.load(urllib.request.urlopen(U + urllib.parse.urlencode(q), timeout=60))
    fs = r['features']
    lines += [[c[:2] for c in p] for f in fs for p in f.get('geometry', {}).get('paths', [])]
    off += len(fs)
    if not fs or not r.get('exceededTransferLimit'):
        break
json.dump(dict(title='Fault lines in the bedrock', attribution='Geological Survey of Finland (GTK), CC BY 4.0', url='https://www.gtk.fi/en/open-licence/', lines=lines),
          open(os.path.dirname(os.path.abspath(__file__)) + '/ground-lines.json', 'w'), separators=(',', ':'), ensure_ascii=False)
print('lines', len(lines))
