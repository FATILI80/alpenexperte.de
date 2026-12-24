import time,urllib.request,datetime as dt,concurrent.futures as cf,math
W='https://view.eumetsat.int/geoserver/'
now=dt.datetime.now(dt.timezone.utc)-dt.timedelta(minutes=30); now=now.replace(minute=now.minute//10*10,second=0,microsecond=0)
def merc(la,lo): return lo*20037508.34/180, math.log(math.tan(math.pi/4+la*math.pi/360))*6378137
x,y=merc(47.4,11.6); r=1222.99 # m/px z7
def u(k,w,h,fmt,l='mtg_fd:rgb_geocolour'):
    t=(now-dt.timedelta(minutes=10*k)).strftime('%Y-%m-%dT%H:%M:00Z'); return W+f'ows?service=WMS&request=GetMap&version=1.3.0&layers={l}&styles=&format={fmt}&transparent=true&crs=EPSG:3857&width={w}&height={h}&time={t}&bbox={x-w*r/2},{y-h*r/2},{x+w*r/2},{y+h*r/2}'
def g(a):
    t=time.time()
    try: q=urllib.request.urlopen(a,timeout=90); b=q.read(); return round(time.time()-t,1),len(b),q.headers.get('content-type'),q.headers.get('cache-control')
    except Exception as e: return round(time.time()-t,1),str(e)[:60]
print('LIVE einzeln',[g(u(k,344,420,'image/png')) for k in (0,1,2)]); print('LIVE nochmal',[g(u(k,344,420,'image/png')) for k in (0,1,2)])
print('LIVE jpeg',[g(u(k,344,420,'image/jpeg')) for k in (3,4)])
print('LIVE gross',[g(u(k,900,900,'image/jpeg')) for k in (5,6)])
for n,ks in ((3,range(7,13)),(6,range(13,19))):
    t=time.time()
    with cf.ThreadPoolExecutor(n) as x_: r_=list(x_.map(lambda k:g(u(k,344,420,'image/jpeg','mtg_fd:rgb_fog')),ks))
    print('LIVE parallel',n,round(time.time()-t,1),r_)
