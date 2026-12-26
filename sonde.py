import requests,re,html
from playwright.sync_api import sync_playwright as P
H={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36','Accept-Language':'de'}
def show(u,k,w=280,n=6):
    try:
        r=requests.get(u,headers=H,timeout=30); print('LIVE ##',r.status_code,r.url,len(r.content)); t=re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>',' ',r.content.decode('utf8','replace')); L=sorted(set(re.findall(r'href="([^"]*(?:winter|anfahrt|zustieg|oeffn|öffn|kontakt|huette|lage|weg)[^"]*)"',t)))[:10]
        t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t))); last=-9999;c=0
        for m in re.finditer(k,t):
            if m.start()-last>w and c<n: print('LIVE  >',t[max(0,m.start()-120):m.start()+w]); last=m.start(); c+=1
        print('LIVE  L',L)
    except Exception as e: print('LIVE ##',u,repr(e)[:90])
K=r'ffnungszeit|geöffnet|Ruhetag|Betriebsurlaub|geschlossen|Gehzeit|Aufstieg|Schlafpl|Betten|Lager|Rodel'
for u in ['https://www.kesselalm.de/','https://www.kesselalm-fischbachau.de/','https://www.moni-alm.de/','https://www.monialm.de/','https://www.tegernseerhuette.de/','https://www.tegernseer-huette.de/','https://www.koenigsalm.de/','https://www.kala-alm.at/','https://www.kalaalm.at/','https://www.bayreuther-huette.at/','https://www.bayreuther-huette.de/','https://www.dav-bayreuth.de/bayreuther-huette','https://www.alpenverein-bayreuth.de/huetten/bayreuther-huette','https://www.alpenverein.de/huettensuche','https://tutzinger-huette.de/']: show(u,K)
with P() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':360,'height':780}); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:100])); g.on('response',lambda r: er.append(f'{r.status} {r.url[:90]}') if r.status>=400 else None)
    g.goto('https://alpenexperte.de/content/fauna/index.html'); g.wait_for_timeout(1500); print('LIVE vorher',g.evaluate('document.documentElement.className'))
    g.goto('https://alpenexperte.de/content/vorschau/heute.html'); g.wait_for_timeout(2500)
    for u in ['huetten.html','content/fauna/index.html','content/winter/index.html','wetter-webcams.html','content/en/index.html']:
        er.clear(); g.goto('https://alpenexperte.de/'+u); g.wait_for_timeout(3000); print('LIVE neu',u,g.evaluate('[document.documentElement.className,document.documentElement.scrollWidth]'),er[:3])
    g.goto('https://alpenexperte.de/'); g.wait_for_timeout(2500); print('LIVE Start ->',g.url)
    g.click('#alte-ansicht'); g.wait_for_timeout(2500); print('LIVE zurück ->',g.url,g.evaluate("localStorage.getItem('look')")); b.close()
