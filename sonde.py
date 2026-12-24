# Waldstoerungen rund um den Spitzingsee: Hansen (Landsat, 2001-2025) und European Forest Disturbance Atlas v3 (1985-2024)
import os,json,urllib.request,zipfile,time,math,numpy as np,rasterio
from rasterio.warp import transform
from rasterio.windows import Window
os.makedirs('daten/wald',exist_ok=True)
os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',CPL_VSIL_CURL_ALLOWED_EXTENSIONS='.tif')
MX,MY=11.8840,47.6660 # Mitte Spitzingsee
H='https://storage.googleapis.com/earthenginepartners-hansen/GFC-2025-v1.13/Hansen_GFC-2025-v1.13_{}_50N_010E.tif'
def fenster(ds,rkm):
    dla=rkm/111.32; dlo=rkm/(111.32*math.cos(math.radians(MY))); inv=~ds.transform
    c0,r0=inv*(MX-dlo,MY+dla); c1,r1=inv*(MX+dlo,MY-dla); return Window(int(c0),int(r0),int(c1-c0),int(r1-r0))
try:
    erg={}
    with rasterio.open(H.format('lossyear')) as l, rasterio.open(H.format('treecover2000')) as t, rasterio.open(H.format('gain')) as g:
        for rk in (5,10):
            w=fenster(l,rk); L=l.read(1,window=w); T=t.read(1,window=w); G=g.read(1,window=w); tr=l.window_transform(w)
            yy=tr.f+tr.e*(np.arange(L.shape[0])+.5); xx=tr.c+tr.a*(np.arange(L.shape[1])+.5); X,Y=np.meshgrid(xx,yy)
            D=np.hypot((X-MX)*111.32*math.cos(math.radians(MY)),(Y-MY)*111.32); K=D<=rk
            ha=(abs(tr.a)*111320*np.cos(np.radians(Y)))*(abs(tr.e)*111320)/1e4
            W=K&(T>=30); erg[rk]={'wald2000_ha':float(ha[W].sum()),'kreis_ha':float(ha[K].sum()),'verlust':{2000+j:round(float(ha[W&(L==j)].sum()),1) for j in range(1,26)},'gewinn2000_2012_ha':float(ha[K&(G==1)].sum())}
            print('LIVE hansen',rk,erg[rk],flush=True)
    json.dump(erg,open('daten/wald/hansen.json','w'))
except Exception as e: print('LIVE hansen FEHLER',repr(e)[:300])
t=time.time(); u='https://zenodo.org/api/records/21722408/files/Germany.zip/content'
urllib.request.urlretrieve(u,'/tmp/de.zip'); print('LIVE EFDA geladen',os.path.getsize('/tmp/de.zip')/1e6,'MB',round(time.time()-t),'s',flush=True)
z=zipfile.ZipFile('/tmp/de.zip'); N=z.namelist(); print('LIVE EFDA Dateien',len(N),N[:60],flush=True)
erg={}
for n in N:
    if n.endswith(('.txt','.csv','.md')): print('LIVE TEXT',n,z.read(n)[:3000].decode('utf8','replace'))
    if not n.endswith('.tif'): continue
    if any(s in n for s in ('probab','severity')): continue
    try:
        ziel='/tmp/x.tif'; open(ziel,'wb').write(z.read(n))
        with rasterio.open(ziel) as ds:
            x,y=transform('EPSG:4326',ds.crs,[MX],[MY]); inv=~ds.transform; c,r=inv*(x[0],y[0]); R=int(10000/abs(ds.transform.a))+1
            A=ds.read(window=Window(int(c)-R,int(r)-R,2*R+1,2*R+1)); rr,cc=np.mgrid[-R:R+1,-R:R+1]; D=np.hypot(rr,cc)*abs(ds.transform.a)/1000; px=ds.transform.a**2/1e4
            print('LIVE',n,ds.count,ds.crs.to_epsg(),ds.transform.a,ds.nodata,ds.descriptions[:3],A.shape,np.unique(A)[:20],flush=True)
            np.savez_compressed('daten/wald/'+os.path.basename(n)[:-4]+'.npz',A=A)
            erg[os.path.basename(n)]={'baender':ds.count,'bez':list(ds.descriptions),'tags':ds.tags()}
    except Exception as e: print('LIVE',n,'FEHLER',repr(e)[:200])
json.dump(erg,open('daten/wald/efda.json','w'),default=str)
