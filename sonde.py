import os,time,json,threading,urllib.request,numpy as np
from pyproj import Transformer
os.environ.update(GDAL_HTTP_TIMEOUT='40',GDAL_HTTP_CONNECTTIMEOUT='15',GDAL_HTTP_MAX_RETRY='1',GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',CPL_VSIL_CURL_ALLOWED_EXTENSIONS='.tif',GDAL_HTTP_USERAGENT='alpenexperte.de (Kontakt: siehe Impressum)')
import rasterio
from rasterio.windows import from_bounds
from rasterio.enums import Resampling
os.makedirs('daten',exist_ok=True); t0=time.time()
threading.Timer(400,lambda:(print('LIVE ZEIT UM',flush=True),os._exit(0))).start()
def sag(*a): print('LIVE',round(time.time()-t0),*a,flush=True)
T=Transformer.from_crs(4326,25832,always_xy=True); E0,N0=T.transform(11.8540,47.6701)
cx,cy,W=int(E0)+150,int(N0),600; e0,e1,n0,n1=cx-W,cx+W,cy-W,cy+W
json.dump(dict(e0=e0,n0=n0,e1=e1,n1=n1),open('daten/fenster.json','w')); sag('Fenster',e0,n0,e1,n1)
UA={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}
try:
    u=f'https://geoservices.bayern.de/od/wms/dop/v1/dop20?SERVICE=WMS&VERSION=1.1.1&REQUEST=GetMap&LAYERS=by_dop20c&STYLES=&SRS=EPSG:25832&BBOX={e0},{n0},{e1},{n1}&WIDTH=2400&HEIGHT=2400&FORMAT=image/jpeg'
    b=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read(); open('daten/dop.jpg','wb').write(b); sag('dop',len(b),b[:3])
except Exception as x: sag('dop fehlt',x)
km=[(e,n) for e in range(e0//1000,e1//1000+1) for n in range(n0//1000,n1//1000+1)]
B='https://download1.bayernwolke.de/a/'
for art,mu in(('dgm','dgm/dgm1/{e}_{n}.tif'),('dom','dom20/DOM/32{e}_{n}_20_DOM.tif')):
    A=np.full((2*W,2*W),np.nan,np.float32)
    for e,n in km:
        u=B+mu.format(e=e,n=n)
        try:
            r=urllib.request.urlopen(urllib.request.Request(u,method='HEAD',headers=UA),timeout=20); sag(art,e,n,int(r.headers.get('Content-Length') or 0)//1000,'kB')
            with rasterio.open('/vsicurl/'+u) as s:
                sag(s.res,s.block_shapes[0],s.overviews(1)); a0,a1,b0,b1=max(e0,e*1000),min(e1,e*1000+1000),max(n0,n*1000),min(n1,n*1000+1000)
                d=s.read(1,window=from_bounds(a0,b0,a1,b1,s.transform),out_shape=(b1-b0,a1-a0),resampling=Resampling.nearest,boundless=True,fill_value=-9999)
                A[n1-b1:n1-b0,a0-e0:a1-e0]=d; sag('ok',float(d.min()),float(d.max()))
        except Exception as x: sag(art,'fehlt',str(x)[:150])
    np.save(f'daten/{art}.npy',A)
sag('fertig'); os._exit(0)
