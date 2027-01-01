import urllib.request,urllib.parse,json,os,math
UA={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}
os.makedirs('daten',exist_ok=True)
def g(u,d=None): return urllib.request.urlopen(urllib.request.Request(u,data=d,headers=UA),timeout=180).read()
t=json.loads(g('https://tiles.mapterhorn.com/tilejson.json')); print('LIVE',json.dumps(t)[:500]); T=t['tiles'][0]
S,W,N,E=47.640,11.825,47.700,11.915
Z=13
def xy(lat,lon,z): n=2**z; return int((lon+180)/360*n), int((1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n)
x0,y0=xy(N,W,Z); x1,y1=xy(S,E,Z); print('LIVE',x0,x1,y0,y1)
for x in range(x0,x1+1):
    for y in range(y0,y1+1):
        b=g(T.replace('{z}',str(Z)).replace('{x}',str(x)).replace('{y}',str(y))); open(f'daten/t_{Z}_{x}_{y}.webp','wb').write(b); print('LIVE',x,y,len(b))
q=f'''[out:json][timeout:170];(way["natural"="water"]({S},{W},{N},{E});relation["natural"="water"]({S},{W},{N},{E});way["natural"~"wood|scrub"]({S},{W},{N},{E});way["landuse"="forest"]({S},{W},{N},{E});relation["landuse"="forest"]({S},{W},{N},{E});relation["natural"="wood"]({S},{W},{N},{E});way["building"]({S},{W},{N},{E});way["highway"]({S},{W},{N},{E});way["aerialway"]({S},{W},{N},{E});node["natural"="peak"]({S},{W},{N},{E});node["highway"="bus_stop"]({S},{W},{N},{E}););out geom tags;'''
for s in ('https://overpass-api.de/api/interpreter','https://overpass.kumi.systems/api/interpreter','https://overpass.private.coffee/api/interpreter'):
    try:
        b=g(s,urllib.parse.urlencode({'data':q}).encode()); j=json.loads(b); json.dump(j,open('daten/osm.json','w')); print('LIVE osm',len(j['elements']),len(b)); break
    except Exception as e: print('LIVE X',s,e)
