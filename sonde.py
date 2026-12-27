import requests,re,os,html,json,math
os.makedirs('daten',exist_ok=True); open('daten/x','w').write('x')
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129 Safari/537.36','Accept-Language':'de-DE,de;q=0.9'}
EU={'User-Agent':'alpenexperte.de Datenpruefung/1.0 (+https://alpenexperte.de)'}
# 1) amtliches Höhenmodell DGM1 (Bayerische Vermessungsverwaltung, offene Daten)
import numpy as np, rasterio
from pyproj import Transformer
T=Transformer.from_crs(4326,25832,always_xy=True)
P={'Obere Firstalm (Haus)':(47.67008,11.85401),'Untere Firstalm (Haus)':(47.66775,11.85057),'Brecherspitz Hauptgipfel':(47.67644,11.87105),'Brecherspitz Westgipfel':(47.67516,11.86456),'Taubenstein':(47.65848,11.92111),'Rotwand':(47.65021,11.93442),'Rotwandhaus':(47.64615,11.93514),'Taubensteinhaus':(47.66078,11.92553),'Miesingsattel':(47.65358,11.93524),'Auerspitz':(47.64376,11.94528),'Bodenschneid':(47.67175,11.8381),'Bodenschneidhaus':(47.6777,11.83905),'Ankelalm':(47.68384,11.86895),'Parkplatz Kurvenlift':(47.66634,11.8764),'Spitzingsattel':(47.67263,11.8867),'Schliersbergalm':(47.74091,11.87377),'Gindelalm 2':(47.72623,11.8025),'Kreuzbergalm':(47.71611,11.80684),'Siebenhütten':(47.61104,11.74406),'Tegernseer Hütte':(47.63273,11.67834),'Taubensteinsattel Karte':(47.65844,11.92187)}
C={}
def kachel(e,n):
    k=(int(e//1000),int(n//1000))
    if k not in C:
        ok=None
        for u in (f'https://download1.bayernwolke.de/a/dgm/dgm1/{k[0]}_{k[1]}.tif',f'https://download1.bayernwolke.de/a/dgm/dgm1/32{k[0]}_{k[1]}.tif'):
            r=requests.get(u,headers=EU,timeout=90)
            if r.status_code==200 and len(r.content)>10000: open(f'k_{k[0]}_{k[1]}.tif','wb').write(r.content); ok=f'k_{k[0]}_{k[1]}.tif'; break
            print('LIVE Kachel',r.status_code,u)
        C[k]=rasterio.open(ok) if ok else None
    return C[k]
for n,(la,lo) in P.items():
    try:
        e,nn=T.transform(lo,la); d=kachel(e,nn)
        if not d: print('LIVE DGM',n,'keine Kachel'); continue
        a=d.read(1); i,j=d.index(e,nn); r=40; f=a[max(0,i-r):i+r+1,max(0,j-r):j+r+1]; f=np.where(f<0,np.nan,f)
        print('LIVE DGM',n,'Punkt',round(float(a[i,j]),1),'| höchster in 40 m',round(float(np.nanmax(f)),1),'| tiefster',round(float(np.nanmin(f)),1))
    except Exception as x: print('LIVE DGM !!',n,type(x).__name__,str(x)[:90])
# 2) Strecken mit BRouter
def br(n,pkt,profil='hiking-mountain'):
    l='|'.join(f'{b},{a}' for a,b in pkt)
    for fmt in ('geojson','csv'):
        try:
            r=requests.get('https://brouter.de/brouter',params={'lonlats':l,'profile':profil,'alternativeidx':0,'format':fmt},headers=EU,timeout=90)
            open(f'daten/br_{n}.{fmt}','w').write(r.text)
            if fmt=='geojson': p=r.json()['features'][0]['properties']; print('LIVE BR',n,p['track-length'],'m',p['filtered ascend'],'Hm, plain',p['plain-ascend'])
        except Exception as x: print('LIVE BR !!',n,fmt,type(x).__name__,r.text[:120])
K=(47.6632,11.8865)
br('kirche_rotwandhaus',[K,(47.64615,11.93514)]); br('kirche_rotwandhaus_rad',[K,(47.64615,11.93514)],'trekking'); br('kirche_rotwand',[K,(47.64615,11.93514),(47.65021,11.93442)])
br('schliersee_bf_schliersbergalm',[(47.7363,11.8598),(47.74091,11.87377)]); br('schliersee_bf_schliersbergalm_rad',[(47.7363,11.8598),(47.74091,11.87377)],'trekking')
br('kurvenlift_untere_obere',[(47.66634,11.8764),(47.66775,11.85057),(47.67008,11.85401)])
br('neuhaus_bodenschneidhaus',[(47.7004,11.8656),(47.6777,11.83905)]); br('neuhaus_ankelalm',[(47.7004,11.8656),(47.68384,11.86895)]); br('obere_brecherspitz_ankelalm',[(47.67008,11.85401),(47.67644,11.87105),(47.68384,11.86895)])
q='[out:json];(node["railway"~"station|halt"]["name"~"Schliersee|Fischhausen"](47.68,11.83,47.75,11.90);way["name"~"Schliersbergweg|Schliersberg"](47.72,11.85,47.76,11.90);nwr["amenity"="place_of_worship"](47.655,11.875,47.67,11.90);way["piste:type"="skitour"](47.62,11.80,47.71,11.98);relation["route"="piste"](47.62,11.80,47.71,11.98););out center tags;'
r=requests.post('https://overpass-api.de/api/interpreter',data={'data':q},headers=EU,timeout=120); open('daten/osm2.json','w').write(r.text); print('LIVE overpass',r.status_code)
for e in r.json().get('elements',[]):
    c=e.get('center',e); print('LIVE OSM',e['type'],e['id'],round(c.get('lat',0),5),round(c.get('lon',0),5),{k:v for k,v in e['tags'].items() if k in('name','railway','piste:type','piste:difficulty','surface','incline','highway','route','smoothness','tracktype','amenity')})
# 3) schliersee.de: Kinderwagen, Rundweg, Ankelalm
S=requests.Session(); ges=set(); W=['https://www.schliersee.de/','https://www.schliersee.de/sommer/','https://www.schliersee.de/sommer/schliersee-erleben/','https://www.schliersee.de/sommer/aktiv/','https://www.schliersee.de/winter/']
i=0
while W and i<70:
    u=W.pop(0)
    if u in ges: continue
    ges.add(u); i+=1
    try:
        r=S.get(u,headers=UA,timeout=25); t=r.text
        if r.status_code!=200: continue
        x=re.sub(r'<(script|style|noscript).*?</\1>',' ',t,flags=re.S); x=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x)))
        for m in re.finditer(r'Kinderwagen|Ankelalm|Ankel-Alm|Spitzingsee-Rund\w*|Rundweg um den Spitzing',x): print('LIVE SCH',u,'…',x[max(0,m.start()-160):m.end()+200])
        for l in re.findall(r'href="([^"#]+)"',t):
            l=requests.compat.urljoin(u,html.unescape(l))
            if l.startswith('https://www.schliersee.de/') and re.search(r'wander|famil|kinder|alm|huett|berg|erleb|aktiv|spitzing|rodel|winter',l.lower()) and not re.search(r'\.(jpg|png|pdf|css|js|webp|svg)',l.lower()) and l not in ges: W.append(l)
    except Exception as x: print('LIVE SCH !!',u,type(x).__name__)
print('LIVE SCH Seiten',i)
