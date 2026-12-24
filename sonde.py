import urllib.request,os,re,io,json,time,concurrent.futures as cf
os.makedirs('daten/c',exist_ok=True)
UA={'User-Agent':'alpenexperte.de Quellenpruefung'}
def get(u,cap=None,head=None):
    with urllib.request.urlopen(urllib.request.Request(u,headers=dict(UA,**(head or {}))),timeout=120) as r: return r.read(cap) if cap else r.read()
C='https://opendata.dwd.de/climate_environment/CDC/'; R='https://opendata.dwd.de/weather/radar/'
def liste(u):
    s=get(u).decode('utf8','replace'); return re.findall(r'<a href="([^"]+)">[^<]*</a>\s+(\S+ \S+)\s+(\S+)',s)
for k,u in {'snowras':C+'grids_germany/daily/snowras_de/snow_depth/','hostrada_cc':C+'grids_germany/hourly/hostrada/cloud_cover/','hostrada_t':C+'grids_germany/hourly/hostrada/air_temperature_mean/','soil_grass':C+'grids_germany/daily/soil_moisture/grass/','soil_comp':C+'grids_germany/daily/soil_moisture/composite/','hyras_tx':C+'grids_germany/daily/hyras_de/air_temperature_max/','hyras_tn':C+'grids_germany/daily/hyras_de/air_temperature_min/','cth':'https://opendata.dwd.de/weather/satellite/clouds/CTH/','ts':'https://opendata.dwd.de/weather/satellite/clouds/TS/','sid':'https://opendata.dwd.de/weather/satellite/radiation/sid/','fire_w':C+'derived_germany/fire_danger_index/woodland/','catdata':C+'event_catalogues/germany/precipitation/CatRaRE_v2026.01/data/','crowd':'https://opendata.dwd.de/weather/crowdsourcing/warnwetter/','uvi':'https://opendata.dwd.de/climate_environment/health/alerts/','techn_d':C+'derived_germany/techn/daily/','clim_h':C+'derived_germany/climate/hourly/','pheno_spruce':C+'grids_germany/annual/phenology/','ret':C+'grids_germany/return_periods/precipitation/'}.items():
    try: L=liste(u); print('LISTE',k,len(L),L[:3],'...',L[-3:],flush=True)
    except Exception as e: print('LISTE',k,'FEHLER',e)
from pypdf import PdfReader
for k,u in {'snowras':C+'grids_germany/daily/snowras_de/BESCHREIBUNG_SNOWRAS_DE_de.pdf','hostrada':C+'grids_germany/hourly/hostrada/BESCHREIBUNG_gridsgermany_hourly_hostrada_de.pdf','hyras_rr':C+'grids_germany/daily/hyras_de/precipitation/BESCHREIBUNG_HYRAS-DE-PR_V6-1_de.pdf','tmean':C+'grids_germany/annual/air_temperature_mean/BESCHREIBUNG_gridsgermany_annual_air_temperature_mean_de.pdf','snowdays':C+'grids_germany/annual/snowcover_days/BESCHREIBUNG_gridsgermany_annual_snowcover_days_de.pdf','vegbeg':C+'grids_germany/annual/vegetation_begin/BESCHREIBUNG_gridsgermany_annual_vegetation_begin_de.pdf','catrare':C+'event_catalogues/germany/precipitation/CatRaRE_v2026.01/BESCHREIBUNG_CatRaRE_W3_Eta_v2026.01_de.pdf','drought':C+'grids_germany/annual/drought_index/BESCHREIBUNG_gridsgermany_annual_drought_index_de.pdf','soilm':C+'grids_germany/daily/soil_moist/BESCHREIBUNG_gridsgermany_daily_soil_moist_de.pdf','rea_terms':'https://opendata.dwd.de/climate_environment/REA/Nutzungsbedingungen_German.pdf','cloud_h':C+'observations_germany/climate/hourly/cloudiness/BESCHREIBUNG_obsgermany_climate_hourly_cloudiness_de.pdf','rr10':C+'observations_germany/climate/10_minutes/precipitation/BESCHREIBUNG_obsgermany_climate_10min_precipitation_de.pdf'}.items():
    try:
        t='\n'.join(p.extract_text() or '' for p in PdfReader(io.BytesIO(get(u))).pages); open(f'daten/c/pdf_{k}.txt','w').write(t); print('PDF',k,len(t),flush=True)
    except Exception as e: print('PDF',k,'FEHLER',e,flush=True)
# Niederschlagsart am Boden aus dem Radar (HymecNG) an der Alm, heute
import h5py,numpy as np
s=get(R+'composite/hymecng/').decode(); F=re.findall(r'href="(composite_HymecNG_2026122[34]_\d{4}_000-hd5)"',s); print('hymec',len(F),F[-1])
def dump(b):
    h=h5py.File(io.BytesIO(b),'r'); o=[]
    h.visititems(lambda n,x:o.append((n,getattr(x,'shape',None),{a:(v.tolist() if hasattr(v,'tolist') else (v.decode() if isinstance(v,bytes) else str(v)))for a,v in x.attrs.items()})))
    return h,o
h,o=dump(get(R+'composite/hymecng/'+F[-1])); json.dump(o,open('daten/c/hymec_struktur.json','w'),default=str,indent=0)
import pyproj
w=dict(h['where'].attrs); pd=w['projdef']; pd=pd.decode() if isinstance(pd,bytes) else pd; print('projdef',pd,{k:(v.tolist() if hasattr(v,'tolist') else v) for k,v in w.items() if k!='projdef'})
T=pyproj.Transformer.from_crs('EPSG:4326',pyproj.CRS.from_proj4(pd),always_xy=True)
x0,y0=T.transform(float(w['UL_lon']),float(w['UL_lat'])); x,y=T.transform(11.854,47.6701); xs,ys=float(w['xscale']),float(w['yscale']); c,r=int((x-x0)/xs),int((y0-y)/ys); print('Zelle',r,c,float(w['xsize']),float(w['ysize']))
def eins(f):
    try:
        h=h5py.File(io.BytesIO(get(R+'composite/hymecng/'+f)),'r'); d=h['dataset1/data1/data'] if 'dataset1/data1/data' in h else h['dataset1/data1/data']
        a=d[r-3:r+4,c-3:c+4]; return f[19:32],int(a[3,3]),a.tolist()
    except Exception as e: return f[19:32],None,str(e)
with cf.ThreadPoolExecutor(8) as ex: E=list(ex.map(eins,F[::3]))
json.dump(E,open('daten/c/hymec_alm.json','w')); print([(a,b) for a,b,_ in E][-60:])
