import os,time,json,threading,urllib.request,numpy as np
os.environ.update(GDAL_HTTP_TIMEOUT='90',GDAL_HTTP_CONNECTTIMEOUT='15',GDAL_HTTP_MAX_RETRY='4',GDAL_HTTP_RETRY_DELAY='3',GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',CPL_VSIL_CURL_ALLOWED_EXTENSIONS='.tif',GDAL_HTTP_USERAGENT='alpenexperte.de (Kontakt: siehe Impressum)')
import rasterio
from rasterio.windows import from_bounds
from rasterio.enums import Resampling
os.makedirs('daten',exist_ok=True); t0=time.time()
def sag(*a): print('LIVE',round(time.time()-t0),*a,flush=True)
threading.Timer(1500,lambda:(sag('ZEIT UM'),os._exit(0))).start()
e0,e1,n0,n1=714000,717000,5283250,5284350; json.dump(dict(e0=e0,n0=n0,e1=e1,n1=n1),open('daten/fenster.json','w'))
B='https://download1.bayernwolke.de/a/'
for art,mu in(('dgm','dgm/dgm1/{e}_{n}.tif'),('dom','dom20/DOM/32{e}_{n}_20_DOM.tif')):
    A=np.full((n1-n0,e1-e0),np.nan,np.float32)
    for e in range(714,717):
        for n in range(5283,5285):
            a0,a1,b0,b1=max(e0,e*1000),min(e1,e*1000+1000),max(n0,n*1000),min(n1,n*1000+1000)
            for v in range(5):
                try:
                    with rasterio.open('/vsicurl/'+B+mu.format(e=e,n=n)) as s: d=s.read(1,window=from_bounds(a0,b0,a1,b1,s.transform),out_shape=(b1-b0,a1-a0),resampling=Resampling.nearest)
                    A[n1-b1:n1-b0,a0-e0:a1-e0]=d; sag(art,e,n,'ok',float(d.min()),float(d.max())); break
                except Exception as x: sag(art,e,n,'nochmal',str(x)[:90]); time.sleep(4)
    np.save(f'daten/{art}.npy',A.astype(np.float32)); sag(art,'fehlend',int(np.isnan(A).sum()))
sag('fertig'); os._exit(0)
