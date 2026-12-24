import urllib.request,urllib.error,urllib.parse,os,time,json,concurrent.futures as cf
os.makedirs('daten/a',exist_ok=True)
UA={'User-Agent':'alpenexperte.de Quellenpruefung (Kontakt: siehe Impressum)'}
CAP=6_000_000
D='https://opendata.dwd.de/'
G='https://dataset.api.hub.geosphere.at/v1/'
P={
 # DWD
 'dwd_grids':D+'climate_environment/CDC/grids_germany/','dwd_grids_annual':D+'climate_environment/CDC/grids_germany/annual/','dwd_grids_monthly':D+'climate_environment/CDC/grids_germany/monthly/','dwd_grids_daily':D+'climate_environment/CDC/grids_germany/daily/','dwd_grids_hourly':D+'climate_environment/CDC/grids_germany/hourly/','dwd_grids_multi':D+'climate_environment/CDC/grids_germany/multi_annual/',
 'dwd_hyras':D+'climate_environment/CDC/grids_germany/daily/hyras_de/','dwd_obs_hourly':D+'climate_environment/CDC/observations_germany/climate/hourly/','dwd_obs_10min':D+'climate_environment/CDC/observations_germany/climate/10_minutes/','dwd_obs_daily':D+'climate_environment/CDC/observations_germany/climate/daily/','dwd_pheno':D+'climate_environment/CDC/observations_germany/phenology/','dwd_derived':D+'climate_environment/CDC/derived_germany/','dwd_events':D+'climate_environment/CDC/event_catalogues/germany/precipitation/','dwd_rea':D+'climate_environment/REA/','dwd_ce':D+'climate_environment/','dwd_radar':D+'weather/radar/','dwd_konrad':D+'weather/radar/konrad3d/','dwd_meso':D+'weather/radar/mesocyclones/','dwd_comp':D+'weather/radar/composite/','dwd_sat':D+'weather/satellite/','dwd_weather':D+'weather/','dwd_lightning':D+'weather/lightning/','dwd_health':D+'climate_environment/health/',
 'dwd_cloud_stat':D+'climate_environment/CDC/observations_germany/climate/hourly/cloudiness/historical/N_Stundenwerte_Beschreibung_Stationen.txt',
 'dwd_rr_h_stat':D+'climate_environment/CDC/observations_germany/climate/hourly/precipitation/historical/RR_Stundenwerte_Beschreibung_Stationen.txt',
 'dwd_rr_10_stat':D+'climate_environment/CDC/observations_germany/climate/10_minutes/precipitation/historical/zehn_min_rr_Beschreibung_Stationen.txt',
 'dwd_pheno_stat':D+'climate_environment/CDC/observations_germany/phenology/annual_reporters/',
 'dwd_wx_stat':D+'climate_environment/CDC/observations_germany/climate/hourly/weather_phenomena/',
 # GeoSphere
 'geo_datasets':G+'datasets','geo_snow_meta':G+'timeseries/historical/snowgrid_cl-v2-1d-1km/metadata','geo_spart_meta':G+'timeseries/historical/spartacus-v2-1d-1km/metadata','geo_inca_meta':G+'timeseries/historical/inca-v1-1h-1km/metadata',
 'geo_snow_pt':G+'timeseries/historical/snowgrid_cl-v2-1d-1km?parameters=snow_depth&start=2025-11-01&end=2026-04-30&lat_lon=47.6701,11.854&output_format=csv',
 'geo_spart_pt':G+'timeseries/historical/spartacus-v2-1d-1km?parameters=TN,TX,RR,SA&start=2026-06-01&end=2026-06-30&lat_lon=47.6701,11.854&output_format=csv',
 'geo_inca_pt':G+'timeseries/historical/inca-v1-1h-1km?parameters=T2M,RR,GL&start=2026-07-01T00:00&end=2026-07-03T00:00&lat_lon=47.6701,11.854&output_format=csv',
 # Sterne
 'gmn_daily':'https://globalmeteornetwork.org/data/traj_summary_data/daily/','gmn_monthly':'https://globalmeteornetwork.org/data/traj_summary_data/monthly/','gmn_root':'https://globalmeteornetwork.org/data/',
 'gfz_kp':'https://kp.gfz.de/app/files/Kp_ap_Ap_SN_F107_since_1932.txt','gfz_kp_alt':'https://www-app3.gfz-potsdam.de/kp_index/Kp_ap_Ap_SN_F107_since_1932.txt',
 'silso':'https://www.sidc.be/SILSO/INFO/snmtotcsv.php','gan':'https://globeatnight.org/maps-data/','gan2':'https://www.globeatnight.org/maps.php',
 'tess':'https://api.stars4all.eu/photometers','tess2':'https://tess.stars4all.eu/data/','gaia_tab':'https://gea.esac.esa.int/tap-server/tap/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY='+urllib.parse.quote("SELECT table_name FROM tap_schema.tables WHERE table_name LIKE '%gaia_source%'"),
 'jpl_cad':'https://ssd-api.jpl.nasa.gov/cad.api?dist-max=0.05&date-min=2026-12-24&date-max=%2B60&diameter=true&fullname=true','jpl_fireball':'https://ssd-api.jpl.nasa.gov/fireball.api?lat-min=47N&limit=20&req-loc=true','ovation':'https://services.swpc.noaa.gov/json/ovation_aurora_latest.json','fur':'https://imag-data.bgs.ac.uk/GIN_V1/GINServices?Request=GetData&observatoryIagaCode=FUR&dataStartDate=2026-12-22&dataDuration=1&samplesPerDay=minute&Format=json',
 'cobs':'https://cobs.si/api/comet_list.api?cur_comet=1','swpc_mag':'https://services.swpc.noaa.gov/products/solar-wind/mag-2-hour.json','wendelstein':'https://www.wendelstein-observatorium.de/',
 # Wandern/Gravel
 'ldbv':'https://geodaten.bayern.de/opengeodata/','ldbv_dgm1':'https://geodaten.bayern.de/odd/a/dgm/dgm1/meta/metalink/09182.meta4','ldbv_wander':'https://geodaten.bayern.de/opengeodata/OpenDataDetail.html?pn=freizeitwege','unfall':'https://www.opengeodata.nrw.de/produkte/transport_verkehr/unfallatlas/','gtfsde':'https://gtfs.de/de/feeds/','mvv':'https://www.mvv-muenchen.de/fahrplanauskunft/fuer-entwickler/opendata/index.html','baysis':'https://www.baysis.bayern.de/internet/verdat/svz/index.html',
 'lfu_geotop':'https://www.lfu.bayern.de/gdi/wms/geologie/geotope?SERVICE=WMS&REQUEST=GetCapabilities','lfu_georisk':'https://www.lfu.bayern.de/gdi/wms/geologie/georisiken?SERVICE=WMS&REQUEST=GetCapabilities','lfu_gk25':'https://www.lfu.bayern.de/gdi/wms/geologie/dgk25?SERVICE=WMS&REQUEST=GetCapabilities','lfu_gdi':'https://www.lfu.bayern.de/umweltdaten/geodatendienste/index_wms.htm','lfu_download':'https://www.lfu.bayern.de/umweltdaten/geodatendienste/pretty_downloaddienst.htm?dld=geotope',
 # Boden/Luft/Leben
 'usgs_eq':'https://earthquake.usgs.gov/fdsnws/event/1/query?format=text&latitude=47.67&longitude=11.85&maxradiuskm=60&starttime=1900-01-01','emsc_eq':'https://www.seismicportal.eu/fdsnws/event/1/query?lat=47.67&lon=11.85&maxradius=0.5&format=text&limit=2000','bgr_eq':'https://eida.bgr.de/fdsnws/event/1/version','lmu_eq':'https://www.erdbeben-in-bayern.de/','bfs':'https://www.imis.bfs.de/ogc/opendata/ows?service=WFS&version=1.1.0&request=GetFeature&typeName=opendata:odlinfo_odl_1h_latest&outputFormat=application/json','uba':'https://www.umweltbundesamt.de/api/air_data/v3/stations/json?lang=de','luftdaten':'https://data.sensor.community/airrohr/v1/filter/area=47.67,11.85,20','osem':'https://api.opensensemap.org/boxes?near=11.85,47.67&maxDistance=20000&format=json',
 'gbif':'https://api.gbif.org/v1/occurrence/search?geoDistance=47.6701,11.854,5km&limit=0&facet=classKey&facet=datasetKey&facetLimit=40','inat':'https://api.inaturalist.org/v1/observations/species_counts?lat=47.6701&lng=11.854&radius=5&quality_grade=research&per_page=60&locale=de','ufz':'https://files.ufz.de/~drought/','clms_ssm':'https://globalland.vito.be/download/manifest/','hrvpp':'https://phenology.vgt.vito.be/wms?service=WMS&request=GetCapabilities','egms':'https://egms.land.copernicus.eu/','bbd':'https://bodenbewegungsdienst.bgr.de/',
 # NASA/ESA
 'ornl':'https://modis.ornl.gov/rst/api/v1/products','ornl_dates':'https://modis.ornl.gov/rst/api/v1/MCD12Q2/dates?latitude=47.6701&longitude=11.854','pc_coll':'https://planetarycomputer.microsoft.com/api/stac/v1/collections','efda':'https://zenodo.org/api/records/?q=%22European+Forest+Disturbance+Atlas%22&size=10','hansen24':'https://storage.googleapis.com/earthenginepartners-hansen/GFC-2024-v1.12/Hansen_GFC-2024-v1.12_lossyear_50N_010E.tif','hansen25':'https://storage.googleapis.com/earthenginepartners-hansen/GFC-2025-v1.13/Hansen_GFC-2025-v1.13_lossyear_50N_010E.tif','cdse_stac':'https://stac.dataspace.copernicus.eu/v1/collections?limit=500','cmr_swot':'https://cmr.earthdata.nasa.gov/search/granules.json?short_name=SWOT_L2_HR_LakeSP_D&point=11.887,47.663&page_size=20&sort_key=-start_date','cmr_swot2':'https://cmr.earthdata.nasa.gov/search/collections.json?keyword=SWOT_L2_HR_LakeSP&page_size=20','hydrocron':'https://soto.podaac.earthdatacloud.nasa.gov/hydrocron/v1/timeseries?feature=PriorLake&feature_id=2160032352&start_time=2024-01-01T00:00:00Z&end_time=2026-12-01T00:00:00Z&fields=lake_id,time_str,wse&output=csv','cmr_nisar':'https://cmr.earthdata.nasa.gov/search/collections.json?platform=NISAR&page_size=50',
}
def h(k):
    u=P[k]; t=time.time()
    try:
        rq=urllib.request.Request(u,headers=dict(UA,**({'Range':'bytes=0-2000'} if u.endswith('.tif') else {})))
        with urllib.request.urlopen(rq,timeout=60) as r:
            b=r.read(CAP); ct=r.headers.get('Content-Type',''); st=r.status; ln=r.headers.get('Content-Length')
    except urllib.error.HTTPError as e: b=e.read(3000); ct=e.headers.get('Content-Type',''); st=e.code; ln=None
    except Exception as e: return f'LIVE|{k}|FEHLER|{type(e).__name__} {str(e)[:120]}'
    open('daten/a/'+k+'.txt','wb').write(b)
    return f'LIVE|{k}|{st}|{ct[:40]}|{len(b)}|{ln}|{time.time()-t:.1f}s|'+b[:110].decode('utf-8','replace').replace('\n',' ').replace('\r','')
with cf.ThreadPoolExecutor(12) as ex:
    for z in ex.map(h,P): print(z,flush=True)
