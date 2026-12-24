import urllib.request,urllib.parse,json,time
UA={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}
def g(u,d=None):
    for i in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u,data=d,headers=UA),timeout=90).read().decode()
        except Exception as e: er=e; time.sleep(5)
    print('LIVE FEHLER',u[:80],er); return ''
q='[out:json][timeout:60];(nwr["name"~"Freudenreich|Firstalm|Kühzagl|Bodenschneid|Rainer|Rettenbeck|Grindel|Hainz|Krain|Raineralm|Bäcker|Sutten|Moni"](47.65,11.74,47.71,11.88););out center tags;'
r=g('https://overpass-api.de/api/interpreter',urllib.parse.urlencode({'data':q}).encode())
P={}
for e in json.loads(r or '{"elements":[]}')['elements']:
    t=e['tags']; la=e.get('lat') or e['center']['lat']; lo=e.get('lon') or e['center']['lon']
    if t.get('highway') and 'route' not in t: continue
    print('LIVE',t['name'],round(la,5),round(lo,5),t.get('tourism') or t.get('natural') or t.get('building') or t.get('place') or t.get('route') or t.get('amenity') or '')
    P.setdefault(t['name'],(la,lo))
fr=next((v for k,v in P.items() if 'Freudenreichalm' in k),None) or next((v for k,v in P.items() if 'Freudenreich' in k),None)
print('LIVE FR',fr)
A=(47.6701,11.854); Z=(47.6886,11.7705)
for name,via in (('ueber Freudenreich',[fr] if fr else []),('direkt',[])):
    pts='|'.join(f'{o},{a}' for a,o in [A,*via,Z])
    for prof in ('hiking-mountain',):
        for alt in (0,1):
            j=g(f'https://brouter.de/brouter?lonlats={urllib.parse.quote(pts)}&profile={prof}&alternativeidx={alt}&format=geojson')
            if not j.startswith('{'): print('LIVE',name,j[:200]); continue
            f=json.loads(j)['features'][0]; p=f['properties']; c=f['geometry']['coordinates']; print('LIVE ROUTE',name,alt,p['track-length'],p['filtered ascend'],'max',max(x[2] for x in c),'min',min(x[2] for x in c),len(c)); print('LIVEGEO|'+name+str(alt)+'|'+json.dumps(c)); time.sleep(2)
