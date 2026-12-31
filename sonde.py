import requests,datetime as d,math,time,zlib,base64,numpy as np,os
os.makedirs('daten',exist_ok=True)
a=6378137.;b=6356752.3142451802;e=math.sqrt(1-(b/a)**2)
t=lambda f:math.tan(math.pi/4-f/2)/((1-e*math.sin(f))/(1+e*math.sin(f)))**(e/2)
fc=math.radians(60);mc=math.cos(fc)/math.sqrt(1-(e*math.sin(fc))**2)
def px(lo,la):
    r=a*mc*t(math.radians(la))/t(fc);l=math.radians(lo-10); x=r*math.sin(l)+543196.83521776402; y=-r*math.cos(l)+3622588.8619310018
    return x/1000,-y/1000
for q in ((9.4,49.45),(14.6,49.45),(9.4,46.35),(14.6,46.35),(12,46.35),(11.854,47.6701),(1.4633015102566664,55.86208711),(18.73161645,55.84543856)): print('LIVE',q,px(*q))
P=[px(x,y) for x in np.linspace(9.4,14.6,9) for y in np.linspace(46.35,49.45,9)]; x0=max(0,int(min(p[0] for p in P))-1);x1=min(1099,int(max(p[0] for p in P))+2);y0=int(min(p[1] for p in P))-1;y1=min(1199,int(max(p[1] for p in P))+2); print('LIVE box',y0,x0,y1,x1)
n=d.datetime.now(d.timezone.utc)
for f in ('compressed',):
    s=time.time(); r=requests.get('https://api.brightsky.dev/radar',params=dict(bbox=f'{y0},{x0},{y1},{x1}',format=f,date=(n-d.timedelta(hours=2)).isoformat(),last_date=(n+d.timedelta(hours=2)).isoformat()),timeout=60); print('LIVE',r.status_code,len(r.content),time.time()-s,r.text[:300] if r.status_code!=200 else '')
    j=r.json(); print('LIVE',{k:(v if k!='radar' else len(v)) for k,v in j.items()}); print('LIVE',[x['timestamp'][11:16] for x in j['radar']][::6],j['radar'][0]['source'],len(j['radar'][20]['precipitation_5']))
    z=np.frombuffer(zlib.decompress(base64.b64decode(j['radar'][24]['precipitation_5'])),'<u2'); print('LIVE',z.size,(y1-y0+1)*(x1-x0+1),z.max(),(z>0).mean())
    open('daten/bs.json','w').write(r.text)
# Probe am Punkt
r=requests.get('https://api.brightsky.dev/radar?lat=47.6701&lon=11.854&distance=1000&format=plain',timeout=40).json(); print('LIVE',r['latlon_position'],r['bbox'])
