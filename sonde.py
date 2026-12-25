import urllib.request,gzip,json,tarfile,io,re,datetime as D,struct
def raw(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0','Accept-Encoding':'gzip'}),timeout=90)
for d in ('https://opendata.dwd.de/weather/radar/composite/','https://opendata.dwd.de/weather/radar/composite/rv/'):
    r=raw(d); b=r.read(); b=gzip.decompress(b) if r.headers.get('Content-Encoding')=='gzip' else b
    print('LIVE dir',d,re.findall(r'href="([^"]+)"',b.decode())[-12:])
try:
    b=urllib.request.urlopen('https://opendata.dwd.de/weather/radar/composite/rv/DE1200_RV_LATEST.tar.bz2',timeout=90).read()
    t=tarfile.open(fileobj=io.BytesIO(b)); m=t.getmembers()[0]; x=t.extractfile(m).read(); i=x.index(b'\x03'); print('LIVE kopf',m.name,x[:i][:160])
    import collections
    v=[ (a&0x0fff) for a in struct.unpack('<%dH'%((len(x)-i-1)//2),x[i+1:]) if not a&0x2000]; print('LIVE werte',len(v),'max',max(v),collections.Counter(v).most_common(10))
except Exception as e: print('LIVE rv-fehler',repr(e))
r=raw('https://api.brightsky.dev/openapi.json'); b=r.read(); b=gzip.decompress(b) if r.headers.get('Content-Encoding')=='gzip' else b
s=b.decode()
for k in re.finditer('precipitation_5',s): print('LIVE doku',s[max(0,k.start()-250):k.start()+350].replace('\n',' '))
n=D.datetime.now(D.timezone.utc)
r=raw('https://api.brightsky.dev/radar?lat=51&lon=10&distance=400000&format=plain&date='+n.strftime('%Y-%m-%dT%H:%M:%SZ')+'&last_date='+n.strftime('%Y-%m-%dT%H:%M:%SZ')); 
j=json.loads(gzip.decompress(r.read())); 
for q in j['radar'][:1]: F=[a for z in q['precipitation_5'] for a in z if a is not None]; print('LIVE brightsky ganz',q['timestamp'],q.get('source'),len(F),'max',max(F))
