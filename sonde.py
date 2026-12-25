import urllib.request,re,json
def g(u,n=None):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60); b=r.read(); return r.status,dict(r.headers),b
    except Exception as e: return 0,{},str(e).encode()
for u in ['https://opendata.dwd.de/weather/radar/konrad3d/','https://opendata.dwd.de/weather/radar/composite/','https://opendata.dwd.de/weather/radar/composite/rv/','https://opendata.dwd.de/weather/alerts/cap/','https://opendata.dwd.de/weather/nowcast_mos/','https://opendata.dwd.de/weather/nowcasts/']:
    s,h,b=g(u); t=re.findall(r'href="([^"]+)"',b.decode('utf8','replace')); print('LIVE',u,s,len(t),t[:4],t[-4:])
s,h,b=g('https://opendata.dwd.de/weather/radar/konrad3d/'); f=[x for x in re.findall(r'href="([^"]+)"',b.decode()) if 'KONRAD' in x.upper()]
if f:
    s,h,b=g('https://opendata.dwd.de/weather/radar/konrad3d/'+f[-1]); print('LIVE konrad',f[-1],s,len(b),b[:4]); 
    import gzip,bz2
    if b[:2]==b'\x1f\x8b': b=gzip.decompress(b)
    if b[:2]==b'BZ': b=bz2.decompress(b)
    for z in b.decode('utf8','replace')[:7000].splitlines(): print('LIVE K',z[:220])
q='https://maps.dwd.de/geoserver/dwd/ows?service=WFS&version=2.0.0&request=GetFeature&typeName=dwd:Warnungen_Gemeinden&outputFormat=application/json&srsName=EPSG:4326&CQL_FILTER='
import urllib.parse
s,h,b=g(q+urllib.parse.quote("INTERSECTS(THE_GEOM,POINT(47.6701 11.854))")); print('LIVE W1',s,b[:300])
s,h,b=g(q+urllib.parse.quote("NAME='Schliersee'")); print('LIVE W2',s,b[:300])
s,h,b=g(q.split('&CQL')[0]+'&count=1'); print('LIVE W3',s,re.sub(rb'"coordinates":.*?\]\]\]\]?',b'',b)[-2500:])
