import urllib.request,re,json,time,bz2,io,zipfile,datetime as dt
import eccodes as ec, numpy as np
def g(u,h={}):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'alpenexperte.de sonde',**h}),timeout=60); return r.status,dict(r.headers),r.read()
    except Exception as e: return str(e),{},b''
B='https://opendata.dwd.de/weather/'
def ls(u): return [x for x in re.findall(r'href="([^"?][^"]*)"',g(u)[2].decode()) if not x.startswith('..')]
def grib(b):
    h=ec.codes_new_from_message(b); k=lambda n: (ec.codes_get(h,n) if ec.codes_is_defined(h,n) else None)
    m={n:k(n) for n in ['shortName','units','packingType','bitsPerValue','numberOfValues','numberOfDataPoints','bitmapPresent','gridType','stepRange','typeOfLevel','level','dataDate','dataTime']}
    return m,ec.codes_get_values(h)

s,h,d=g('https://opendata.dwd.de/weather/local_forecasts/mos/MOSMIX_L/single_stations/P966/kml/MOSMIX_L_LATEST_P966.kmz'); x=zipfile.ZipFile(io.BytesIO(d)); x=x.read(x.namelist()[0]).decode('latin1'); print('MOSMIX',' '.join(re.findall(r'elementName="(\w+)"',x)))
for e in ['RRS1c','RR1c','SunD1','FX1','R101','wwP','ww','SunD','Neff']:
    m=re.search(r'elementName="%s">\s*<dwd:value>([^<]*)'%e,x); print(e,(m.group(1).split()[:14],len(m.group(1).split())) if m else None)
for st in ['K4181','Z931','Z932','P966']: print(st,g(f'https://opendata.dwd.de/weather/local_forecasts/mos/MOSMIX_L/single_stations/{st}/kml/MOSMIX_L_LATEST_{st}.kmz')[0])
H='https://opendata.dwd.de/climate_environment/health/forecasts/'
print(g(H+'README.txt')[2].decode('utf8','replace')[:2500])
for f in ls(H):
    if 'icreu_uv' in f and '20261223' in f:
        b=g(H+f)[2]; print(f,len(b)); p=0;n=0
        while p<len(b) and n<80:
            q=b.find(b'GRIB',p)
            if q<0: break
            L=int.from_bytes(b[q+8:q+16],'big'); mm,v=grib(b[q:q+L]); hh=ec.codes_new_from_message(b[q:q+L])
            if n==0: print({k:ec.codes_get(hh,k) for k in ['Ni','Nj','latitudeOfFirstGridPointInDegrees','longitudeOfFirstGridPointInDegrees','iDirectionIncrementInDegrees','jDirectionIncrementInDegrees','jScansPositively']})
            i=ec.codes_grib_find_nearest(hh,47.67,11.854)[0]; print(mm['stepRange'],mm['shortName'],mm['units'],round(i['value'],2),end=' | '); p=q+L;n+=1
        print()
b=B+'nwp/v1/m/icon-art-eu/p/'
for p in ['DUST_TOTAL_MC','TAOD_DUST','DUST_TOTAL_MC_VI','DUSTB0','ACCWETDEPO_GSP_DUSTB','AER_DUST']:
    l=ls(b+p+'/'); print(p,l); 
    u=b+p+'/'
    for _ in range(6):
        l=ls(u); 
        if not l or not l[0].endswith('/'): break
        print('   ',u[-60:],len(l),l[:4],l[-4:]); u+=l[-1]
    if l:
        r=g(u+l[4]); mm,v=grib(r[2]); print('   ',l[4],len(l),len(r[2]),mm,float(np.nanmax(v[v<9e3])))
b=B+'nwp/v1/m/icon-d2-ruc/p/T_2M/r/'
rr=ls(b); print('RUC',rr); print(ls(b+rr[-2]) if rr else '')
la,lo=None,None
Rr=6378137
j=json.loads(g('https://api.brightsky.dev/radar?bbox=900,600,910,610&format=plain')[2] or b'{}'); print('radar',list(j),len(j.get('radar',[])),[ (r['timestamp'],r['precipitation_5'][0][:4]) for r in j.get('radar',[])[:2]], j.get('geometry'),j.get('latlon_position'))
for q in ['lat=47.6701&lon=11.854&format=plain','lat=47.6701&lon=11.854&distance=5000']:
    r=g('https://api.brightsky.dev/radar?'+q); print(q,r[0],len(r[2]),r[2][:200])
import urllib.error
try: urllib.request.urlopen('https://api.brightsky.dev/radar?lat=47.6701&lon=11.854&distance=5000&format=plain')
except urllib.error.HTTPError as e: print(e.read()[:600])
