import json, urllib.request, os
UA = {'User-Agent': 'alpenexperte.de (Kontakt: siehe Impressum)'}
pkt = {'Obere Firstalm': (11.8544, 47.6705), 'Rotwand': (11.9283, 47.6497), 'Brecherspitz': (11.8667, 47.6800), 'Wendelstein': (12.0121, 47.7034), 'Wallberg': (11.7959, 47.6563), 'Benediktenwand': (11.4660, 47.6530)}
def inpoly(x, y, ring):
    c = False; j = len(ring)-1
    for i in range(len(ring)):
        xi, yi = ring[i][:2]; xj, yj = ring[j][:2]
        if ((yi > y) != (yj > y)) and (x < (xj-xi)*(y-yi)/(yj-yi+1e-15)+xi): c = not c
        j = i
    return c
gj = None
for u in ['https://raw.githubusercontent.com/eaws/eaws-regions/main/public/micro-regions/DE-BY_micro-regions.geojson.json',
          'https://regions.avalanches.org/micro-regions/DE-BY_micro-regions.geojson.json',
          'https://raw.githubusercontent.com/eaws/eaws-regions/master/public/micro-regions/DE-BY_micro-regions.geojson.json']:
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as r: gj = json.loads(r.read()); print('von', u); break
    except Exception as e: print('fehlgeschlagen', u, e)
res = {}
for ft in gj['features']:
    p = ft['properties']
    if p.get('end_date'): continue
    geo = ft['geometry']; polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
    for name, (x, y) in pkt.items():
        if any(inpoly(x, y, q[0]) for q in polys): res.setdefault(name, []).append(p)
os.makedirs('gelaende', exist_ok=True); json.dump(res, open('gelaende/lawinenregion.json', 'w'), ensure_ascii=False, indent=1); print(json.dumps(res, ensure_ascii=False))
