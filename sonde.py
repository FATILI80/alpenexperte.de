import urllib.request,re,json,bz2,time
def g(u,b=False,t=40):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'alpenexperte.de sonde'}),timeout=t);d=r.read();return d if b else d.decode('utf8','replace')
    except Exception as e: return b'' if b else 'ERR %s'%e
B='https://opendata.dwd.de/weather/'
def ls(u): return re.findall(r'href="([^"?][^"]*)"',g(u))
for u in ['','nwp/','nwp/icon-d2/grib/','nwp/icon-d2/grib/09/','nwp/icon-eu/grib/09/','nwp/icon-d2-ruc/grib/','radar/','radar/composite/','alerts/']:
    print('##',u,' '.join(ls(B+u))[:3500])
for p in ['snowlmt','h_snow','cape_ml','tot_prec','vmax_10m','t_2m','ww','hzerocl']:
    l=ls(B+f'nwp/icon-d2/grib/09/{p}/'); r=[x for x in l if 'regular' in x]
    print('D2',p,len(l),len(r),r[:2],r[-1:])
    l=ls(B+f'nwp/icon-eu/grib/09/{p}/'); r=[x for x in l if 'regular' in x]
    print('EU',p,len(l),len(r),r[:1],r[-1:])
H='https://opendata.dwd.de/climate_environment/health/'
for u in ['','alerts/','forecasts/']: print('##H',u,' '.join(ls(H+u)))
j=g(H+'alerts/uvi.json'); print(j[:900]); 
try: print([c['city'] for c in json.loads(j)['content']])
except Exception as e: print(e)
j=g(H+'alerts/s31fg.json')
try:
    for c in json.loads(j)['content']:
        if c['region_id'] in (120,121,122,123,124): print(json.dumps(c,ensure_ascii=False)[:700])
except Exception as e: print(e)
for q in ['weather?wmo_station_id=P966&date=2026-12-24&last_date=2027-01-03','weather?wmo_station_id=Z931&date=2026-12-24&last_date=2026-12-24','radar?lat=47.6701&lon=11.854&distance=5000&format=plain','alerts?lat=47.6701&lon=11.854','sources?lat=47.6701&lon=11.854&max_dist=30000']:
    print('##BS',q); print(g('https://api.brightsky.dev/'+q)[:5000 if 'sources' in q else 1300])
print('## MOSMIX raw', ls(B+'local_forecasts/mos/MOSMIX_L/single_stations/P966/kml/')[-3:])
