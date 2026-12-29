import json, math, os, time, urllib.request, urllib.parse
import numpy as np, rasterio
UA={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}; os.makedirs('daten',exist_ok=True); os.makedirs('/tmp/dem',exist_ok=True)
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

PTS=[[47.74769, 11.73564], [47.74633, 11.7364], [47.74479, 11.73675], [47.74384, 11.73641], [47.74237, 11.73645], [47.741, 11.73669], [47.73961, 11.73593], [47.73846, 11.73507], [47.73692, 11.73543], [47.73581, 11.73649], [47.73464, 11.73747], [47.73426, 11.73782], [47.73296, 11.73872], [47.73218, 11.74011], [47.7308, 11.74078], [47.72937, 11.74137], [47.72849, 11.74226], [47.72754, 11.74347], [47.726, 11.74359], [47.72503, 11.74459], [47.72423, 11.74596], [47.72318, 11.74708], [47.72189, 11.74774], [47.72073, 11.74882], [47.71948, 11.74979], [47.71847, 11.75099], [47.71745, 11.75221], [47.71616, 11.75289], [47.71483, 11.75289], [47.71342, 11.75245], [47.71218, 11.75196], [47.71089, 11.75176], [47.71009, 11.75156], [47.70915, 11.75275], [47.70817, 11.75392], [47.70697, 11.75494], [47.70656, 11.75641], [47.70626, 11.75798], [47.70515, 11.75912], [47.70367, 11.75948], [47.70229, 11.759], [47.7012, 11.75799], [47.69984, 11.75801], [47.69969, 11.75949], [47.70004, 11.76086], [47.70027, 11.76243], [47.70052, 11.76389], [47.6999, 11.7652], [47.6994, 11.76667], [47.69952, 11.76823], [47.6985, 11.7692], [47.69782, 11.7706], [47.69659, 11.77127], [47.69542, 11.77111], [47.69564, 11.77006], [47.6948, 11.76889], [47.69511, 11.7675], [47.69549, 11.76599], [47.69572, 11.76441], [47.69607, 11.76285], [47.69591, 11.76128], [47.69548, 11.75977], [47.6965, 11.75898], [47.69787, 11.7585], [47.69786, 11.75691], [47.69778, 11.75533], [47.69836, 11.75404], [47.69825, 11.75274], [47.69767, 11.75129], [47.69791, 11.74983], [47.69676, 11.74894], [47.69646, 11.74738], [47.69631, 11.7458], [47.6963, 11.74423], [47.69583, 11.74272], [47.69572, 11.74119], [47.69599, 11.73964], [47.69594, 11.73821], [47.69515, 11.73777], [47.69411, 11.73879], [47.69305, 11.73853], [47.6926, 11.73739], [47.69309, 11.73587], [47.69423, 11.73475], [47.69517, 11.73367], [47.69643, 11.73307], [47.69696, 11.73452], [47.69745, 11.73584], [47.6972, 11.73743], [47.69822, 11.73807], [47.69961, 11.7381], [47.70096, 11.73818], [47.70208, 11.73915], [47.70349, 11.73975], [47.7048, 11.74018], [47.70596, 11.74028], [47.70666, 11.73903], [47.70727, 11.73765], [47.70737, 11.73611], [47.70836, 11.73486], [47.70933, 11.73371], [47.70991, 11.73229], [47.7105, 11.73079], [47.71169, 11.73005], [47.71249, 11.72897], [47.71296, 11.72765], [47.71366, 11.72636], [47.71472, 11.72722], [47.71537, 11.72828], [47.71623, 11.72871], [47.71771, 11.72892], [47.71821, 11.72759], [47.71885, 11.72625], [47.72012, 11.72674], [47.72112, 11.7272], [47.72215, 11.72704], [47.72243, 11.7255], [47.72295, 11.72407], [47.72312, 11.7225], [47.72325, 11.72092], [47.72403, 11.71976], [47.72487, 11.72091], [47.72603, 11.72121], [47.72731, 11.72037], [47.72878, 11.7202], [47.72998, 11.7192], [47.73131, 11.71847], [47.73245, 11.71953], [47.73361, 11.71855], [47.7348, 11.7193], [47.73624, 11.7189], [47.73753, 11.71873], [47.73902, 11.71875], [47.74028, 11.71972], [47.7416, 11.72053], [47.74258, 11.72176], [47.74317, 11.72325], [47.74347, 11.72482], [47.74364, 11.72642], [47.74488, 11.72733], [47.74582, 11.72858], [47.74601, 11.73016], [47.74626, 11.73168], [47.74652, 11.73326], [47.7468, 11.73474]]
X=np.array([115,160,200,240,285,315,345,380,420,450,480,520,560,600,620,660,680,720,760,800,825,850,870,890,920,960,985,1010,1040,1070,1100,1120,1160,1190],float)
Y=np.array([138,124,109,102,95,103,97,84,78,81,88,98,111,126,131,119,113,113,118,127,118,122,130,139,118,102,107,113,111,107,112,118,118,122],float)
AZ=np.arange(0,360,0.25); E=[]
from concurrent.futures import ProcessPoolExecutor
def hor(p):
    la0,lo0=p; h0=float(hoehe(np.array([la0]),np.array([lo0]))[0]); H0=h0+AUGE; H=np.zeros(len(AZ)); DD=D[D<40000]
    for k,az in enumerate(AZ):
        la,lo=ziel(la0,lo0,az,DD); w=np.degrees(np.arctan2(hoehe(la,lo)-DD*DD/(2*R)*(1-K)-H0,DD)); H[k]=np.nanmax(w)
    return H
def fit(p):
    H=hor(p); best=(9e9,)
    for s in np.arange(6,22,0.25):            # Bildpunkte je Grad (gestitchtes Panorama, zylindrisch)
        for a0 in np.arange(-20,200,1.0):     # Azimut am linken Rand
            a=(a0+X/s); e=np.interp(a%360,AZ,H); A=np.stack([np.ones_like(e),-e],1); c,_,_,_=np.linalg.lstsq(A,Y,rcond=None); r=float(np.sqrt(np.mean((A@c-Y)**2)))
            if r<best[0] and 0.5*s<c[1]<2*s: best=(r,s,a0,c[0],c[1])
    return p,best
import multiprocessing as mp
with ProcessPoolExecutor(4,mp_context=mp.get_context('fork')) as ex: L=sorted(ex.map(fit,PTS),key=lambda z:z[1][0])
for z in L[:12]: print('LIVE FIT',z)

import json
q='[out:json][timeout:120];(node["natural"~"peak|ridge|saddle|cliff|hill"]["name"](47.675,11.84,47.735,11.91);way["natural"~"ridge|cliff|arete"]["name"](47.675,11.84,47.735,11.91);node["place"="locality"]["name"](47.68,11.84,47.71,11.89););out tags center;'
for ep in ('https://overpass-api.de/api/interpreter','https://overpass.private.coffee/api/interpreter','https://overpass.kumi.systems/api/interpreter'):
    try:
        for e in json.loads(get(ep,data=urllib.parse.urlencode({'data':q}).encode()))['elements']: c=e.get('center',e); print('LIVE N',e['tags']['name'],e['tags'].get('ele'),e['tags'].get('natural',e['tags'].get('place')),round(c['lat'],4),round(c['lon'],4))
        break
    except Exception as ex: print('LIVE',ep,repr(ex)[:80])
