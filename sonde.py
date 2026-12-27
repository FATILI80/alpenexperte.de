import requests,re,os,html
os.makedirs('daten',exist_ok=True); open('daten/x','w').write('x')
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129 Safari/537.36','Accept-Language':'de-DE,de;q=0.9'}
S=requests.Session(); gesehen={}
def hol(u,merk=True):
    n=re.sub(r'[^a-z0-9]+','_',u.lower().replace('https://',''))[-120:]
    try:
        r=S.get(u,headers=UA,timeout=40)
        if 'pdf' in r.headers.get('content-type','') or u.lower().endswith('.pdf'): open('daten/'+n+'.pdf','wb').write(r.content); print('LIVE',r.status_code,'PDF',len(r.content),u); return '',[]
        t=r.text; ti=re.search(r'<title[^>]*>(.*?)</title>',t,flags=re.S); L=list(dict.fromkeys(html.unescape(x) for x in re.findall(r'href="([^"#]+)"',t)))
        x=re.sub(r'<(script|style|noscript).*?</\1>',' ',t,flags=re.S); x=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x)))
        open('daten/'+n+'.txt','w').write(u+' | '+str(r.status_code)+' | '+r.url+'\n'+x+'\n\nLINKS\n'+'\n'.join(L))
        print('LIVE',r.status_code,len(x),u,('-> '+r.url) if r.url!=u else '','|',(html.unescape(ti[1]).strip()[:60] if ti else '')); return x,L
    except Exception as e: print('LIVE FEHLER',u,type(e).__name__); return '',[]
B='https://www.alpenverein-muenchen-oberland.de'
T=B+'/mitgliederservice/alpine-beratung-dav/tourentipps'
alle=set()
for u in (T,T+'/tour-der-woche',T+'/tourenlisten',T+'/bayerische-voralpen-mitte',B+'/umwelt/mit-bahn-und-bus-in-die-berge/tourentipps-mit-bus-bahn'):
    x,L=hol(u); alle|={l for l in L if re.search(r'tourentipps|uploads/images/[^/]+/[^"]*\.pdf',l)}
W=r'spitzing|rotwand|taubenstein|brecherspitz|bodenschneid|firstalm|jaegerkamp|voralpen-mitte|winter|skitour|schneeschuh'
Z=sorted(l for l in alle if re.search(W,l.lower())); print('LIVE Links gesamt',len(alle),'passend',len(Z))
for l in Z: print('LIVE L',l)
for u in (T+'/bayerische-voralpen-mitte/brecherspitz-westgipfel_skitour',T+'/bayerische-voralpen-mitte/obere-firstalm_winter-bergwanderung'): hol(u)
for u in '''https://www.alpenverein.de/artikel/naturvertraegliche-skitouren-mangfallgebirge_0a714d73-463f-49b8-8415-cd6a96c22d34
https://magazin.alpenverein.de/files/1801-nat-spitzingsee-rotwand-flyer_ol.pdf
https://www.alpenverein-muenchen-oberland.de/uploads/images/M5HWhNeZEOAr4A7jmSqTPQ/jaegerkamp.pdf
https://alpbachtal.at/de/region/a-z/Jausenstation-Erzherzog-Johann-Klause_isd_829350
https://www.alpbachtal.at/en/region/a-z/Jausenstation-Erzherzog-Johann-Klause_isd_829350
https://www.tyrol.com/activities/food/restaurants/jausenstation-erzherzog-johann-klause
https://www.tirol.at/aktivitaeten/kulinarik/gastronomie/jausenstation-erzherzog-johann-klause
https://www.achensee.com/map-detail/jausenstation-erzherzog-johann-klause-122258381/
https://www.tegernsee-schliersee.de/a-taubenstein-ueber-die-alte-skipiste
https://www.tegernsee-schliersee.de/a-vom-stuempfling-ueber-den-gruensee-auf-den-rosskopf
https://www.tegernsee-schliersee.de/a-rotwandhaus
https://www.tegernsee-schliersee.de/a-berggasthof-obere-firstalm
https://www.rotwandhaus.de/Tourentipps
https://www.gindelalm.de/der-weg-zu-uns/
https://www.dalfazalm.at/bergtouren-wanderziele-rofangebirge/
https://www.schliersee.de/winter/
https://lawinenwarndienst.bayern.de/schneelage-messwerte/automatische-messstationen/
https://www.floraweb.de/php/artenhome.php?suchnr=4960'''.split('\n'): hol(u)
q='''[out:json][timeout:90];(
node["natural"="peak"](47.62,11.80,47.71,11.98);
node["natural"="saddle"](47.62,11.80,47.71,11.98);
node["mountain_pass"="yes"](47.62,11.80,47.71,11.98);
nwr["tourism"~"alpine_hut|wilderness_hut"](47.60,11.70,47.76,11.98);
nwr["name"~"Firstalm|Ankel|Schliersberg|Wurzhütte|Albert-Link|Kurvenlift|Rotwandhaus|Taubensteinhaus|Bodenschneidhaus"](47.62,11.80,47.76,11.98);
nwr["name"~"Blaubergalm|Gufferthütte|Tegernseer Hütte|Siebenhütten|Dalfaz|Johann-Klause|Gindelalm|Kreuzbergalm"](47.42,11.60,47.78,11.99););out center tags;'''
r=requests.post('https://overpass-api.de/api/interpreter',data={'data':q},headers={'User-Agent':'alpenexperte.de Datenpruefung/1.0 (+https://alpenexperte.de)'},timeout=120); print('LIVE overpass',r.status_code,len(r.text)); open('daten/osm.json','w').write(r.text)
