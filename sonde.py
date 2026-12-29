import json,os,time,urllib.request
import numpy as np, rasterio
from rasterio.warp import transform as wtrans
from PIL import Image, ImageDraw
os.environ['GDAL_DISABLE_READDIR_ON_OPEN']='EMPTY_DIR'; os.makedirs('daten',exist_ok=True)
def holj(u,data): return json.load(urllib.request.urlopen(urllib.request.Request(u,data=json.dumps(data).encode(),headers={'Content-Type':'application/json','User-Agent':'alpenexperte-seeeis'}),timeout=120))
K=(47.690,11.710,47.754,11.895); B=[]
for d in ('2019-02-13','2020-03-09','2022-02-12','2026-01-20','2026-01-27','2026-01-30'):
    F=[f for f in holj('https://earth-search.aws.element84.com/v1/search',{'collections':['sentinel-2-l2a'],'intersects':{'type':'Point','coordinates':[11.80,47.72]},'datetime':f'{d}T00:00:00Z/{d}T23:59:59Z','limit':10})['features'] if '32TQT' in f['id']]
    try:
        with rasterio.open(F[0]['assets']['visual']['href']) as ds:
            xs,ys=wtrans('EPSG:4326',ds.crs,[K[1],K[3]],[K[0],K[2]]); inv=~ds.transform; c0,r1=inv*(xs[0],ys[0]); c1,r0=inv*(xs[1],ys[1])
            a=ds.read([1,2,3],window=((int(r0),int(r1)),(int(c0),int(c1)))); im=Image.fromarray(np.moveaxis(a,0,-1)).resize((900,int(900*a.shape[1]/a.shape[2]))); ImageDraw.Draw(im).text((8,8),d,fill=(255,60,0)); B.append(im); print('LIVE',d,F[0]['id'],im.size)
    except Exception as e: print('LIVE',d,repr(e)[:120])
W=Image.new('RGB',(1810,sum(max(x.size[1] for x in B[i:i+2])+8 for i in range(0,len(B),2)))); y=0
for i in range(0,len(B),2):
    for k,x in enumerate(B[i:i+2]): W.paste(x,(k*908,y))
    y+=max(x.size[1] for x in B[i:i+2])+8
W.save('daten/tci.jpg',quality=88)
