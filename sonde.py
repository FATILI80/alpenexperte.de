import re,urllib.request,os,time,json,resource
os.makedirs('daten',exist_ok=True); open('daten/ok.txt','w').write('ok')
U='https://opendata.dwd.de/climate_environment/CDC/grids_germany/hourly/hostrada/cloud_cover/'
t=urllib.request.urlopen(U,timeout=60).read().decode(); Z=re.findall(r'href="(clt_[^"]+\.nc)">[^<]*</a>\s+(\S+ \S+)\s+(\d+)',t); print('LIVE Dateien',len(Z),Z[0],Z[-1],'Summe GB',round(sum(int(z[2]) for z in Z)/1e9,1),flush=True)
t0=time.time(); f=Z[-2][0]; b=urllib.request.urlopen(U+f,timeout=300).read(); print('LIVE Laden',f,len(b)/1e6,'MB',round(time.time()-t0,1),'s',flush=True)
import netCDF4,numpy as np
t0=time.time(); d=netCDF4.Dataset('x',memory=b); la=d['lat'][:];lo=d['lon'][:]; j,k=np.unravel_index(np.argmin((la-47.6701)**2+((lo-11.854)*.673)**2),la.shape); v=d['clt']; v.set_auto_mask(False); x=[float(v[i,j,k]) for i in range(0,v.shape[0])]; print('LIVE Punkt',j,k,len(x),x[:24],round(time.time()-t0,1),'s','RSS MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,flush=True)
# MODIS: Fehler anzeigen
import rasterio
os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',CPL_VSIL_CURL_ALLOWED_EXTENSIONS='.tif')
API='https://planetarycomputer.microsoft.com/api/stac/v1/search'
body={'collections':['modis-10A1-061'],'bbox':[11.85,47.66,11.86,47.68],'datetime':'2026-03-01T00:00:00Z/2026-03-04T23:59:59Z','limit':10}
d=json.load(urllib.request.urlopen(urllib.request.Request(API,data=json.dumps(body).encode(),headers={'Content-Type':'application/json'}),timeout=60)); print('LIVE STAC',len(d['features']),[(f['id'],list(f['assets'])[:9]) for f in d['features'][:2]],flush=True)
f=d['features'][0]; h=f['assets']['NDSI_Snow_Cover']['href']; print('LIVE href',h)
for art in ('modis-10A1-061','modiseuwest/modis-061-cogs'):
    try:
        k=json.load(urllib.request.urlopen('https://planetarycomputer.microsoft.com/api/sas/v1/token/'+art,timeout=60)); print('LIVE token',art,str(k)[:120])
        with rasterio.open(h+'?'+k['token']) as ds: print('LIVE offen',ds.shape,ds.crs.to_string()[:60],ds.transform[:6],ds.nodata)
        break
    except Exception as e: print('LIVE',art,repr(e)[:300])
try:
    s=json.load(urllib.request.urlopen('https://planetarycomputer.microsoft.com/api/sas/v1/sign?href='+h,timeout=60)); print('LIVE sign',s['href'][:160])
    with rasterio.open(s['href']) as ds: print('LIVE offen2',ds.shape)
except Exception as e: print('LIVE sign',repr(e)[:300])
