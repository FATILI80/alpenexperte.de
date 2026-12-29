import json,urllib.request,urllib.parse,time
def get(ep,q): return urllib.request.urlopen(urllib.request.Request(ep,data=urllib.parse.urlencode({'data':q}).encode(),headers={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}),timeout=150).read()
q='[out:json][timeout:120];(node["natural"~"peak|ridge|saddle|cliff|hill"](47.705,11.745,47.755,11.80);node["place"~"locality|hamlet|isolated_dwelling"]["name"](47.715,11.755,47.74,11.785);node["tourism"~"alpine_hut|viewpoint"]["name"](47.715,11.755,47.74,11.785);nwr["amenity"="restaurant"]["name"~"Neureuth"](47.70,11.74,47.75,11.80););out tags center;'
for n in range(6):
    ep=('https://overpass-api.de/api/interpreter','https://overpass.private.coffee/api/interpreter','https://overpass.kumi.systems/api/interpreter')[n%3]
    try:
        for e in json.loads(get(ep,q))['elements']: c=e.get('center',e); print('LIVE N',e['tags'].get('name'),e['tags'].get('ele'),[e['tags'].get(k) for k in('natural','place','tourism','amenity') if k in e['tags']],round(c['lat'],4),round(c['lon'],4))
        break
    except Exception as ex: print('LIVE',ep,repr(ex)[:80]); time.sleep(20)
