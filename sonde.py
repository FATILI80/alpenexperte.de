import requests,re,os,html,time
os.makedirs('daten',exist_ok=True); open('daten/x','w').write('x')
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129 Safari/537.36','Accept-Language':'de-DE,de;q=0.9'}
EU={'User-Agent':'alpenexperte.de Datenpruefung/1.0 (+https://alpenexperte.de)'}
def hol(u,n):
    try:
        r=requests.get(u,headers=UA,timeout=40); t=r.text; ti=re.search(r'<title[^>]*>(.*?)</title>',t,flags=re.S)
        x=re.sub(r'<(script|style|noscript).*?</\1>',' ',t,flags=re.S); x=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x))); L=list(dict.fromkeys(html.unescape(l) for l in re.findall(r'href="([^"#]+)"',t)))
        open('daten/'+n+'.txt','w').write(u+' | '+str(r.status_code)+' | '+r.url+'\n'+x+'\n\nLINKS\n'+'\n'.join(L))
        print('LIVE',r.status_code,len(x),u,('-> '+r.url) if r.url!=u else '','|',(html.unescape(ti[1]).strip()[:70] if ti else '')); return L
    except Exception as e: print('LIVE FEHLER',u,type(e).__name__); return []
L=hol('https://www.alpenverein-prien.de/','prien'); print('LIVE prien',[l for l in L if re.search('huett|hütt',l.lower())][:12])
for u,n in (('https://www.priener-huette.de/','priener1'),('https://www.prienerhuette.com/','priener2'),('https://prienerhuette.de/','priener3'),('https://www.alpenverein-prien.de/huetten/priener-huette','priener4'),('https://www.gufferthuette.at/aufstieg','guff_auf'),('https://www.gufferthuette.at/aufstieg/','guff_auf2'),('https://servus-schliersee.de/?p=6657','servus_ankel'),
  ('https://www.alpenverein.de/artikel/geoeffnete-hutten-im-winter_3d09094b-2404-40fb-86d5-13368d4da39a','dav_winter'),('https://www.tegernsee-schliersee.de/a-gindelalm-1','gin1'),('https://www.tegernsee-schliersee.de/a-gindelalm-2','gin2'),('https://www.tegernsee-schliersee.de/a-gindelalm-3','gin3'),
  ('https://www.lukas-alm.de/','lukas'),('https://www.tegernsee.com/gastronomie/lukasalm','lukas_tt'),('https://www.erfurterhuette.at/ueber-uns/','erf'),('https://www.alpenverein.de/huettensuche','hs')): hol(u,n)
for n,lo,la in (('Blaubergalm',11.73696,47.58733),('Blaubergalm 2',11.73754,47.58697),('Erzherzog-Johann-Klause',11.88812,47.5814),('Gufferthütte',11.79944,47.58155),('Dalfazalm',11.7416,47.44991)):
    try: r=requests.get('https://voibos.rechenraum.com/voibos/voibos',params={'name':'hoehenservice','Koordinate':f'{lo},{la}','CRS':'4326'},headers=EU,timeout=40); print('LIVE HOEHE',n,re.sub(r'\s+',' ',r.text)[:260])
    except Exception as e: print('LIVE HOEHE !!',n,type(e).__name__)
def br(n,pkt,profil='hiking-mountain'):
    l='|'.join(f'{b},{a}' for a,b in pkt)
    for v in range(5):
        try:
            r=requests.get('https://brouter.de/brouter',params={'lonlats':l,'profile':profil,'alternativeidx':0,'format':'geojson'},headers=EU,timeout=90); p=r.json()['features'][0]['properties']; open(f'daten/br_{n}.geojson','w').write(r.text); print('LIVE BR',n,p['track-length'],'m',p['filtered ascend'],'Hm, netto',p['plain-ascend']); return
        except Exception as x: time.sleep(8)
    print('LIVE BR !!',n)
br('kaiserhaus_ejk',[(47.5237,11.8989),(47.5814,11.88812)],'trekking')
br('duernbach_ankelalm',[(47.7002,11.8655),(47.68384,11.86895)])
br('bahnhof_ankelalm',[(47.70626,11.87338),(47.68384,11.86895)])
br('siebenhuetten_blauberg',[(47.62256,11.73427),(47.61104,11.74406),(47.58733,11.73696)])
q='[out:json][timeout:60];(nwr["name"~"Kaiserhaus"](47.50,11.85,47.56,11.95);nwr["amenity"="parking"](47.697,11.860,47.704,11.872););out center tags;'
r=requests.post('https://overpass-api.de/api/interpreter',data={'data':q},headers=EU,timeout=90)
for e in r.json().get('elements',[]): c=e.get('center',e); print('LIVE OSM',e['type'],e['id'],round(c.get('lat',0),5),round(c.get('lon',0),5),{k:v for k,v in e['tags'].items() if k in('name','amenity','tourism','fee','access')})
