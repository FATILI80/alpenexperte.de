import requests,re,os,html,json,time,math
os.makedirs('daten',exist_ok=True); open('daten/x','w').write('x')
U={'User-Agent':'alpenexperte.de Datenpruefung/1.0 (+https://alpenexperte.de)'}
S=requests.Session(); S.headers.update({'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/143 Safari/537.36','Accept-Language':'de'})
def op(q,n):
    for e in ('https://overpass-api.de/api/interpreter','https://overpass.private.coffee/api/interpreter','https://overpass.kumi.systems/api/interpreter'):
        try:
            r=requests.post(e,data={'data':q},headers=U,timeout=100)
            if r.ok: open('daten/'+n+'.json','w').write(r.text); return r.json()
            print('LIVE OSM',n,r.status_code)
        except Exception as x: print('LIVE OSM !!',n,type(x).__name__)
        time.sleep(5)
j=op('[out:json][timeout:60];way["natural"="water"]["name"="Spitzingsee"];out tags geom;','see')
for e in (j or {}).get('elements',[]):
    g=e['geometry']; L=0
    for a,b in zip(g,g[1:]):
        x=math.radians(b['lon']-a['lon'])*math.cos(math.radians(a['lat'])); y=math.radians(b['lat']-a['lat']); L+=6371000*math.hypot(x,y)
    print('LIVE See Uferlinie',e['id'],round(L),'m · N',max(p['lat'] for p in g),'S',min(p['lat'] for p in g),'W',min(p['lon'] for p in g),'O',max(p['lon'] for p in g))
time.sleep(5)
j=op('[out:json][timeout:60];(nwr["name"~"^Lukas-?Alm|^Lukasalm|Huberspitz|^Kesselalm|^Kreuzbergalm|^Hirschberghaus|Altes Wallberghaus|^Kala",i](47.55,11.60,47.80,12.15););out tags center;','hoehen')
for e in (j or {}).get('elements',[]): print('LIVE  ',e['type'],e['id'],(e.get('center') or e).get('lat'),(e.get('center') or e).get('lon'),json.dumps({k:v for k,v in e.get('tags',{}).items() if k in ('name','ele','tourism','amenity','opening_hours','phone','contact:phone','website')},ensure_ascii=False))
def br(n,p,pr='hiking-mountain'):
    for v in range(4):
        try:
            r=requests.get('https://brouter.de/brouter',params={'lonlats':'|'.join('%.6f,%.6f'%(b,a) for a,b in p),'profile':pr,'alternativeidx':0,'format':'geojson'},headers=U,timeout=70)
            if r.ok and r.text.startswith('{'):
                f=r.json()['features'][0]; open('daten/br_'+n+'.json','w').write(r.text); P=f['properties']; hh=[c[2] for c in f['geometry']['coordinates'] if len(c)>2]; M=P.get('messages',[]); B={}
                if M:
                    k=M[0]; i=k.index('WayTags'); d=k.index('Distance')
                    for m in M[1:]:
                        t=dict(x.split('=',1) for x in m[i].split() if '=' in x); s=t.get('surface',t.get('tracktype','?'))+'/'+t.get('highway','?'); B[s]=B.get(s,0)+int(m[d])
                print('LIVE BR',n,round(int(P['track-length'])/1000,2),'km · filtered',P.get('filtered ascend'),'· max',max(hh),'min',min(hh),'·',dict(sorted(B.items(),key=lambda x:-x[1]))); return f
            print('LIVE BR !!',n,r.status_code,r.text[:100])
        except Exception as e: print('LIVE BR !!',n,type(e).__name__)
        time.sleep(8)
ki,tb,wu,al=(47.66189,11.88806),(47.66638,11.88854),(47.66092,11.88529),(47.65491,11.88682)
for n,no,we in (('a',(47.66880,11.88740),(47.66450,11.88360)),('b',(47.66850,11.88650),(47.66600,11.88450)),('c',(47.66800,11.88560),(47.66350,11.88330))):
    br('see_'+n,[ki,tb,no,we,wu,ki]); time.sleep(3)
br('see_al_b',[ki,tb,(47.66850,11.88650),(47.66600,11.88450),wu,al,ki]); time.sleep(3)
br('tb_ohne_uf',[tb,(47.67025,11.85404)]); time.sleep(3)
br('neureuth_strasse',[(47.72519,11.78897),(47.71590,11.77560)])
# Tirol: amtliches Radnetz – Route 342/325
for u in ('https://radrouting.tirol/','https://www.data.gv.at/suche/?searchterm=mountainbike+tirol','https://data-tiris.opendata.arcgis.com/search?q=mountainbike'):
    try: r=S.get(u,timeout=40); print('LIVE',r.status_code,len(r.text),u)
    except Exception as e: print('LIVE !!',u,type(e).__name__)
