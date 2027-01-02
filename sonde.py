import os,math,json,urllib.request,numpy as np
from pyproj import Transformer
import rasterio
from rasterio.merge import merge
from rasterio.enums import Resampling
os.makedirs('daten',exist_ok=True)
T=Transformer.from_crs(4326,25832,always_xy=True)
E0,N0=T.transform(11.8540,47.6701); print('LIVE Alm',round(E0),round(N0))
# Fenster: 1400 m um die Mitte zwischen Alm und Sattel
W=800
e0,e1,n0,n1=int(E0-W),int(E0+W),int(N0-W),int(N0+W)
km=[(e,n) for e in range(e0//1000,e1//1000+1) for n in range(n0//1000,n1//1000+1)]
B='https://download1.bayernwolke.de/a/'
def hol(u,f):
    try:
        q=urllib.request.Request(u,headers={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'})
        open(f,'wb').write(urllib.request.urlopen(q,timeout=180).read()); return True
    except Exception as x: print('LIVE fehlt',u,x); return False
def mos(art,muster,res,band):
    L=[]
    for e,n in km:
        f=f'{art}_{e}_{n}.tif'
        for m in muster:
            if hol(B+m.format(e=e,n=n),f): L.append(f); break
    if not L: return None
    S=[rasterio.open(f) for f in L]; print('LIVE',art,len(L),S[0].dtypes,S[0].res,S[0].count)
    a,_=merge(S,bounds=(e0,n0,e1,n1),res=res,resampling=Resampling.average if art!='dgm' else Resampling.bilinear,indexes=band); return a
d=mos('dgm',['dgm/dgm1/{e}_{n}.tif'],1,[1]); print('LIVE dgm',None if d is None else (d.shape,float(d.min()),float(d.max())))
if d is not None: np.save('daten/dgm.npy',d[0].astype(np.float32))
d=mos('dom',['dom20/DOM/32{e}_{n}_20_DOM.tif','dom20/DOM/{e}_{n}_20_DOM.tif','dom20/{e}_{n}.tif'],1,[1]); print('LIVE dom',None if d is None else (d.shape,float(d.min()),float(d.max())))
if d is not None: np.save('daten/dom.npy',d[0].astype(np.float32))
d=mos('dop',['dop20/data/32{e}_{n}.tif'],0.5,[1,2,3]); print('LIVE dop',None if d is None else d.shape)
if d is not None:
    from PIL import Image; Image.fromarray(np.moveaxis(d,0,2).astype(np.uint8)).save('daten/dop.jpg',quality=88)
json.dump(dict(e0=e0,n0=n0,e1=e1,n1=n1,E0=E0,N0=N0),open('daten/fenster.json','w'))
