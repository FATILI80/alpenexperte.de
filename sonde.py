import urllib.request,gzip,json,datetime as D,collections
def g(u):
    r=urllib.request.urlopen(urllib.request.Request(u,headers={'Accept-Encoding':'gzip','User-Agent':'Mozilla/5.0'}),timeout=90); b=r.read()
    return json.loads(gzip.decompress(b) if r.headers.get('Content-Encoding')=='gzip' else b)
n=D.datetime.now(D.timezone.utc); f=lambda t:t.strftime('%Y-%m-%dT%H:%M:%SZ')
j=g(f'https://api.brightsky.dev/radar?lat=47.6701&lon=11.854&distance=2000&format=plain&date={f(n-D.timedelta(hours=12))}&last_date={f(n)}')
h=collections.OrderedDict()
for r in j['radar']:
    k=r['timestamp'][:13]; h.setdefault(k,[0,0,0]); v=r['precipitation_5'][2][2]; h[k][0]+=v/100; h[k][1]+=1; h[k][2]=max(h[k][2],v)
for k,v in h.items(): print('LIVE radar h',k,round(v[0],2),'mm',v[1],'max5',v[2])
j=g('https://api.brightsky.dev/radar?lat=47.6701&lon=11.854&distance=60000&format=plain'); P=j['radar'][0]['precipitation_5']; F=[x for z in P for x in z]; print('LIVE 60km',j['radar'][0]['timestamp'],len(P),collections.Counter(F).most_common(12),'max',max(F))
w=g(f'https://api.brightsky.dev/weather?lat=47.6701&lon=11.854&date={f(n-D.timedelta(hours=12))}&last_date={f(n)}&max_dist=40000')
S={s['id']:(s['station_name'],round(s['distance']/1000)) for s in w['sources']}
for r in w['weather']: print('LIVE station',r['timestamp'][:13],r['precipitation'],r['condition'],S.get((r.get('fallback_source_ids') or {}).get('precipitation',r['source_id'])),r['temperature'])
a=g('https://api.brightsky.dev/alerts?lat=47.6701&lon=11.854')['alerts']
for x in a: print('LIVE alarm',x['headline_de'],x['onset'],x['expires'],x['description_de'][:300])
