# DWD-Raster und Stationen fuer die Zelle der Oberen Firstalm (und Nachbarorte)
import urllib.request,os,re,io,json,time,gzip,zipfile,csv,concurrent.futures as cf
import numpy as np, pyproj, netCDF4
os.makedirs('daten/dwd',exist_ok=True)
C='https://opendata.dwd.de/climate_environment/CDC/'
def get(u,v=3):
    for i in range(v):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'alpenexperte.de'}),timeout=180) as r: return r.read()
        except Exception as e:
            if i==v-1: raise
            time.sleep(3)
def liste(u): return re.findall(r'<a href="([^"]+)">',get(u).decode('utf8','replace'))
ORTE={'firstalm':(47.6701,11.8540),'spitzingsee':(47.6640,11.8870),'rotwand':(47.6514,11.9314),'brecherspitz':(47.6800,11.8700),'schliersee':(47.7360,11.8600),'rottach':(47.6886,11.7705),'muenchen':(48.1374,11.5755),'sonnwendjoch':(47.6190,11.9390)}
# 1) Jahresraster (ESRI ASCII, GK3)
T=pyproj.Transformer.from_crs('EPSG:4326','EPSG:31467',always_xy=True); XY={k:T.transform(b,a) for k,(a,b) in ORTE.items()}
def asc(b):
    if b[:2]==b'PK':
        z=zipfile.ZipFile(io.BytesIO(b)); b=z.read([n for n in z.namelist() if '.asc' in n][0]); b=gzip.decompress(b) if b[:2]==b'\x1f\x8b' else b
    else: b=gzip.decompress(b)
    L=b.decode('latin1').splitlines(); H={}; i=0
    while re.match(r'^[A-Za-z]',L[i].strip()): k,v=L[i].split()[:2]; H[k.upper()]=float(v); i+=1
    A=np.array([l.split() for l in L[i:] if l.strip()],float); cs=H['CELLSIZE']; x0=H.get('XLLCORNER',H.get('XLLCENTER',0)-cs/2); y0=H.get('YLLCORNER',H.get('YLLCENTER',0)-cs/2); n=A.shape[0]
    return {k:float(A[int(n-1-(y-y0)//cs),int((x-x0)//cs)]) for k,(x,y) in XY.items()}
erg={}
for p in ('air_temperature_mean','air_temperature_max','air_temperature_min','snowcover_days','frost_days','ice_days','hot_days','summer_days','sunshine_duration','precipitation','precipGE30mm_days','vegetation_begin','vegetation_end','drought_index'):
    try:
        F=[f for f in liste(C+f'grids_germany/annual/{p}/') if f.endswith('.asc.gz')]
        def e(f):
            m=re.search(r'(1[89]\d\d|20\d\d)',f); return m[1],asc(get(C+f'grids_germany/annual/{p}/{f}'))
        with cf.ThreadPoolExecutor(8) as ex: erg[p]=dict(sorted(ex.map(e,F)))
        k=list(erg[p]); print('LIVE',p,len(k),k[0],k[-1],erg[p][k[-1]],flush=True)
    except Exception as x: print('LIVE',p,'FEHLER',repr(x)[:200],flush=True)
json.dump(erg,open('daten/dwd/jahresraster.json','w'))
# 2) SNOWRAS
def nc_punkt(b,var=None):
    d=netCDF4.Dataset('x',memory=b); return d
def snow(f,b=None):
    b=b or get(C+'grids_germany/daily/snowras_de/snow_depth/'+f); d=netCDF4.Dataset('m',memory=b); v=d['snow_depth']; info=None
    if f.endswith('2025_2026_v1.nc'): info=str(d)[:2500]+'\n'+'\n'.join(f'{n}: {x.dimensions} {x.shape} { {a:x.getncattr(a) for a in x.ncattrs()} } chunk {x.chunking()}' for n,x in d.variables.items())
    la=lo=None
    for n in d.variables:
        if n.lower() in('lat','latitude'): la=d[n][:]
        if n.lower() in('lon','longitude'): lo=d[n][:]
    t=d['time']; D=[str(x)[:10] for x in netCDF4.num2date(t[:],t.units,getattr(t,'calendar','standard'))]; o={}
    for k,(a,c) in ORTE.items():
        if la is not None and la.ndim==2: j,i=np.unravel_index(np.argmin((la-a)**2+((lo-c)*np.cos(np.radians(a)))**2),la.shape)
        else: raise RuntimeError('kein lat/lon '+str(list(d.variables)))
        o[k]=[None if np.ma.is_masked(z) or not np.isfinite(float(z)) else round(float(z),1) for z in v[:,j,i]]
    return f,D,o,info
F=[f for f in liste(C+'grids_germany/daily/snowras_de/snow_depth/') if f.endswith('.nc')]
try:
    r=snow(F[-1]); print('LIVE snowras',r[0],len(r[1]),r[3].replace('\n','\nLIVE '),flush=True)
    S=[]
    for i in range(0,len(F),6):
        with cf.ThreadPoolExecutor(6) as ex: BB=list(ex.map(lambda f:get(C+'grids_germany/daily/snowras_de/snow_depth/'+f),F[i:i+6]))
        for f,b in zip(F[i:i+6],BB): S.append(snow(f,b))
        print('LIVE snowras Stand',len(S),flush=True)
    with open('daten/dwd/snowras.csv','w') as fh:
        fh.write('datum,'+','.join(ORTE)+'\n')
        for _,D,o,_ in sorted(S):
            for i,x in enumerate(D): fh.write(x+','+','.join('' if o[k][i] is None else str(o[k][i]) for k in ORTE)+'\n')
    print('LIVE snowras fertig',len(S),flush=True)
except Exception as x: print('LIVE snowras FEHLER',repr(x)[:1500],flush=True)
# 3) Stationen
B=C+'observations_germany/climate/'
def zips(u,rx):
    o=[]
    for f in liste(u):
        if re.search(rx,f): o.append((f,get(u+f)))
    return o
for name,u,rx in (('wolken_05467',B+'hourly/cloudiness/historical/','N_05467'),('wolken_02290',B+'hourly/cloudiness/historical/','N_02290'),('wolken_02290r',B+'hourly/cloudiness/recent/','N_02290'),('wolken_00856',B+'hourly/cloudiness/historical/','N_00856'),('ww_05467',B+'hourly/weather_phenomena/historical/','WW_05467'),('ww_02290',B+'hourly/weather_phenomena/historical/','WW_02290'),('rr10_04617',B+'10_minutes/precipitation/historical/','_04617_'),('rr10_04617r',B+'10_minutes/precipitation/recent/','_04617_'),('rrh_04617',B+'hourly/precipitation/historical/','_04617_'),('sicht_05467',B+'hourly/visibility/historical/','_05467_')):
    try:
        for f,b in zips(u,rx):
            z=zipfile.ZipFile(io.BytesIO(b)); 
            for n in z.namelist():
                if n.startswith('produkt') or 'Parameter' in n and n.endswith('.txt') or 'Geraete' in n:
                    with gzip.open(f'daten/dwd/{name}__{n[:60]}.gz','wb') as g: g.write(z.read(n))
            print('LIVE',name,f,len(b),flush=True)
    except Exception as x: print('LIVE',name,'FEHLER',repr(x)[:200],flush=True)
# 4) CatRaRE
for t in ('W3','T5'):
    try: b=get(C+f'event_catalogues/germany/precipitation/CatRaRE_v2026.01/data/CatRaRE_2001_2025_{t}_Eta_v2026_01.csv'); gzip.open(f'daten/dwd/catrare_{t}.csv.gz','wb').write(b); print('LIVE catrare',t,len(b),b[:300],flush=True)
    except Exception as x: print('LIVE catrare FEHLER',x)
# 5) HOSTRADA Aufbau
try:
    b=get(C+'grids_germany/hourly/hostrada/cloud_cover/clt_1hr_HOSTRADA-v1-0_BE_gn_2026100100-2026103123.nc'); d=netCDF4.Dataset('h',memory=b); print('LIVE hostrada','\nLIVE '.join(f'{n}: {x.dimensions} {x.shape} chunk {x.chunking()} { {a:str(x.getncattr(a))[:60] for a in x.ncattrs()} }' for n,x in d.variables.items()),flush=True)
except Exception as x: print('LIVE hostrada FEHLER',repr(x)[:300])
# 6) Radar-Klassen
import h5py
b=get('https://opendata.dwd.de/weather/radar/composite/hymecng/composite_HymecNG_LATEST_000-hd5'); h=h5py.File(io.BytesIO(b)); print('LIVE hymec Klassen',h['dataset1/data1/legend'][()].tolist(),flush=True)
# 7) Nutzer-Meldungen WarnWetter
W='https://opendata.dwd.de/weather/crowdsourcing/warnwetter/'
for y in range(2020,2027):
    try: L=liste(W+f'{y}/'); print('LIVE crowd',y,len(L),L[1:4],L[-2:],flush=True)
    except Exception as x: print('LIVE crowd',y,x)
try:
    import bz2; b=bz2.decompress(get(W+'opendata_wettermeldung_LATEST.geojson.bz2')); open('daten/dwd/crowd_latest.geojson','wb').write(b); print('LIVE crowd latest',len(b),b[:900])
except Exception as x: print('LIVE crowd latest FEHLER',x)
