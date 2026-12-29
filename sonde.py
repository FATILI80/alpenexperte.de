import csv,datetime as dt,json,os,sys,urllib.request,time
import numpy as np, rasterio
from rasterio.warp import transform as wtrans
from scipy import ndimage
from concurrent.futures import ThreadPoolExecutor
os.environ['GDAL_DISABLE_READDIR_ON_OPEN']='EMPTY_DIR'; os.makedirs('daten',exist_ok=True)
ES='https://earth-search.aws.element84.com/v1/search'
def holj(u,data=None):
    for n in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,data=json.dumps(data).encode() if data else None,headers={'Content-Type':'application/json','User-Agent':'alpenexperte-seeeis'}),timeout=120))
        except Exception as e: f=e; time.sleep(5)
    raise f
def szenen(von,bis,cc=80):
    out=[]; url=ES; body={'collections':['sentinel-2-l2a'],'intersects':{'type':'Point','coordinates':[11.80,47.72]},'datetime':f'{von}T00:00:00Z/{bis}T23:59:59Z','query':{'eo:cloud_cover':{'lt':cc}},'limit':100}
    while True:
        d=holj(url,body); out+=d['features']; nx=[l for l in d.get('links',[]) if l.get('rel')=='next']
        if not nx: return out
        url=nx[0]['href']; body=nx[0].get('body',body)
K={'schliersee':(47.707,11.845,47.738,11.878),'tegernsee':(47.689,11.710,47.754,11.776)}; F={}; M={}
sz=[f for f in szenen('2025-06-01','2025-09-20',15) if '32TQT' in f['id']]+[f for f in szenen('2026-06-01','2026-09-20',15) if '32TQT' in f['id']]
print('LIVE Sommerbilder',len(sz),flush=True)
def fenster(ds,k):
    xs,ys=wtrans('EPSG:4326',ds.crs,[k[1],k[3]],[k[0],k[2]]); inv=~ds.transform; c0,r1=inv*(xs[0],ys[0]); c1,r0=inv*(xs[1],ys[1]); return int(r0),int(r1)+1,int(c0),int(c1)+1
def lies(f):
    for n in range(3):
        try:
            with rasterio.open(f['assets']['scl']['href']) as ds: return {s:ds.read(1,window=((w:=fenster(ds,k))[0:2],w[2:4])) for s,k in K.items()}
        except Exception as e: x=e; time.sleep(3)
    print('LIVE Fehler',f['id'],repr(x)[:80]); return None
with ThreadPoolExecutor(8) as ex: S=[a for a in ex.map(lies,sz) if a]
for s in K:
    w=(np.stack([a[s] for a in S])==6).mean(axis=0)>=0.8; lab,n=ndimage.label(w); g=np.argmax(ndimage.sum(w,lab,range(1,n+1)))+1; M[s]=lab==g; print('LIVE',s,'Seepixel',int(M[s].sum()),'=',round(M[s].sum()*400/1e6,2),'km²',flush=True)
T={}
for j in range(2017,2028):
    von=f'{j-1}-11-01'; bis=min(f'{j}-04-30',dt.date.today().isoformat())
    if von>bis: continue
    for f in szenen(von,bis):
        if '32TQT' in f['id']: T.setdefault(f['properties']['datetime'][:10],f)
print('LIVE Winterbilder',len(T),flush=True)
def aus(it):
    d,f=it; a=lies(f)
    if not a: return []
    Z=[]
    for s in K:
        v=a[s][M[s]]; e,w=int((v==11).sum()),int((v==6).sum()); n=v.size; Z.append((s,d,n,e,w,round(100*(e+w)/n),round(100*e/(e+w)) if e+w else ''))
    return Z
with ThreadPoolExecutor(12) as ex: A=[z for L in ex.map(aus,sorted(T.items())) for z in L]
with open('daten/eis_seen.csv','w',newline='') as fh: c=csv.writer(fh); c.writerow('see,datum,pixel,eis_schnee,wasser,klar_prozent,eis_prozent'.split(',')); c.writerows(sorted(A))
for s in K:
    for j in range(2017,2028):
        L=[z for z in A if z[0]==s and f'{j-1}-11-01'<=z[1]<=f'{j}-04-30' and z[5]>=70]
        if L: m=max(L,key=lambda z:z[6]); print('LIVE',s,f'{j-1}/{j%100:02d}','klar',len(L),'max Eis',m[6],'% am',m[1],'| ab 90 %:',[z[1][5:] for z in L if z[6]>=90][:12],'| 30-89:',[(z[1][5:],z[6]) for z in L if 30<=z[6]<90][:8])
