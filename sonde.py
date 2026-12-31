import requests,re
r=requests.get('https://maps.dwd.de/geoserver/dwd/wms?service=WMS&version=1.3.0&request=GetCapabilities',timeout=90); t=r.text
print('LIVE',r.status_code,len(t))
for m in re.finditer(r'<Layer[^>]*>\s*<Name>([^<]+)</Name>\s*<Title>([^<]*)</Title>(.*?)</Layer>',t,re.S):
    n=m[1]
    if re.search(r'(?i)radar|niederschlag|RV|precip|snow|schnee|icon',n+m[2]):
        d=re.search(r'<Dimension[^>]*name="time"[^>]*>([^<]*)',m[3]); print('LIVE',n,'|',m[2][:70],'|',(d[1][:60]+' .. '+d[1][-70:]) if d else '')
h=requests.get('https://maps.dwd.de/geoserver/dwd/wms?service=WMS&version=1.1.1&request=GetMap&layers=dwd:Niederschlagsradar&srs=EPSG:3857&bbox=1100000,5900000,1500000,6200000&width=256&height=192&format=image/png&transparent=true',headers={'Origin':'https://alpenexperte.de'},timeout=60)
print('LIVE',h.status_code,h.headers.get('access-control-allow-origin'),h.headers.get('content-type'),len(h.content),h.headers.get('cache-control'))
