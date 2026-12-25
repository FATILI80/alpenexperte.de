import urllib.request,json,time,datetime
def g(u,d=None):
    try: r=urllib.request.urlopen(urllib.request.Request(u,data=json.dumps(d).encode() if d else None,headers={'User-Agent':'Mozilla/5.0','Content-Type':'application/json'}),timeout=60); return r.status,r.read().decode()
    except urllib.error.HTTPError as e: return e.code,e.read().decode()[:120]
B='https://alpenexperte.de'
s,t=g(B+'/'); print('LIVE start',s,'Extra-Service für draußen' in t,'Ich bin Fatih' in t)
s,t=g(B+'/content/warnung/index.html'); print('LIVE seite',s,'w-terrasse' in t); s,t=g(B+'/js/warnung.js?v=20261225b'); print('LIVE js',s,'terrasse' in t)
print('LIVE ohne geraet',g(B+'/api/warnung',{'aktion':'terrasse','an':True,'abo':{'endpoint':'https://x'}}))
n=time.time(); f=lambda x:datetime.datetime.utcfromtimestamp(x).strftime('%Y-%m-%dT%H:%M:%S.000Z')
s,t=g(f"https://api.brightsky.dev/radar?lat=47.6701&lon=11.854&distance=2000&format=plain&date={f(n//300*300-900)}&last_date={f(n+7200)}"); j=json.loads(t); print('LIVE radar',s,len(j['radar']),j['radar'][0]['timestamp'],j['radar'][-1]['timestamp'],j.get('latlon_position'))
time.sleep(200); print('LIVE stand',g(B+'/api/warnung')[1][:130])
