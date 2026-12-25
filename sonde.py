import urllib.request,gzip,json,tarfile,io,h5py,numpy as np
G=lambda u,**h:urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0',**h}),timeout=90).read()
t=tarfile.open(fileobj=io.BytesIO(G('https://opendata.dwd.de/weather/radar/composite/rv/composite_rv_LATEST.tar'))); ms=sorted(t.getmembers(),key=lambda m:m.name)
print('LIVE dateien',len(ms),ms[0].name,ms[0].size,ms[-1].name)
h=h5py.File(io.BytesIO(t.extractfile(ms[0]).read()))
def z(n,o):
    print('LIVE h5',n,dict((k,str(v)[:90]) for k,v in o.attrs.items()),getattr(o,'shape',''),getattr(o,'dtype',''))
h.visititems(z)
ds=[]; h.visititems(lambda n,o: ds.append(o) if isinstance(o,h5py.Dataset) and o.ndim==2 else None)
d=ds[0][()]; print('LIVE roh',d.shape,d.dtype,np.unique(d,return_counts=True)[0][:15],np.unique(d)[-5:])
ts=ms[0].name; 
import re; m=re.search(r'(\d{8})_(\d{4})',ts); iso=f'{m[1][:4]}-{m[1][4:6]}-{m[1][6:]}T{m[2][:2]}:{m[2][2:]}:00Z'
r=G('https://api.brightsky.dev/radar?format=plain&date='+iso+'&last_date='+iso,**{'Accept-Encoding':'gzip'}); j=json.loads(gzip.decompress(r)); q=j['radar'][0]; a=np.array([[(-1 if v is None else v) for v in z] for z in q['precipitation_5']])
print('LIVE bright',iso,q['timestamp'],q['source'],a.shape,'max',a.max(),np.unique(a)[:15])
if a.shape==d.shape:
    for nm,b in (('gleich',d),('gespiegelt',d[::-1])):
        k=(a>0)&(b>0)&(b<60000); print('LIVE vergleich',nm,k.sum(),'korr',np.corrcoef(a[k],b[k].astype(float))[0,1],[(int(v),float(np.median(b[a==v])),float(b[a==v].min()),float(b[a==v].max())) for v in (0,1,2,3,5,10) if (a==v).any()])
