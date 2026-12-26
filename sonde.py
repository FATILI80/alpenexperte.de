from playwright.sync_api import sync_playwright as P
import random,re,requests
B='https://alpenexperte.de'
r=requests.get(B+'/content/vorschau/heute.html',allow_redirects=False); print('LIVE alt-Vorschau',r.status_code,r.headers.get('location'))
U=re.findall(r'<loc>https://alpenexperte.de(/[^<]*)',requests.get(B+'/sitemap.xml').text); print('LIVE sitemap',len(U),sum(requests.get(B+u).status_code!=200 for u in U))
with P() as p:
    b=p.chromium.launch()
    for w in (360,1200):
        c=b.new_context(viewport={'width':w,'height':780}); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:100])); g.on('response',lambda r: er.append(f'{r.status} {r.url[:90]}') if r.status>=400 else None)
        g.goto(B+'/'); g.wait_for_timeout(4500); print('LIVE',w,'Start',g.title(),'|',re.sub(r'\s+',' ',g.inner_text('.lage')),er)
        for u in ['/huetten.html','/content/winter/index.html','/content/sternenhimmel/index.html','/wetter-webcams.html','/gravel.html','/content/panorama/index.html','/content/en/index.html','/content/warnung/index.html','/content/heimweg/index.html','/impressum.html']:
            er.clear(); g.goto(B+u); g.wait_for_timeout(2500); print('LIVE',w,u,g.evaluate("[document.documentElement.className,document.documentElement.scrollWidth,!!document.querySelector('.neu-kopf'),(document.getElementById('cookieBanner')?getComputedStyle(document.getElementById('cookieBanner')).display:'-')]"),er[:3])
        c.close()
    b.close()
