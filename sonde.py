import requests,re,os,html,json,time
os.makedirs('daten',exist_ok=True)
S=requests.Session(); S.headers.update({'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/143 Safari/537.36','Accept-Language':'de'})
def text(h):
    h=re.sub(r'(?s)<!--.*?-->',' ',h); h=re.sub(r'(?s)<(script|style|noscript|svg).*?</\1>',' ',h); h=re.sub(r'(?i)<(br|/p|/li|/h\d|/tr|/div|/td)[^>]*>','\n',h)
    t=html.unescape(re.sub(r'<[^>]+>',' ',h)); t=re.sub(r'[ \t\xa0]+',' ',t); return re.sub(r'\n\s*\n+','\n',t)
def hol(u,n=None):
    try: r=S.get(u,timeout=40)
    except Exception as e: print('LIVE !!',u,type(e).__name__); return ''
    n=n or re.sub(r'[^a-z0-9]+','_',u.split('//')[1].lower())[:90]
    if 'pdf' in r.headers.get('content-type',''): open('daten/'+n+'.pdf','wb').write(r.content); print('LIVE pdf',r.status_code,len(r.content),u); return ''
    r.encoding=r.encoding if r.encoding and r.encoding.lower()!='iso-8859-1' else r.apparent_encoding
    open('daten/'+n+'.txt','w').write(u+' | '+str(r.status_code)+' | '+r.url+'\n'+text(r.text)); print('LIVE',r.status_code,len(r.text),u); return r.text
def unter(d,muster,maxn=14):
    h=hol(d); L=sorted({requests.compat.urljoin(d,html.unescape(x)).split('#')[0] for x in re.findall(r'href=["\']([^"\'#]+)["\']',h)}); dom=d.split('//')[1].split('/')[0].replace('www.','')
    L=[x for x in L if dom in x and re.search(muster,x,re.I) and not re.search(r'\.(css|js|png|jpe?g|svg|ico|webp|woff2?|xml|json)(\?|$)',x)]; print('LIVE Links',d,len(L),L[:20])
    for x in L[:maxn]: hol(x)
unter('https://www.neureuth.com/',r'.')
unter('https://www.berggasthaus-riederstein-am-galaun.de/',r'.')
unter('https://wallberg-haus.de/',r'kontakt|restaurant|oeffnung|impressum|wallberg|hotel')
unter('https://www.buchsteinhuette.com/',r'kontakt|oeffnung|öffnung|rodel|impressum|aktuell')
unter('https://www.sac-cas.ch/de/ausbildung-und-sicherheit/tourenplanung/',r'skala|schwierig')
unter('https://www.sac-cas.ch/de/ausbildung-und-sicherheit/tourenplanung/schwierigkeitsskalen/',r'skala|schwierig|wander')
for x in ('a-barrierefreier-wanderweg-um-den-spitzingsee','a-valepper-almen-rundweg'): pass
def karte(u,t=0):
    try: r=S.get(u,timeout=40)
    except Exception: return []
    s=r.text; L=[html.unescape(x) for x in re.findall(r'<loc>\s*([^<]+?)\s*</loc>',s)]
    if '<sitemapindex' in s[:3000] and t<2: return [y for x in L[:80] for y in karte(x,t+1)]
    return L
K=karte('https://www.kufstein.com/sitemap.xml'); print('LIVE Kufstein',len(K))
for x in sorted({x for x in K if re.search(r'kala|sonnwendjoch|ackernalm|erzherzog|325|342|mountainbike',x,re.I)})[:40]: print('LIVE K',x)
for x in sorted({x for x in K if re.search(r'kala-?alm',x,re.I)})[:5]: hol(x)
T=karte('https://www.tegernsee-schliersee.de/sitemap.xml'); print('LIVE TS',len(T))
for x in sorted({x for x in T if re.search(r'spitzing|valepp|firstalm|prinzenweg|kinderwagen|barrierefrei|rodel|rundweg',x,re.I)}): print('LIVE T',x)
U={'User-Agent':'alpenexperte.de Datenpruefung/1.0 (+https://alpenexperte.de)'}
def op(q,n):
    for e in ('https://overpass-api.de/api/interpreter','https://overpass.private.coffee/api/interpreter','https://overpass.kumi.systems/api/interpreter','https://maps.mail.ru/osm/tools/overpass/api/interpreter'):
        try:
            r=requests.post(e,data={'data':q},headers=U,timeout=100); print('LIVE OSM',n,e.split('/')[2],r.status_code,r.text[:80].replace('\n',' ') if not r.ok else '')
            if r.ok: open('daten/'+n+'.json','w').write(r.text); return r.json()
        except Exception as x: print('LIVE OSM !!',n,e.split('/')[2],type(x).__name__)
        time.sleep(3)
j=op('[out:json][timeout:60];(way["piste:type"="sled"](47.60,11.66,47.78,11.90);relation["piste:type"="sled"](47.60,11.66,47.78,11.90););out tags center;','rodel')
for e in (j or {}).get('elements',[]): print('LIVE  ',e['type'],e['id'],e.get('center'),json.dumps(e.get('tags',{}),ensure_ascii=False)[:300])
time.sleep(4)
j=op('[out:json][timeout:60];nwr["name"~"Trautwein|Klausenalm|Klausenhütte|Albert-Link|Lyra",i](47.62,11.83,47.70,11.92);out tags center;','namen')
for e in (j or {}).get('elements',[]): print('LIVE  ',e['type'],e['id'],e.get('center') or (e.get('lat'),e.get('lon')),json.dumps(e.get('tags',{}),ensure_ascii=False)[:300])
def br(n,p,profil='hiking-mountain'):
    for pr in (profil,'trekking'):
        try:
            r=requests.get('https://brouter.de/brouter',params={'lonlats':'|'.join('%.5f,%.5f'%(b,a) for a,b in p),'profile':pr,'alternativeidx':0,'format':'geojson'},headers=U,timeout=60)
            if r.ok and r.text.startswith('{'):
                j=r.json(); f=j['features'][0]; open('daten/br_'+n+'.json','w').write(r.text); print('LIVE BR',n,pr,round(int(f['properties']['track-length'])/1000,2),'km','auf',f['properties'].get('filtered ascend'),'plain',f['properties'].get('plain-ascend')); return
            print('LIVE BR !!',n,pr,r.status_code,r.text[:100])
        except Exception as e: print('LIVE BR !!',n,type(e).__name__)
first=(47.6701,11.8540)
br('taubenstein_untere_obere',[(47.6647,11.8878),(47.6640,11.8560),first])
br('bahnhof_duernbach',[(47.7046,11.8735),(47.6994,11.8640)])
