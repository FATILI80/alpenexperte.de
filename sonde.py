import urllib.request,urllib.error,urllib.parse,os,time,json,concurrent.futures as cf
os.makedirs('daten/b',exist_ok=True)
UA={'User-Agent':'alpenexperte.de Quellenpruefung (Kontakt: siehe Impressum)'}
D='https://opendata.dwd.de/'; C=D+'climate_environment/CDC/'; R=D+'weather/radar/'; G='https://dataset.api.hub.geosphere.at/v1/'
P={
 'snowras':C+'grids_germany/daily/snowras_de/','snowras_m':C+'grids_germany/monthly/hyras_de/','hyras_rr':C+'grids_germany/daily/hyras_de/precipitation/','hyras_t':C+'grids_germany/daily/hyras_de/air_temperature_mean/','hostrada':C+'grids_germany/hourly/hostrada/','soilm':C+'grids_germany/daily/soil_moisture/','soilm2':C+'grids_germany/daily/soil_moist/','drought':C+'grids_germany/annual/drought_index/','snowdays':C+'grids_germany/annual/snowcover_days/','tmean_a':C+'grids_germany/annual/air_temperature_mean/','vegbeg':C+'grids_germany/annual/vegetation_begin/','pheno_g':C+'grids_germany/annual/phenology/','ret':C+'grids_germany/return_periods/','fire':C+'derived_germany/fire_danger_index/','soil_d':C+'derived_germany/soil/','techn':C+'derived_germany/techn/','climate_d':C+'derived_germany/climate/',
 'hymecng':R+'composite/hymecng/','hg':R+'composite/hg/','vii':R+'composite/vii/','dmax':R+'composite/dmax/','hx':R+'composite/hx/','radolan':R+'radolan/','radvor':R+'radvor/','sat_clouds':D+'weather/satellite/clouds/','sat_rad':D+'weather/satellite/radiation/','webcam':D+'weather/webcam/','crowd':D+'weather/crowdsourcing/','health_f':D+'climate_environment/health/forecasts/','health_a':D+'climate_environment/health/alerts/','health_h':D+'climate_environment/health/historical_alerts/','catrare':C+'event_catalogues/germany/precipitation/CatRaRE_v2026.01/','pheno_w':C+'observations_germany/phenology/annual_reporters/wild/historical/','rr10':C+'observations_germany/climate/10_minutes/precipitation/historical/','cloudh':C+'observations_germany/climate/hourly/cloudiness/historical/','wx_h':C+'observations_germany/climate/hourly/weather_phenomena/historical/','rea_dream':D+'climate_environment/REA/ICON-DREAM-EU/','misc':D+'climate_environment/misc/','sites':R+'sites/',
 'zen_efda':'https://zenodo.org/api/records/21722408','zen_efda_files':'https://zenodo.org/api/records/21722408/files',
 'gan_page':'https://globeatnight.org/maps-data/','baysis_wfs':'https://www.baysis.bayern.de/internet/geodaten/wfs/index.html','baysis_wms':'https://www.baysis.bayern.de/internet/geodaten/wms/index.html',
 'lwf_wks':'https://www.lwf.bayern.de/boden-klima/umweltmonitoring/index.php','bayerncloud':'https://bayerncloud.digital/','unfall1':'https://unfallatlas.statistikportal.de/_opendata2025.html','unfall2':'https://www.opengeodata.nrw.de/produkte/transport_verkehr/unfallatlas/','unfall3':'https://unfallatlas.statistikportal.de/',
 'mvv_gtfs_kopf':'https://www.mvv-muenchen.de/fileadmin/mediapool/developer/opendata/gesamt_gtfs.zip','euclid':'https://www.cosmos.esa.int/web/euclid/euclid-dr1','cobs2':'https://cobs.si/api/comet_list.api','jplfb':'https://ssd-api.jpl.nasa.gov/fireball.api?limit=20&req-loc=true','gmn_m12':'https://globalmeteornetwork.org/data/traj_summary_data/monthly/traj_summary_monthly_202612.txt','ghsl_sdg':'https://human-settlement.emergency.copernicus.eu/','rtsw':'https://services.swpc.noaa.gov/json/rtsw/rtsw_mag_1m.json','noaa_cycle':'https://services.swpc.noaa.gov/json/solar-cycle/predicted-solar-cycle.json','moon':'https://svs.gsfc.nasa.gov/','nasa_iss':'https://eol.jsc.nasa.gov/SearchPhotos/','lgl_bad':'https://www.lgl.bayern.de/gesundheit/hygiene/wasser/badeseen/index.htm','rki':'https://www.rki.de/DE/Themen/Infektionskrankheiten/Infektionskrankheiten-A-Z/F/FSME/fsme-node.html',
 'tirol_wege':'https://data-tiris.opendata.arcgis.com/','lawis':'https://lawis.at/','openaq':'https://api.openaq.org/v3/locations?coordinates=47.67,11.854&radius=25000','nmdb':'https://www.nmdb.eu/nest/draw_graph.php?formchk=1&stations[]=JUNG&output=ascii&tabchoice=revori&dtype=corr_for_efficiency&date_choice=last&last_days=2&yunits=0','eumetnet':'https://eumetnet.eu/','viirs_list':'https://ladsweb.modaps.eosdis.nasa.gov/archive/allData/5200/','sar3':'https://wui.cmsaf.eu/safira/action/viewProduktList?dId=3',
}
def h(k):
    u=P[k]; t=time.time(); cap=40000 if 'zip' in u else 8_000_000
    for v in range(2):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=75) as r: b=r.read(cap); ct=r.headers.get('Content-Type',''); st=r.status; ln=r.headers.get('Content-Length')
            break
        except urllib.error.HTTPError as e: b=e.read(3000); ct=e.headers.get('Content-Type',''); st=e.code; ln=None; break
        except Exception as e:
            if v: return f'LIVE|{k}|FEHLER|{type(e).__name__} {str(e)[:100]}'
    open('daten/b/'+k+'.txt','wb').write(b)
    return f'LIVE|{k}|{st}|{ct[:30]}|{len(b)}|{ln}|{time.time()-t:.1f}s'
with cf.ThreadPoolExecutor(12) as ex:
    for z in ex.map(h,P): print(z,flush=True)
