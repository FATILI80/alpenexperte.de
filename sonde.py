import requests,re,os,html,json,time
os.makedirs('daten',exist_ok=True)
S=requests.Session(); S.headers.update({'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/143 Safari/537.36','Accept-Language':'de'})
def text(h,komm=True):
    if komm: h=re.sub(r'(?s)<!--.*?-->',' ',h)
    h=re.sub(r'(?s)<(script|style|noscript|svg).*?</\1>',' ',h); h=re.sub(r'(?i)<(br|/p|/li|/h\d|/tr|/div|/td)[^>]*>','\n',h)
    t=html.unescape(re.sub(r'<[^>]+>',' ',h)); t=re.sub(r'[ \t\xa0]+',' ',t); return re.sub(r'\n\s*\n+','\n',t)
def hol(u,n=None):
    try: r=S.get(u,timeout=40)
    except Exception as e: print('LIVE !!',u,type(e).__name__); return ''
    n=n or re.sub(r'[^a-z0-9]+','_',u.split('//')[1].lower())[:90]
    if 'pdf' in r.headers.get('content-type',''): open('daten/'+n+'.pdf','wb').write(r.content); print('LIVE pdf',r.status_code,len(r.content),u); return ''
    r.encoding=r.encoding if r.encoding and r.encoding.lower()!='iso-8859-1' else r.apparent_encoding
    open('daten/'+n+'.txt','w').write(u+' | '+str(r.status_code)+' | '+r.url+'\n'+text(r.text)); print('LIVE',r.status_code,len(r.text),u); return r.text
# Betreiberseiten der Tegernsee-Hütten: Link „Website“ aus tegernsee.com
for x in ('altes-wallberghaus','berggasthof-neureuth','berggasthaus-riederstein-am-galaun-1','tegernseer-huette','buchstein-huette'):
    h=hol('https://www.tegernsee.com/gastronomie/'+x); L=sorted({html.unescape(a) for a in re.findall(r'href="(https?://[^"]+)"',h) if not re.search(r'tegernsee\.com|facebook|instagram|youtube|google|cookie|whatsapp|outdooractive|imxplatform|pinterest|twitter|linkedin|bayern\.by|usercentrics',a)}); print('LIVE Website',x,L[:12])
    for a in L[:3]: hol(a)
hol('https://www.blecksteinhaus.com','bleck_ohne_kommentar')
for u in ('https://www.neureuth.com','https://www.neureuth.com/oeffnungszeiten','https://www.neureuth.com/rodeln','https://www.berggasthaus-riederstein.de','https://www.alpenverein.de/artikel/geoeffnete-hutten-im-winter_3d09094b-2404-40fb-86d5-13368d4da39a','https://www.sac-cas.ch/de/ausbildung-und-sicherheit/tourenplanung/','https://www.alpbachtal.at/en/search-and-book/tours/Erzherzog-Johann-route-342_tour_10446','https://www.alpbachtal.at/de/suchen-buchen/touren/Erzherzog-Johann-Tour-342_tour_10446','https://www.alpenverein-muenchen-oberland.de/huetten/alpenvereinshuetten/albert-link-huette'): hol(u)
# OpenStreetMap
def op(q,n):
    for e in ('https://overpass-api.de/api/interpreter','https://overpass.kumi.systems/api/interpreter'):
        try:
            r=S.post(e,data={'data':q},timeout=120)
            if r.ok: open('daten/'+n+'.json','w').write(r.text); print('LIVE OSM',n,len(r.json()['elements'])); return r.json()
        except Exception as x: print('LIVE OSM !!',n,type(x).__name__)
j=op('[out:json][timeout:90];(way["piste:type"="sled"](47.60,11.66,47.78,11.90);relation["piste:type"="sled"](47.60,11.66,47.78,11.90););out tags center geom;','rodel')
for e in (j or {}).get('elements',[]): print('LIVE  ',e['type'],e['id'],json.dumps(e.get('tags',{}),ensure_ascii=False)[:260])
j=op('[out:json][timeout:90];(nwr["name"~"Trautwein|Klausenalm|Klausenhütte|Albert-Link|Lyra",i](47.62,11.83,47.70,11.92););out tags center;','namen')
for e in (j or {}).get('elements',[]): print('LIVE  ',e['type'],e['id'],e.get('center') or (e.get('lat'),e.get('lon')),json.dumps(e.get('tags',{}),ensure_ascii=False)[:260])
from playwright.sync_api import sync_playwright
B='https://www.tegernsee-schliersee.de/'
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(locale='de-DE',viewport={'width':1280,'height':1600}); s=c.new_page()
    for x in 'a-rund-um-den-spitzingsee a-obere-firstalm a-rodelbahn-obere-firstalm a-prinzenweg-rundtour-tour-nr-19-aus-dem-radltraum-sued a-auf-dem-prinzenweg-vom-schliersee-an-den-tegernsee a-vom-spitzingsee-auf-die-bodenschneid a-vom-hennerer-zum-bodenschneidhaus a-rodelbahn'.split()+['https://www.fischbachau.de/a-zur-kesselalm']:
        u=x if x.startswith('http') else B+x
        try:
            s.goto(u,wait_until='domcontentloaded',timeout=60000); s.wait_for_timeout(7000); t=s.inner_text('body'); n='pw_'+re.sub(r'[^a-z0-9]+','_',u.split('//')[1])[:80]; open('daten/'+n+'.txt','w').write(u+'\n'+t); print('LIVE pw',len(t),u,s.url)
        except Exception as e: print('LIVE pw !!',u,str(e)[:90])
    b.close()
