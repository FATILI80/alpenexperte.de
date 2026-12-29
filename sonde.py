import json, math, os, time, urllib.request, urllib.parse
import numpy as np, rasterio
UA={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}; os.makedirs('daten',exist_ok=True); os.makedirs('/tmp/dem',exist_ok=True)
ORTE={'schliersee':[('vitalwelt','Kurpark und Vitalwelt',47.7331,11.8603),('strandbad','Parkstrandbad',47.7286,11.8669),('ostufer','Ostufer',47.7230,11.8708),('fischhausen','Fischhausen',47.7131,11.8692),('suedufer','Südufer',47.7112,11.8643),('westerberg','Westerberg',47.7199,11.8582)],
'tegernsee':[('seeglas','Gmund, Seeglas',47.7431,11.7364),('kaltenbrunn','Kaltenbrunn',47.7434,11.7262),('wiessee','Bad Wiessee, Seepromenade',47.7133,11.7271),('abwinkl','Bad Wiessee, Abwinkl',47.7050,11.7405),('ringsee','Ringsee, Weißachmündung',47.6964,11.7470),('ueberfahrt','Rottach-Egern, Überfahrt',47.6966,11.7590),('rottach','Rottach-Egern, Strandbad',47.6952,11.7681),('point','Tegernsee, Point',47.7018,11.7597),('rathaus','Tegernsee, Rathaus',47.7089,11.7529),('quirin','St. Quirin',47.7369,11.7500)]}
LATS,LONS=range(46,48),range(10,14); R,K=6371000.0,0.13; BAUM=20.0; AUGE=1.7; NY=NX=3600
def get(u,data=None,n=0):
    try:
        with urllib.request.urlopen(urllib.request.Request(u,data=data,headers=UA),timeout=300) as r: return r.read()
    except Exception as e:
        if n<2: time.sleep(15); return get(u,data,n+1)
        raise
mos=np.full((len(LATS)*NY,len(LONS)*NX),np.nan,dtype=np.float32)
for i,la in enumerate(sorted(LATS,reverse=True)):
    for j,lo in enumerate(LONS):
        nm=f'Copernicus_DSM_COG_10_N{la:02d}_00_E{lo:03d}_00_DEM'; fn=f'/tmp/dem/{nm}.tif'
        open(fn,'wb').write(get(f'https://copernicus-dem-30m.s3.amazonaws.com/{nm}/{nm}.tif'))
        with rasterio.open(fn) as ds: mos[i*NY:(i+1)*NY,j*NX:(j+1)*NX]=ds.read(1).astype(np.float32)
LATMAX,LONMIN=max(LATS)+1,min(LONS)
def hoehe(lat,lon):
    y=(LATMAX-lat)*NY-0.5; x=(lon-LONMIN)*NX-0.5
    y0=np.clip(np.floor(y).astype(int),0,mos.shape[0]-2); x0=np.clip(np.floor(x).astype(int),0,mos.shape[1]-2); fy=y-y0; fx=x-x0
    return mos[y0,x0]*(1-fx)*(1-fy)+mos[y0,x0+1]*fx*(1-fy)+mos[y0+1,x0]*(1-fx)*fy+mos[y0+1,x0+1]*fx*fy
def ziel(la0,lo0,az,d):
    p1,l1,t=math.radians(la0),math.radians(lo0),math.radians(az); dr=d/R
    p2=np.arcsin(np.sin(p1)*np.cos(dr)+np.cos(p1)*np.sin(dr)*np.cos(t)); l2=l1+np.arctan2(np.sin(t)*np.sin(dr)*np.cos(p1),np.cos(dr)-np.sin(p1)*np.sin(p2)); return np.degrees(p2),np.degrees(l2)
