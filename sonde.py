import urllib.request,json
def g(u): return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}),timeout=40).read())
for q in ('dwd_station_id=04617&date=2026-12-31T08:00:00Z&last_date=2026-12-31T18:00:00Z','dwd_station_id=04617&date=2026-12-20T08:00:00Z&last_date=2026-12-20T12:00:00Z'):
    d=g('https://api.brightsky.dev/weather?'+q); S={s['id']:(s['observation_type'],s['dwd_station_id'],s['station_name']) for s in d['sources']}
    print('LIVE',S)
    for w in d['weather']: print('LIVE',w['timestamp'][5:16],w['precipitation'],S[w['source_id']][0],w.get('fallback_source_ids',{}).get('precipitation'))
f=g('https://alpenexperte.de/api/firstalm?x=99'); print('LIVE keys',list(f)); 
