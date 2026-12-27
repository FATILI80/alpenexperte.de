import requests,re,os,html,json,time,gzip
os.makedirs('daten',exist_ok=True)
S=requests.Session(); S.headers.update({'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/143 Safari/537.36','Accept-Language':'de'})
def text(h):
    h=re.sub(r'(?s)<!--.*?-->',' ',h); h=re.sub(r'(?s)<(script|style|noscript|svg).*?</\1>',' ',h); h=re.sub(r'(?i)<(br|/p|/li|/h\d|/tr|/div|/td|/dt|/dd)[^>]*>','\n',h)
    t=html.unescape(re.sub(r'<[^>]+>',' ',h)); t=re.sub(r'[ \t\xa0]+',' ',t); return re.sub(r'\n\s*\n+','\n',t)
def hol(u,n=None,leise=False):
    try: r=S.get(u,timeout=35)
    except Exception as e: print('LIVE !!',u,type(e).__name__); return ''
    n=n or re.sub(r'[^a-z0-9]+','_',u.split('//')[1].lower())[:95]
    if 'pdf' in r.headers.get('content-type',''): open('daten/'+n+'.pdf','wb').write(r.content); print('LIVE pdf',r.status_code,len(r.content),u); return ''
    r.encoding=r.encoding if r.encoding and r.encoding.lower()!='iso-8859-1' else r.apparent_encoding
    open('daten/'+n+'.txt','w').write(u+' | '+str(r.status_code)+' | '+r.url+'\n'+text(r.text)); 
    if not leise: print('LIVE',r.status_code,len(r.text),u)
    return r.text
def karte(u,t=0):
    try: r=S.get(u,timeout=40)
    except Exception: return []
    b=r.content
    if u.endswith('.gz'):
        try: b=gzip.decompress(b)
        except Exception: pass
    s=b.decode('utf8','replace'); L=[html.unescape(x) for x in re.findall(r'<loc>\s*([^<]+?)\s*</loc>',s)]
    if '<sitemapindex' in s[:3000] and t<2: return [y for x in L[:80] for y in karte(x,t+1)]
    return L
def karten(d):
    r=S.get(d+'/robots.txt',timeout=30); sm=re.findall(r'(?im)^sitemap:\s*(\S+)',r.text) if r.ok else []; A=[]
    for x in (sm or [d+'/sitemap.xml'])[:8]: A+=karte(x)
    return sorted(set(A))
HM=re.compile(r'alm(?!anach)|huette|haus|gasthof|valepp|klause|rodel|spitzingsee|barrierefrei|kinderwagen',re.I)
for d in ('https://www.tegernsee-schliersee.de','https://www.schliersee.de','https://www.bayrischzell.de','https://www.fischbachau.de'):
    try: A=karten(d)
    except Exception as e: print('LIVE !!',d,type(e).__name__); continue
    T=[x for x in A if re.search(r'firstalm|maxlrain|freudenreich|ankel|huberspitz|wendelstein(haus|alm)|mitteralm|waller|kesselalm|siebenh|koenigs|lukas|moni|aueralm|hirschberg|rotwandhaus|taubenstein|schoenfeld|wurzh|forsthaus|gindel|schliersbergalm|barrierefrei|kinderwagen|valepper|rund-um-den-spitz|albert-link|klause',x,re.I)]
    print('LIVE Karte',d,len(A),len(T)); 
    for x in T[:70]: print('LIVE   ',x)
A=karten('https://www.tegernsee.com'); T=[x for x in A if re.search(r'/gastronomie/.*(alm|h(ue|u)tte|haus|siebenh|berggast)',x) and '/en/' not in x]; print('LIVE Karte tegernsee.com',len(A),len(T))
for x in T[:60]: print('LIVE   ',x)
for x in T: 
    if re.search(r'aueralm|moni|lukas|schwaiger|siebenh|koenigs|hirschberg|wallbergmoos|buchstein|bodenschneid|kreuzberg',x): hol(x)
for u in ('https://www.rotwandhaus.de','https://www.alte-wurzhuette.de','https://www.forsthausvalepp.de','https://www.schliersbergalm.de/offnungszeiten.html','https://www.gindelalm.de','https://www.almbad.de','https://www.wendelsteinbahn.de','https://www.walleralm.de','https://www.aueralm.de','https://www.moni-alm.de','https://www.siebenhuetten.de','https://www.lenggrieserhuette.de','https://www.brauneckgipfelhaus.de','https://www.gufferthuette.at','https://www.gufferthuette.com','https://www.erfurterhuette.at','https://www.dalfazalm.at','https://www.bayreuther-huette.de','https://www.ruebezahlalm.at','https://www.prienerhuette.de','https://www.hochrieshuette.de','https://www.hochries.de','https://www.tutzinger-huette.de','https://www.berggasthof-rofan.com','https://www.erzherzogjohannklause.at','https://www.maxlraineralm.de','https://www.obere-maxlraineralm.de','https://www.hirschberghaus.de','https://www.blaubergalm.at','https://www.mitteralm.de','https://www.baspo.admin.ch/dam/de/sd-web/qKSxeWIiXYZa/sac-berg-und-alpinwanderskala_DE.pdf','https://www.kufstein.com/de/thiersee/info/kala-alm.html','https://www.kufstein.com/de/tours/naturrodelbahn-kala-alm.html'): hol(u)
U={'User-Agent':'alpenexperte.de Datenpruefung/1.0 (+https://alpenexperte.de)'}
def op(q,n):
    for e in ('https://overpass-api.de/api/interpreter','https://overpass.private.coffee/api/interpreter','https://overpass.kumi.systems/api/interpreter'):
        try:
            r=requests.post(e,data={'data':q},headers=U,timeout=100)
            if r.ok: open('daten/'+n+'.json','w').write(r.text); return r.json()
            print('LIVE OSM',n,r.status_code)
        except Exception as x: print('LIVE OSM !!',n,type(x).__name__)
        time.sleep(4)
j=op('[out:json][timeout:60];(nwr["name"~"Untere Firstalm|Obere Firstalm|Taubensteinbahn|Klause|Fischhausen-Neuhaus|Spitzingsee.*Kirche|Kirche Spitzing",i](47.62,11.83,47.72,11.92);nwr["amenity"="parking"](47.690,11.850,47.706,11.880);way["name"~"Dürnbachstraße"](47.68,11.84,47.72,11.89););out tags center;','orte')
for e in (j or {}).get('elements',[]): c=e.get('center') or e; print('LIVE  ',e['type'],e['id'],c.get('lat'),c.get('lon'),json.dumps({k:v for k,v in e.get('tags',{}).items() if k in ('name','amenity','tourism','railway','aerialway','highway','access','fee','natural','waterway','building')},ensure_ascii=False))
