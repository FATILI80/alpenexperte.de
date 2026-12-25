import urllib.request,re,datetime,json
def g(u):
    r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=90); return r.read()
print('LIVE jetzt',datetime.datetime.now(datetime.timezone.utc))
x=g('https://view.eumetsat.int/geoserver/wms?service=WMS&version=1.3.0&request=GetCapabilities').decode('utf8','replace')
for m in re.finditer(r'<Layer[^>]*queryable[^>]*>.*?</Layer>',x,re.S):
    b=m.group(0); n=re.search('<Name>(.*?)</Name>',b)
    if n and 'mtg' in n[1].lower():
        d=re.search(r'<Dimension name="time"[^>]*default="([^"]*)"[^>]*>(.{0,0})',b); print('LIVE L',n[1],d and d[1], re.search('<Title>(.*?)</Title>',b)[1])
R='https://raw.githubusercontent.com/FATILI80/alpenexperte.de/'
for b,f in [('messlog','messlog.csv'),('messlog','dwdlog.csv')]:
    t=g(R+b+'/'+f).decode().strip().splitlines(); print('LIVE',f,len(t),t[-1][:120])
