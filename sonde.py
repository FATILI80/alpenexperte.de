import json,os,urllib.request
import numpy as np, rasterio
from rasterio.warp import transform as wtrans
from PIL import Image
os.environ['GDAL_DISABLE_READDIR_ON_OPEN']='EMPTY_DIR'; os.makedirs('daten',exist_ok=True)
def holj(u,data): return json.load(urllib.request.urlopen(urllib.request.Request(u,data=json.dumps(data).encode(),headers={'Content-Type':'application/json','User-Agent':'alpenexperte-seeeis'}),timeout=120))
K=(47.684,11.700,47.757,11.892)
for d in ('2026-01-30','2019-02-13'):
    F=[f for f in holj('https://earth-search.aws.element84.com/v1/search',{'collections':['sentinel-2-l2a'],'intersects':{'type':'Point','coordinates':[11.80,47.72]},'datetime':f'{d}T00:00:00Z/{d}T23:59:59Z','limit':10})['features'] if '32TQT' in f['id']]
    A=F[0]['assets']; off=F[0]['properties'].get('earthsearch:boa_offset_applied'); print('LIVE',d,F[0]['id'],off,[k for k in A if k in('red','green','blue')]); B=[]
    for b in ('red','green','blue'):
        with rasterio.open(A[b]['href']) as ds:
            xs,ys=wtrans('EPSG:4326',ds.crs,[K[1],K[3],K[1],K[3]],[K[0],K[2],K[2],K[0]]); inv=~ds.transform; P=[inv*(x,y) for x,y in zip(xs,ys)]; c0,c1=int(min(p[0] for p in P)),int(max(p[0] for p in P)); r0,r1=int(min(p[1] for p in P)),int(max(p[1] for p in P))
            B.append(ds.read(1,window=((r0,r1),(c0,c1))).astype(float)/10000)
    a=np.stack(B,-1); print('LIVE Werte',[round(float(np.percentile(a,q)),3) for q in (1,25,50,75,95,99)])
    x=np.clip(a/ max(0.75,float(np.percentile(a,99.3))),0,1)**0.55; Image.fromarray((x*255).astype('uint8')).save(f'daten/s2_{d}.png'); print('LIVE Bild',x.shape)
