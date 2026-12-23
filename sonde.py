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


b=B+'nwp/v1/m/icon-art-eu/p/'
def auf(p):
    aus=[]
    def geh(u,t):
        l=ls(u)
        if not l: return
        if l[0].endswith('/'):
            if t: print('  ',u[-70:].split('/p/')[-1],len(l),l[:3],l[-3:]); geh(u+l[-1],t-1)
        else: aus.append((u,l))
    geh(b+p+'/',7)
    if aus:
        u,l=aus[0]; r=g(u+l[4]); mm,v=grib(r[2]); print(p,l[4],len(l),l[-1],len(r[2]),mm,float(np.nanmax(v[v<9e30])))
for p in ['DUST_TOTAL_MC','TAOD_DUST','DUST_TOTAL_MC_VI','DUSTB0','ACCWETDEPO_GSP_DUSTB']: auf(p)
z=0
import urllib.error
j=json.loads(g('https://api.brightsky.dev/radar?bbox=900,600,910,610&format=plain')[2] or b'{}'); print('radar',list(j),len(j.get('radar',[])),[ (r['timestamp'],r['precipitation_5'][0][:4]) for r in j.get('radar',[])[:2]], str(j.get('geometry'))[:300],j.get('bbox'),j.get('latlon_position'))
for q in ['lat=47.6701&lon=11.854&distance=5000&format=plain','lat=47.6701&lon=11.854&format=plain&distance=20000']:
    try: r=urllib.request.urlopen('https://api.brightsky.dev/radar?'+q).read(); j=json.loads(r); print(q,len(r),j.get('bbox'),j.get('latlon_position'),len(j['radar']),j['radar'][0]['timestamp'],j['radar'][-1]['timestamp'])
    except urllib.error.HTTPError as e: print(q,e.read()[:600])
b=B+'nwp/v1/m/icon-d2-ruc/p/'
for p in ['T_2M','SNOWLMT','TOT_PREC','WW']: r=ls(b+p+'/r/'); print(p,len(r),r[-3:],[len(ls(b+p+'/r/'+x+'s/')) for x in r[-3:]])
print(g('https://opendata.dwd.de/climate_environment/health/alerts/Beschreibung_uvi.pdf')[0])
