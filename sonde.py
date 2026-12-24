import urllib.request,re,io,zipfile,os,json,time,gzip
os.makedirs('daten/n6',exist_ok=True)
UA={'User-Agent':'alpenexperte.de Datenauswertung (Kontakt siehe Impressum)'}
def get(u,t=120,data=None):
    for v in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA,data=data),timeout=t).read()
        except Exception as e: err=e; time.sleep(3)
    raise err
B='https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/daily/more_precip/'
for t in ('historical','recent'):
    for f in re.findall(r'href="([^"]*_(?:04617|00745|02738)_[^"]*\.zip)"',get(B+t+'/').decode()):
        z=zipfile.ZipFile(io.BytesIO(get(B+t+'/'+f)))
        for n in z.namelist():
            if n.startswith('produkt'): open('daten/n6/'+n,'wb').write(z.read(n)); print('LIVE',n,flush=True)
# Namen der Unfallhaeufungen (Overpass, wenige Abfragen)
import urllib.parse
P={'suttenkurve':(47.67176,11.81559),'spitzingstr':(47.68158,11.88988),'sutten2':(47.6562,11.8317),'rottach1':(47.69244,11.77051),'rottach2':(47.70449,11.75968),'rottach3':(47.69833,11.77048),'abwinkl':(47.69599,11.73237),'lenggries':(47.6825,11.57326),'alm':(47.6682,11.8636)}
for k,(a,b) in P.items():
    q=f'[out:json][timeout:60];(way(around:35,{a},{b})[highway];node(around:600,{a},{b})[natural=peak];node(around:700,{a},{b})[place];node(around:500,{a},{b})[tourism=alpine_hut];node(around:500,{a},{b})[amenity=restaurant];);out tags center 40;'
    for v in range(4):
        try:
            j=json.loads(get('https://overpass-api.de/api/interpreter',90,urllib.parse.urlencode({'data':q}).encode())); print('LIVE',k,[(e['tags'].get('name'),e['tags'].get('ref'),e['tags'].get('highway') or e['tags'].get('place') or e['tags'].get('tourism') or e['tags'].get('amenity'),e['tags'].get('surface'),e['tags'].get('incline')) for e in j['elements'] if 'tags' in e][:14],flush=True); break
        except Exception as e: print('LIVE',k,repr(e)[:100]); time.sleep(20)
    time.sleep(4)
