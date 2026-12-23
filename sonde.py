import urllib.request,re,io,zipfile,bz2,time,json
import eccodes as ec,numpy as np
import os; os.makedirs('daten',exist_ok=True)
def g(u):
    try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}),timeout=90).read()
    except Exception as e: print('LIVE FEHLT',u[-80:],e); return b''
def ls(u): return [x for x in re.findall(r'href="([^"?][^"]*)"',g(u).decode('utf8','replace')) if not x.startswith('.')]
C='https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/'
for p in ['daily/more_precip/historical/','daily/more_precip/recent/','daily/kl/historical/','daily/kl/recent/','daily/water_equiv/historical/','hourly/precipitation/historical/','hourly/precipitation/recent/','10_minutes/precipitation/historical/']:
    f=[x for x in ls(C+p) if '04617' in x]; print('LIVE',p,f[:4],len(f))
    for x in f:
        if x.endswith('.zip') and 'daily' in p or x.endswith('.zip') and 'hourly' in p:
            z=zipfile.ZipFile(io.BytesIO(g(C+p+x)))
            for n in z.namelist():
                t=z.read(n).decode('latin1')
                if n.startswith('produkt'):
                    L=t.replace('\r','').strip().split('\n'); print('LIVE  ',n,len(L),L[0][:120],L[1][:90],L[-1][:90])
                    open('daten/'+n,'w').write(t)
                elif n.startswith('Metadaten_Geographie') or 'Geraete' in n or 'Fehl' in n: open('daten/'+n,'w').write(t)
open('daten/snow4.txt','w').write('x')
W='https://opendata.dwd.de/weather/nwp/'
t=bz2.decompress(g(W+'snow4/grid/snow4_grid_germany.dat.bz2')).decode('latin1').split('\n'); k=next(i for i,l in enumerate(t) if l.startswith('====') and i>5); print('LIVE SNOW4 Kopf',t[k-6:k+3])
G=[l.split() for l in t[k+1:] if l.strip()]; G=np.array([[float(x) for x in r[:3]] for r in G if len(r)>=3]); print('LIVE SNOW4',G.shape,G[0])
d=np.hypot((G[:,1]-47.6701)*111.2,(G[:,0]-11.854)*74.9); I=np.argsort(d)[:9]; print('LIVE nah',[(int(i),round(float(d[i]),2),float(G[i,2])) for i in I])
for a in ['gdn','gwn','obdn','obwn','obnd']:
    l=[x for x in ls(W+f'snow4/{a}/') if x.endswith('.zip')]
    if not l: print('LIVE',a,'leer'); continue
    z=zipfile.ZipFile(io.BytesIO(g(W+f'snow4/{a}/'+l[-1]))); n=z.namelist()[0]; v=np.array(z.read(n).split(),float); print('LIVE',a,n,v.size,[float(x) for x in v[I]] if v.size==len(G) else 'andere Groesse', 'max',v.max())
for u in ['https://opendata.dwd.de/weather/nwp/snow4/','https://opendata.dwd.de/weather/lib/']: print('LIVE',u,ls(u)[:40])
b=W+'v1/m/icon-d2-eps/p/'
for p in ['TOT_PREC','SNOW_GSP','VMAX_10M','T_2M']:
    u=b+p+'/'
    for _ in range(7):
        l=ls(u)
        if not l or not l[0].endswith('/'): break
        print('LIVE  ',u[-60:],len(l),l[:3],l[-2:]); u+=l[-2] if len(l)>1 else l[0]
    f=[x for x in l if 'PT024H00M' in x] or l[-1:]; s=time.time(); r=g(u+f[0]); m=0;q=0;info=[]
    while True:
        q=r.find(b'GRIB',q)
        if q<0: break
        L=int.from_bytes(r[q+8:q+16],'big'); h=ec.codes_new_from_message(r[q:q+L]); m+=1; info.append((ec.codes_get(h,'perturbationNumber') if ec.codes_is_defined(h,'perturbationNumber') else None,ec.codes_get(h,'numberOfDataPoints'))); q+=L
    print('LIVE',p,f,len(l),len(r),'Bytes',m,'Member',info[:2],info[-1:],round(time.time()-s,1),'s')
