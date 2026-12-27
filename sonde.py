import requests,re,os,html,json,time
os.makedirs('daten',exist_ok=True); open('daten/x','w').write('x')
S=requests.Session(); S.headers.update({'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/143 Safari/537.36','Accept-Language':'de'})
def text(h):
    h=re.sub(r'(?s)<!--.*?-->',' ',h); h=re.sub(r'(?s)<(script|style|noscript|svg).*?</\1>',' ',h); h=re.sub(r'(?i)<(br|/p|/li|/h\d|/tr|/div|/td|/dt|/dd)[^>]*>','\n',h)
    t=html.unescape(re.sub(r'<[^>]+>',' ',h)); t=re.sub(r'[ \t\xa0]+',' ',t); return re.sub(r'\n\s*\n+','\n',t)
def hol(u):
    try: r=S.get(u,timeout=35)
    except Exception as e: print('LIVE !!',u,type(e).__name__); return ''
    n=re.sub(r'[^a-z0-9]+','_',u.split('//')[1].lower())[:95]
    if 'pdf' in r.headers.get('content-type',''): open('daten/'+n+'.pdf','wb').write(r.content); print('LIVE pdf',r.status_code,len(r.content),u); return ''
    r.encoding=r.encoding if r.encoding and r.encoding.lower()!='iso-8859-1' else r.apparent_encoding
    open('daten/'+n+'.txt','w').write(u+' | '+str(r.status_code)+' | '+r.url+'\n'+text(r.text)); print('LIVE',r.status_code,len(r.text),u); return r.text
for d,m in (('https://www.lukas-alm.de','kontakt|uebernacht|zimmer|oeffnung|impressum|anfahrt'),('https://wallberg-haus.de/','geschichte|haus|ueber')):
    h=hol(d); L=sorted({requests.compat.urljoin(d,html.unescape(x)).split('#')[0] for x in re.findall(r'href=["\']([^"\'#]+)["\']',h)})
    for x in [x for x in L if d.split('//')[1].replace('www.','').strip('/') in x and re.search(m,x,re.I) and not re.search(r'\.(css|js|png|jpe?g|svg|ico|webp|woff2?|xml|json|pdf)(\?|$)',x)][:8]: hol(x)
for u in ('https://www.tegernsee-schliersee.de/a-barrierefreier-wanderweg-um-den-spitzingsee','https://www.tegernsee-schliersee.de/a-barrierefreier-wanderweg-um-den-spitzingsee-1','https://www.baspo.admin.ch/dam/de/sd-web/qKSxeWIiXYZa/sac-berg-und-alpinwanderskala_DE.pdf','https://www.tegernsee.com/touren/rodelbahn-am-sibli','https://www.tegernsee.com/touren/rodelbahn-setzberg','https://www.tegernsee.com/touren/rodelbahn-buchsteinhuette-schwarzentenn','https://www.muenchen.de/freizeit/ausflugsziele/riederstein','https://www.kufstein.com/de/tours/naturrodelbahn-kala-alm.html','https://www.kala-alm.at/de/auffi-zu-fuss-owi-mit-schwung.html','https://www.gufferthuette.at/','https://www.erfurterhuette.at/','https://www.hochrieshuette.de/','https://www.buchsteinhuette.com/','https://www.wendelsteinbahn.de/','https://www.fischbachau.de/a-zur-kesselalm','https://www.neureuth.com/de/oeffnungszeiten','https://wallberg-haus.de/oeffnungszeiten/','https://www.walleralm.de/','https://www.almbad.de/huberspitz/'): hol(u)
try:
    r=requests.get('https://api.open-meteo.com/v1/elevation',params={'latitude':'47.56704,47.5671406,47.73667,47.7143','longitude':'12.09132,12.0914573,11.83320,11.98000'},timeout=40); print('LIVE Höhe Copernicus (Kala Alm, Kala-Alm, Huberspitz, Kesselalm)',r.text[:200])
except Exception as e: print('LIVE !!',e)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(locale='de-DE',viewport={'width':1280,'height':1600}); s=c.new_page()
    for u in ('https://www.tegernsee-schliersee.de/a-barrierefreier-wanderweg-um-den-spitzingsee','https://www.outdooractive.com/de/route/barrierefreie-tour/tegernsee-schliersee/barrierefreier-wanderweg-um-den-spitzingsee/'):
        try:
            s.goto(u,wait_until='domcontentloaded',timeout=60000); s.wait_for_timeout(7000); t=s.inner_text('body'); open('daten/pw_'+re.sub(r'[^a-z0-9]+','_',u.split('//')[1])[:70]+'.txt','w').write(s.url+'\n'+t); print('LIVE pw',len(t),s.url,t[:200].replace('\n',' | '))
        except Exception as e: print('LIVE pw !!',u,str(e)[:80])
    s.goto('https://www.tegernsee-schliersee.de/a-obere-firstalm',wait_until='domcontentloaded',timeout=60000); s.wait_for_timeout(7000)
    for f in s.frames:
        try:
            for a in f.query_selector_all('a'):
                t=(a.inner_text() or '').strip(); h=a.get_attribute('href') or ''
                if re.search(r'Barrierefreier Wanderweg|Spitzingsee',t): print('LIVE Link',t[:80],h[:200])
        except Exception: pass
    b.close()