D=np.concatenate([np.arange(200,5000,15),np.arange(5000,30000,30),np.arange(30000,160000,60)]).astype(np.float64)
q='[out:json][timeout:180];node["natural"="peak"]["name"](46.2,10.05,47.95,13.95);out body;'; el=None
for ep in ('https://overpass-api.de/api/interpreter','https://overpass.kumi.systems/api/interpreter','https://overpass.private.coffee/api/interpreter'):
    try: el=json.loads(get(ep,data=urllib.parse.urlencode({'data':q}).encode()))['elements']; break
    except Exception as e: print('LIVE Overpass',ep,repr(e)[:80])
print('LIVE Gipfel',len(el or []))
aus={}
for see,L in ORTE.items():
    for (kid,name,la0,lo0) in L:
        h0=float(hoehe(np.array([la0]),np.array([lo0]))[0]); H0=h0+AUGE
        W=lambda h,d: np.degrees(np.arctan2(h-d*d/(2*R)*(1-K)-H0,d))
        AZ=np.arange(0,360,0.25); hor=np.zeros(len(AZ)); hd=np.zeros(len(AZ))
        for k,az in enumerate(AZ):
            la,lo=ziel(la0,lo0,az,D); ok=(la>46)&(la<48)&(lo>10)&(lo<14); w=W(hoehe(la[ok],lo[ok]),D[ok]); w=np.where(np.isnan(w),-90,w); m=int(np.argmax(w)); hor[k]=w[m]; hd[k]=D[ok][m]
        G=[]
        for e in el or []:
            t=e.get('tags',{}); la,lo=e['lat'],e['lon']; p1,p2=math.radians(la0),math.radians(la); dl=math.radians(lo-lo0)
            d=2*R*math.asin(math.sqrt(math.sin((p2-p1)/2)**2+math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2))
            if d<400 or d>90000: continue
            az=(math.degrees(math.atan2(math.sin(dl)*math.cos(p2),math.cos(p1)*math.sin(p2)-math.sin(p1)*math.cos(p2)*math.cos(dl)))+360)%360
            try: ele=float(str(t.get('ele','')).replace(',','.').split()[0])
            except Exception: ele=float(hoehe(np.array([la]),np.array([lo]))[0])
            w=float(W(np.array([ele]),np.array([d]))[0]); dd=D[D<d-200]
            if len(dd): a2,o2=ziel(la0,lo0,az,dd); vor=float(np.nanmax(W(hoehe(a2,o2)-BAUM,dd)))
            else: vor=-90
            if w>=vor-0.03: G.append(dict(n=t['name'],e=round(ele),az=round(az,2),w=round(w,2),d=round(d/1000,1),frei=round(w-vor,2),la=la,lo=lo,wiki=bool(t.get('wikipedia') or t.get('wikidata'))))
        aus[kid]=dict(see=see,name=name,lat=la0,lon=lo0,h=round(h0,1),horizont=[round(float(x),2) for x in hor],hd=[int(x) for x in hd],gipfel=sorted(G,key=lambda g:g['az']))
        print('LIVE',kid,round(h0,1),'Gipfel',len(G),'Horizont S',round(hor[720],1),'W',round(hor[1080],1),'O',round(hor[360],1))
json.dump(aus,open('daten/ufer_horizont.json','w'),ensure_ascii=False)
# Gegenprobe: PVGIS (JRC) mit eigenem Höhenmodell
for kid in ('vitalwelt','fischhausen','rathaus','wiessee','rottach'):
    o=aus[kid]
    try:
        r=json.loads(get(f"https://re.jrc.ec.europa.eu/api/v5_3/printhorizon?lat={o['lat']}&lon={o['lon']}&outputformat=json"))
        P=r['outputs']['horizon_profile']; print('LIVE PVGIS',kid,[(p['A'],p['H_hor'],round(max(o['horizont'][int(((p['A']+180)%360)/0.25)-2:int(((p['A']+180)%360)/0.25)+3] or [0]),1)) for p in P if -105<=p['A']<=105][::1])
    except Exception as e: print('LIVE PVGIS',kid,repr(e)[:120])
