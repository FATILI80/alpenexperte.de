import requests,re
U={'User-Agent':'alpenexperte.de Datenpruefung/1.0 (+https://alpenexperte.de)'}
r=requests.post('https://overpass-api.de/api/interpreter',data={'data':'[out:json][timeout:60];(nwr["name"~"Aueralm"](47.68,11.62,47.74,11.76););out center tags;'},headers=U,timeout=90)
print('LIVE overpass',r.status_code)
for e in r.json().get('elements',[]):
    c=e.get('center',e); print('LIVE',e['type'],e['id'],c.get('lat'),c.get('lon'),{k:v for k,v in e['tags'].items() if k in('name','ele','tourism','amenity','website','phone','contact:phone','natural')})
for u in ('https://www.tegernsee.com/pois/aueralm','https://www.aueralm.de/','https://aueralm.de/','https://www.tegernsee-schliersee.de/a-spitzingsee-rundweg','https://www.tegernsee-schliersee.de/a-rund-um-den-spitzingsee','https://www.openstreetmap.org/way/90235478','https://www.tegernsee.com/gastronomie','https://voibos.rechenraum.com/','https://www.rotwandhaus.de/Aufstieg','https://lyra-alm.de/','https://www.lyra-alm.de/'):
    try:
        r=requests.get(u,headers={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129 Safari/537.36','Accept-Language':'de'},timeout=30); t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style).*?</\1>','',r.text,flags=re.S)))
        print('LIVE',r.status_code,u,r.url,len(t)); 
        for m in list(re.finditer(r'1[.,]?2[56]\d ?m|Kinderwagen|Ruhetag|Öffnungszeiten|geöffnet',t))[:7]: print('LIVE     …',t[max(0,m.start()-90):m.end()+150])
    except Exception as e: print('LIVE FEHLER',u,type(e).__name__,str(e)[:90])
