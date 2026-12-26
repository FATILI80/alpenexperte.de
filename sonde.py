from playwright.sync_api import sync_playwright as P
import requests,re,collections
from urllib.parse import urlparse
B='https://alpenexperte.de'
U=re.findall(r'<loc>https://alpenexperte.de(/[^<]*)',requests.get(B+'/sitemap.xml').text)+['/produktvergleich.html','/content/warnung/index.html','/content/beobachtung/index.html']
H=collections.defaultdict(set); K=collections.defaultdict(set); cook=set()
with P() as p:
    b=p.chromium.launch(); 
    for u in U:
        c=b.new_context(viewport={'width':360,'height':800}); g=c.new_page(); g.on('request',lambda r,u=u:H[urlparse(r.url).hostname].add(u) if r.url.startswith('http') else None)
        try:
            g.goto(B+u,timeout=40000); g.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
            for y in range(10): g.mouse.wheel(0,3000); g.wait_for_timeout(80)
            g.wait_for_timeout(1300)
            for k in g.evaluate("Object.keys(localStorage).concat(Object.keys(sessionStorage).map(k=>'S:'+k))"): K[k].add(u)
            for x in c.cookies(): cook.add((x['name'],x['domain'],u))
        except Exception as e: print('LIVE',u,str(e)[:70])
        c.close()
    print('LIVE Seiten',len(U)); 
    for h,s in H.items():
        if h!='alpenexperte.de': print('LIVE HOST',h,len(s),sorted(s)[:12])
    for k,s in K.items(): print('LIVE KEY',k,len(s),sorted(s)[:4])
    print('LIVE COOKIES',cook)
    # Links in Rechtstexten
    for f in ['/impressum.html','/datenschutz.html','/haftungsausschluss.html','/kontakt.html','/rechtliches/affiliate-transparenz.html']:
        t=requests.get(B+f).text; t=t[t.find('<main'):t.find('</main>')]
        for l in sorted(set(re.findall(r'href="(https?://[^"]+)"',t))):
            try: r=requests.get(l.replace('&amp;','&'),timeout=20,headers={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) Chrome/126','Accept-Language':'de'}); s=r.status_code
            except Exception as e: s=type(e).__name__
            print('LIVE LINK',f,s,l[:120])
    b.close()
