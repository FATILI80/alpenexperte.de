import urllib.request,re,os,json,math,numpy as np,eccodes as ec
from concurrent.futures import ThreadPoolExecutor
from scipy.spatial import cKDTree
os.makedirs('daten',exist_ok=True)
N='https://opendata.dwd.de/weather/nwp/v1/m/icon-d2/p/'
def hole(u):
    for _ in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}),timeout=60).read()
        except Exception as e: f=e
    raise f
def li(u): return [x for x in re.findall(r'href="([^"?][^"]*)"',hole(u).decode()) if x[0] not in './']
def w(b):
    h=ec.codes_new_from_message(b); ec.codes_set(h,'missingValue',1e20); v=ec.codes_get_values(h); ec.codes_release(h); v[v>9e19]=0; return v
S=lambda h:f'PT{h:03d}H00M.grib2'
L=sorted(x.strip('/') for x in li(N+'TOT_PREC/r/'))
l=next(x for x in reversed(L) if S(36) in li(f'{N}SNOW_GSP/r/{x}/s/') and S(36) in li(f'{N}TOT_PREC/r/{x}/s/')); print('LIVE Lauf',l)
C={}
for p in('CLAT','CLON'):
    r=sorted(x.strip('/') for x in li(f'{N}{p}/r/')); r=l if l in r else r[-1]; u=f'{N}{p}/r/{r}/s/'; C[p]=w(hole(u+li(u)[0]))
la,lo=C['CLAT'],C['CLON']
if abs(la).max()<2: la,lo=np.degrees(la),np.degrees(lo)
W,H=440,400; X0,X1,Y0,Y1=9.4,14.6,46.35,49.45
m=lambda f:math.log(math.tan(math.pi/4+math.radians(f)/2))
xs=X0+(np.arange(W)+.5)/W*(X1-X0); H=round(W*(m(Y1)-m(Y0))/math.radians(X1-X0)); my=m(Y1)-(np.arange(H)+.5)/H*(m(Y1)-m(Y0)); ys=np.degrees(2*np.arctan(np.exp(my))-math.pi/2)
gx,gy=np.meshgrid(xs,ys); k=.669
ds,ix=cKDTree(np.c_[lo*k,la]).query(np.c_[gx.ravel()*k,gy.ravel()],k=3); g=1/np.maximum(ds,1e-4); g/=g.sum(1,keepdims=True)
print('LIVE Raster',W,H,'max Abstand Grad',ds[:,0].max())
F=('TOT_PREC','SNOW_GSP','GRAU_GSP','SNOW_CON')
def eins(a):
    try: return a,hole(f'{N}{a[0]}/r/{l}/s/{S(a[1])}')
    except Exception: return a,None
A={f:np.zeros((37,H,W),'f4') for f in F}
with ThreadPoolExecutor(10) as p:
    for (f,h),b in p.map(eins,[(f,h) for f in F for h in range(1,37)]):
        if b is None: print('LIVE fehlt',f,h); continue
        v=w(b); A[f][h]=(v[ix]*g).sum(1).reshape(H,W)
np.savez_compressed('daten/d2.npz',lauf=l,W=W,H=H,b=[X0,X1,Y0,Y1],rr=np.diff(A['TOT_PREC'],axis=0),sn=np.diff(sum(A[f] for f in F[1:]),axis=0)); print('LIVE',os.path.getsize('daten/d2.npz'))
B='https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/'
def drin(c): return (8<c[0]<16 and 45.4<c[1]<50.2) if isinstance(c[0],(int,float)) else any(drin(z) for z in c)
for f in('ne_10m_admin_0_boundary_lines_land','ne_10m_lakes','ne_10m_lakes_europe','ne_10m_rivers_europe'):
    try:
        j=json.loads(hole(B+f+'.geojson')); q=[{'g':x['geometry'],'n':x['properties'].get('name') or ''} for x in j['features'] if x['geometry'] and drin(x['geometry']['coordinates'])]
        json.dump(q,open(f'daten/{f}.json','w')); print('LIVE',f,len(q))
    except Exception as e: print('LIVE',f,e)
