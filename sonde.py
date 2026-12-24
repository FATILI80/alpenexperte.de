# Taegliche Schneebedeckung MODIS Terra+Aqua (MOD10A1/MYD10A1 v061, 500 m) ueber Planetary Computer, feste Punkte
import json,urllib.request,os,csv,time,concurrent.futures as cf,datetime as dt
import rasterio,numpy as np
from rasterio.warp import transform
os.makedirs('daten/modis',exist_ok=True)
os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',GDAL_HTTP_MAX_RETRY='4',GDAL_HTTP_RETRY_DELAY='1',CPL_VSIL_CURL_ALLOWED_EXTENSIONS='.tif',GDAL_HTTP_MULTIPLEX='YES')
ORTE={'firstalm':(47.6701,11.8540),'spitzingsee_ort':(47.6660,11.8900),'rotwand_sued':(47.6480,11.9310),'brecherspitz':(47.6770,11.8740),'bodenschneid':(47.6760,11.8230),'sonnwendjoch':(47.6190,11.9390),'valepp':(47.6190,11.8890),'schliersee':(47.7380,11.8620),'rottach':(47.6886,11.7705),'wallberg':(47.6650,11.7960),'holzkirchen':(47.8780,11.7000)}
API='https://planetarycomputer.microsoft.com/api/stac/v1/search'
def post(b):
    for v in range(5):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(API,data=json.dumps(b).encode(),headers={'Content-Type':'application/json'}),timeout=90))
        except Exception as e: err=e; time.sleep(3)
    raise err
def token(): return json.load(urllib.request.urlopen('https://planetarycomputer.microsoft.com/api/sas/v1/token/modiseuwest/modis-061-cogs',timeout=60))['token']
IT=[]
for j in range(2000,2027):
    for a,b in (('01-01','06-30'),('07-01','12-31')):
        body={'collections':['modis-10A1-061'],'bbox':[11.85,47.66,11.86,47.68],'datetime':f'{j}-{a}T00:00:00Z/{j}-{b}T23:59:59Z','limit':1000,'fields':{'include':['id','properties.datetime','properties.start_datetime','assets.NDSI_Snow_Cover.href'],'exclude':['links']}}
        while True:
            d=post(body); IT+=[(f['id'],f['assets']['NDSI_Snow_Cover']['href']) for f in d['features'] if 'h18v04' in f['id']]
            nx=[l for l in d.get('links',[]) if l.get('rel')=='next']
            if not nx: break
            body=nx[0].get('body',body)
    print('LIVE',j,len(IT),flush=True)
IT=sorted(set(IT)); print('LIVE Dateien',len(IT),IT[0],IT[-1],flush=True)
T=[token()]; TZ=[time.time()]
P=None
def lies(x):
    global P
    i,h=x
    for v in range(4):
        try:
            if time.time()-TZ[0]>1500: TZ[0]=time.time(); T[0]=token()
            with rasterio.open(h+'?'+T[0]) as ds:
                if P is None:
                    xs,ys=transform('EPSG:4326',ds.crs,[b for a,b in ORTE.values()],[a for a,b in ORTE.values()]); inv=~ds.transform; P=[tuple(int(q) for q in inv*(x1,y1)) for x1,y1 in zip(xs,ys)]
                c0=min(c for c,r in P);c1=max(c for c,r in P);r0=min(r for c,r in P);r1=max(r for c,r in P)
                A=ds.read(1,window=((r0-1,r1+2),(c0-1,c1+2)))
                return i,[int(A[r-r0+1,c-c0+1]) for c,r in P],[int(q) for q in A[P[0][1]-r0:P[0][1]-r0+3,P[0][0]-c0:P[0][0]-c0+3].ravel()]
        except Exception as e: err=e; time.sleep(1+v)
    return i,None,str(err)[:100]
n=0;f=0;t=time.time()
probe=[lies(x) for x in IT[::2500]]; print('LIVE Probe',[(p[0],p[1] if p[1] else p[2]) for p in probe],flush=True)
if all(p[1] is None for p in probe): raise SystemExit('LIVE Probe fehlgeschlagen')
with open('daten/modis/schnee.csv','w',newline='') as fh, cf.ThreadPoolExecutor(32) as ex:
    w=csv.writer(fh); w.writerow(['sat','datum']+list(ORTE)+['alm3x3'])
    for i,z,q in ex.map(lies,IT):
        n+=1; p=i.split('.'); d=dt.datetime.strptime(p[1][1:],'%Y%j').date().isoformat()
        if z is None: f+=1; 
        else: w.writerow([p[0][:3],d]+z+[' '.join(map(str,q))])
        if n%1000==0: fh.flush()
        if n%2000==0: print('LIVE Stand',n,'Fehler',f,round(time.time()-t),'s',flush=True)
print('LIVE fertig',n,'Fehler',f,round(time.time()-t),'s',P)
