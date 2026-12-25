import urllib.request,json,time,datetime
f=lambda x,m='.000Z':datetime.datetime.utcfromtimestamp(x).strftime('%Y-%m-%dT%H:%M:%S')+m
n=time.time(); a=n//300*300-900
B='https://api.brightsky.dev/radar?lat=47.6701&lon=11.854&distance=2000&format=plain'
for name,q in {'wie_code':f"&date={f(a)}&last_date={f(n+7200)}",'glatt':f"&date={f(a,'Z')}&last_date={f((n+7200)//300*300,'Z')}",'ohne':'','ohne_dist':None}.items():
    u=B+q if q is not None else B.replace('&distance=2000','')
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60); j=json.loads(r.read())
        R=j['radar']; print('LIVE',name,r.status,len(R),R and R[0]['timestamp'],R and R[-1]['timestamp'],j.get('latlon_position'),R and (len(R[0]['precipitation_5']),len(R[0]['precipitation_5'][0]),R[0]['precipitation_5'][:2]))
    except urllib.error.HTTPError as e: print('LIVE',name,e.code,e.read().decode()[:300])
r=urllib.request.urlopen(urllib.request.Request('https://alpenexperte.de/api/warnung',headers={'User-Agent':'Mozilla/5.0'})); print('LIVE stand',r.read().decode()[:200])
