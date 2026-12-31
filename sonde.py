import requests,os,math,re,datetime as d
os.makedirs('daten',exist_ok=True)
R=6378137; mx=lambda l:R*math.radians(l); my=lambda f:R*math.log(math.tan(math.pi/4+math.radians(f)/2))
bb=f'{mx(9.4)},{my(46.35)},{mx(14.6)},{my(49.45)}'
now=d.datetime.now(d.timezone.utc); t0=now.replace(second=0,microsecond=0)-d.timedelta(minutes=now.minute%5)
U='https://maps.dwd.de/geoserver/dwd/wms'
def g(l,t,s=''):
    r=requests.get(U,params=dict(service='WMS',version='1.1.1',request='GetMap',layers='dwd:'+l,styles=s,srs='EPSG:3857',bbox=bb,width=440,height=391,format='image/png',transparent='true',time=t.strftime('%Y-%m-%dT%H:%M:00.000Z')),timeout=60); return r
for m in (0,-5,-10,-120,60,115,120):
    t=t0+d.timedelta(minutes=m); r=g('Radar_rv_product_1x1km_ger',t); print('LIVE',now.strftime('%H:%M'),m,r.status_code,r.headers.get('content-type'),len(r.content),r.elapsed.total_seconds())
    if 'png' in r.headers.get('content-type',''): open(f'daten/r{m}.png','wb').write(r.content)
r=requests.get(U,params=dict(service='WMS',version='1.1.1',request='GetLegendGraphic',layer='dwd:Radar_rv_product_1x1km_ger',format='image/png'),timeout=60); open('daten/leg.png','wb').write(r.content)
r=requests.get(U,params=dict(service='WMS',version='1.1.1',request='GetLegendGraphic',layer='dwd:Radar_rv_product_1x1km_ger',format='application/json'),timeout=60); print('LIVE',r.text[:3000])
r=requests.get(U,params=dict(service='WMS',version='1.3.0',request='GetCapabilities'),timeout=90).text; i=r.find('<Name>Radar_rv_product_1x1km_ger'); print('LIVE',re.sub(r'\s+',' ',r[i:i+3500]))
