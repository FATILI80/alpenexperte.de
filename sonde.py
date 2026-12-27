import requests,json,re,time,io,zipfile,math
H={'User-Agent':'Mozilla/5.0 (alpenexperte.de, Datenpruefung)','Accept-Language':'de'}
def g(u,q=False,**k):
    try:
        t=time.time(); r=requests.get(u,headers=H,timeout=90,**k)
        if not q: print('LIVE ##',r.status_code,len(r.content),r.headers.get('last-modified'),u[:160],f'{time.time()-t:.1f}s')
        return r
    except Exception as e: print('LIVE ##',u[:120],repr(e)[:100])
km=lambda lo,la:math.hypot((lo-11.8544)*74.9,(la-47.6701)*111.2)
# 1 Pegel an Flüssen in der Gegend
r=g('https://www.gkd.bayern.de/de/fluesse/abfluss/bayern/tabellen')
if r is not None and r.ok:
    L=sorted(set(re.findall(r'href="(https://www\.gkd\.bayern\.de/de/fluesse/abfluss/[a-z_]+/([a-z0-9-]+-\d+))',r.text)))
    print('LIVE Pegel gesamt',len(L)); W=[x[1] for x in L if re.search(r'schliers|miesbach|leitzach|stauden|erb-|valepp|rottach|oberach|gmund|muehlthal|valley|schmerold|rosenheim|feldolling|bayrischzell|fischbachau|hundham|weissach|kreuth|louisenthal|schlierach|mangfall|tegernsee|brannenburg',x[1])]; print('LIVE',W)
# 2 Phänologie
r=g('https://opendata.dwd.de/climate_environment/CDC/help/PH_Beschreibung_Phaenologie_Stationen_Jahresmelder.txt')
if r is not None and r.ok:
    r.encoding='latin1'; Z=[z.split(';') for z in r.text.split('\n')]; print('LIVE',Z[0]); S=[]
    for z in Z[1:]:
        try: S.append((km(float(z[3]),float(z[2])),z))
        except Exception: pass
    for d,z in sorted(S,key=lambda x:x[0])[:14]: print('LIVE PH',round(d,1),[x.strip() for x in z[:13]])
r=g('https://opendata.dwd.de/climate_environment/CDC/observations_germany/phenology/annual_reporters/wild/historical/'); 
if r is not None: print('LIVE',re.findall(r'href="([^"]+)"',r.text)[:60])
# 3 KOSTRA
for u in ['https://opendata.dwd.de/climate_environment/CDC/grids_germany/return_periods/precipitation/KOSTRA/','https://opendata.dwd.de/climate_environment/CDC/grids_germany/return_periods/precipitation/KOSTRA/KOSTRA_DWD_2020/','https://opendata.dwd.de/climate_environment/CDC/grids_germany/return_periods/precipitation/KOSTRA/KOSTRA_DWD_2020/asc/']:
    r=g(u); 
    if r is not None and r.ok: print('LIVE',re.findall(r'href="([^"]+)"',r.text)[:14])
# 4 GeoSphere Stationen
r=g('https://dataset.api.hub.geosphere.at/v1/station/historical/klima-v2-1h/metadata')
if r is not None and r.ok:
    j=r.json(); 
    for s in j['stations']:
        if re.search('PATSCHERK|INNSBRUCK|BRENNER|KUFSTEIN|ACHENKIRCH|STEINBERG|JENBACH|RATTENBERG',s['name'].upper()): print('LIVE GS',s['id'],s['name'],s['altitude'],s['valid_from'][:10],s['valid_to'][:10])
    print('LIVE',[ (p['name'],p.get('unit')) for p in j['parameters'] if not p['name'].endswith('_flag')][:60])
# 5 Bozen
r=g('http://daten.buergernetz.bz.it/services/meteo/v1/sensors?station_code=83200MS'); 
if r is not None and r.ok: print('LIVE',[ (x['TYPE'],x['DESC_D'],x['UNIT']) for x in r.json()])
r=g('http://daten.buergernetz.bz.it/services/meteo/v1/timeseries?station_code=83200MS&sensor_code=LD.RED&date_from=199501010000&date_to=199501030000')
if r is not None and r.ok: print('LIVE Bozen 1995',r.text[:200])
r=g('http://daten.buergernetz.bz.it/services/meteo/v1/timeseries?station_code=83200MS&sensor_code=LD.RED&date_from=201001010000&date_to=201001020000')
if r is not None and r.ok: print('LIVE Bozen 2010',r.text[:200])
# 6 CO2
r=g('https://gml.noaa.gov/aftp/data/trace_gases/co2/flask/surface/txt/co2_hpb_surface-flask_1_ccgg_month.txt')
if r is not None and r.ok: L=r.text.strip().split('\n'); print('LIVE',L[-1],'| erste',[l for l in L if not l.startswith('#')][0]); print('LIVE',[l for l in L if 'usage' in l.lower() or 'licen' in l.lower()][:4])
# 7 CelesTrak aktiv
r=g('https://celestrak.org/NORAD/elements/gp.php?GROUP=active&FORMAT=json')
if r is not None and r.ok:
    j=r.json(); print('LIVE aktiv',len(j),'Starlink',sum(o['OBJECT_NAME'].startswith('STARLINK') for o in j)); import collections; print('LIVE',collections.Counter(re.split(r'[-\s(]',o['OBJECT_NAME'])[0] for o in j).most_common(18))
# 8 BfS Tageswerte
for k in ('091821242','091821141'):
    r=g(f'https://www.imis.bfs.de/ogc/opendata/ows?service=WFS&version=1.1.0&request=GetFeature&typeName=opendata:odlinfo_timeseries_odl_24h&outputFormat=application/json&viewparams=kenn:{k}&sortBy=end_measure%2BA')
    if r is not None and r.ok: F=r.json()['features']; print('LIVE ODL24',k,len(F),F[0]['properties'] if F else '',F[-1]['properties'] if F else '')
