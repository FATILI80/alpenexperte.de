import urllib.request as u,json,datetime as dt
g=lambda x:json.loads(u.urlopen(u.Request(x,headers={'User-Agent':'alpenexperte.de'}),timeout=60).read())
for w in ['Z931','Z932','P966']:
    j=g(f'https://api.brightsky.dev/weather?wmo_station_id={w}&date=2026-12-25');
    for s in j['sources']: print('LIVE',w,s['observation_type'],s['station_name'],s['height'],s['lat'],s['lon'])
