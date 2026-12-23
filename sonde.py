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
P=[('Schliersee',47.7363,11.8597,784),('Firstalm',47.6701,11.854,1375),('Rotwand',47.6514,11.9314,1884),('Brecherspitz',47.68,11.87,1625),('Bozen',46.4983,11.3548,262),('Innsbruck',47.2692,11.4041,574)]
for m,V in [('icon-d2','T_2M TOT_PREC SNOW_GSP SNOW_CON GRAU_GSP H_SNOW SNOWLMT HZEROCL VMAX_10M CLCT CLCL CAPE_ML WW PMSL TD_2M ASWDIR_S FRESHSNW LPI_MAX U_10M'.split()),('icon-eu','T_2M H_SNOW SNOWLMT'.split()),('icon-art-eu','DUST_TOTAL_MC TAOD_DUST SAT_BSC_DUST ACCWETDEPO_GSP_DUSTB'.split()),('icon-d2-ruc','T_2M TOT_PREC'.split())]:
    b=B+f'nwp/v1/m/{m}/p/'; R=ls(b+'HSURF/r/'); run=ls(b+(V[0])+'/r/')[-2]
    def feld(p,run,step=None):
        u=b+p+'/r/'+run+'s/'; l=ls(u)
        if not l: print(p,'leer',ls(b+p+'/r/'+run)); return None
        while l[0].endswith('/'): print('  ebenen',p,l[:3],l[-2:],len(l)); u+=l[-1]; l=ls(u)
        f=step if step in l else l[min(len(l)-1,12)]; t=time.time(); s,h,d=g(u+f); return u,l,f,s,h,d,time.time()-t
    print('=====',m,run,'HSURF-Läufe',R[-2:])
    G={}
    for p in ['CLAT','CLON','HSURF']:
        rr=ls(b+p+'/r/')[-1]; x=feld(p,rr,None); G[p]=grib(x[5])[1]
    I={}
    la,lo=G['CLAT'],G['CLON']
    if abs(la).max()<2: la,lo=np.degrees(la),np.degrees(lo)
    for n,a,o,z in P:
        d=np.hypot((la-a)*111.2,(lo-o)*111.2*np.cos(np.radians(a))); k=np.argsort(d)[:7]; I[n]=k; print(n,z,[(int(i),round(float(d[i]),1),round(float(G['HSURF'][i]))) for i in k])
    for p in V:
        x=feld(p,run,'PT012H00M.grib2')
        if not x: continue
        mm,v=grib(x[5]); print(p,len(x[1]),x[1][-1],x[2],len(x[5]),'B',round(x[6],2),'s ranges:',x[4].get('Accept-Ranges'),mm,'| Firstalm',float(v[I['Firstalm'][0]]),'Rotwand',float(v[I['Rotwand'][0]]))
    b2=b+V[0]+'/r/'; print({r:len(ls(b2+r+'s/')) for r in ls(b2)})
s,h,d=g('https://opendata.dwd.de/weather/local_forecasts/mos/MOSMIX_L/single_stations/P966/kml/MOSMIX_L_LATEST_P966.kmz'); x=zipfile.ZipFile(io.BytesIO(d)); x=x.read(x.namelist()[0]).decode('latin1'); print('MOSMIX',re.findall(r'elementName="(\w+)"',x))
d=json.loads(g('https://api.brightsky.dev/radar?lat=47.6701&lon=11.854&distance=3000&format=plain')[2] or b'{}'); print('radar',list(d))
s,h,d=g('https://api.brightsky.dev/radar?bbox=900,600,910,610&format=plain'); print(s,d[:300])
