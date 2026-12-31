import requests,bz2,re,os,numpy as np,eccodes as ec,datetime as d
from concurrent.futures import ThreadPoolExecutor
os.makedirs('daten',exist_ok=True); S=requests.Session()
B='https://opendata.dwd.de/weather/nwp/icon-d2/grib/'
def lauf():
    now=d.datetime.now(d.timezone.utc)
    for k in range(2,14):
        t=now-d.timedelta(hours=k)
        if t.hour%3: continue
        u=f'{B}{t:%H}/tot_prec/icon-d2_germany_regular-lat-lon_single-level_{t:%Y%m%d%H}_036_2d_tot_prec.grib2.bz2'
        if S.head(u,timeout=30).status_code==200: return t
L=lauf(); print('LIVE Lauf',L)
def hol(a):
    v,s=a; u=f'{B}{L:%H}/{v}/icon-d2_germany_regular-lat-lon_single-level_{L:%Y%m%d%H}_{s:03d}_2d_{v}.grib2.bz2'
    r=S.get(u,timeout=60)
    if r.status_code!=200: return a,None
    b=bz2.decompress(r.content); o=[];p=0
    g=ec.codes_new_from_message(b)
    ni,nj=ec.codes_get(g,'Ni'),ec.codes_get(g,'Nj'); x=ec.codes_get_values(g).reshape(nj,ni)
    G=(ec.codes_get(g,'latitudeOfFirstGridPointInDegrees'),ec.codes_get(g,'longitudeOfFirstGridPointInDegrees'),ec.codes_get(g,'iDirectionIncrementInDegrees'),ec.codes_get(g,'jDirectionIncrementInDegrees'),ni,nj)
    ec.codes_release(g); return a,(x,G)
A=[(v,s) for v in ('tot_prec','snow_gsp','grau_gsp','snow_con') for s in range(0,37)]
with ThreadPoolExecutor(8) as p: R=dict(p.map(hol,A))
for v in ('tot_prec','snow_gsp','grau_gsp','snow_con'): print('LIVE',v,sum(R[(v,s)] is not None for s in range(37)))
G=R[('tot_prec',1)][1]; print('LIVE G',G)
la0,lo0,di,dj,ni,nj=G; lo0=lo0-360 if lo0>180 else lo0
y0,y1=int((46.0-la0)/dj),int((49.6-la0)/dj); x0,x1=int((8.8-lo0)/di),int((15.2-lo0)/di)
out={}
for v in ('tot_prec','snow_gsp','grau_gsp','snow_con'):
    if R[(v,1)] is None: continue
    out[v]=np.stack([R[(v,s)][0][y0:y1,x0:x1] if R[(v,s)] else np.zeros((y1-y0,x1-x0)) for s in range(37)]).astype('f4')
np.savez_compressed('daten/d2.npz',lauf=str(L),lat0=la0+y0*dj,lon0=lo0+x0*di,di=di,dj=dj,**out); print('LIVE',{k:v.shape for k,v in out.items()},os.path.getsize('daten/d2.npz'))
N='https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/'
for f in ('ne_10m_admin_0_boundary_lines_land','ne_10m_lakes','ne_10m_lakes_europe','ne_10m_rivers_europe'):
    r=S.get(N+f+'.geojson',timeout=90); print('LIVE',f,r.status_code,len(r.content))
    if r.status_code==200:
        import json
        def drin(c):
            if isinstance(c[0],(int,float)): return 8<c[0]<16 and 45.4<c[1]<50.2
            return any(drin(z) for z in c)
        j=r.json(); j['features']=[{'geometry':q['geometry'],'n':(q['properties'].get('name') or '')} for q in j['features'] if q['geometry'] and drin(q['geometry']['coordinates'])]
        json.dump(j,open('daten/'+f+'.json','w'))
