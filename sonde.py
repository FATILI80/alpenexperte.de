import subprocess,sys,requests,re
from concurrent.futures import ThreadPoolExecutor
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}; B='https://alpenexperte.de'
for u in ('/schliersee','/content/schliersee/index.html','/region/schliersee/','/schliersee-limnologie','/content/tegernsee/index.html','/content/regional/index.html','/neuigkeiten.html'):
    r=requests.get(B+u,headers=H,timeout=40); print('LIVE',r.status_code,u,'->',r.url[23:],r.text.count('content/schliersee/'))
L=re.findall(r'<loc>(.*?)</loc>',requests.get(B+'/sitemap.xml',headers=H).text)
with ThreadPoolExecutor(6) as x: R=list(x.map(lambda u:(requests.get(u,headers=H,timeout=40).status_code,u),L))
print('LIVE Sitemap',len(L),[z for z in R if z[0]!=200])
subprocess.run([sys.executable,'-m','playwright','install','--with-deps','chromium'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':360,'height':740}); E=[]; g.on('pageerror',lambda e:E.append(str(e)[:100]))
    for s in('schliersee','tegernsee'):
        g.goto(B+f'/content/{s}/index.html'); g.wait_for_timeout(5000); print('LIVE',g.evaluate("[...document.querySelectorAll('.ts-j>div')].map(d=>d.innerText.replace(/\\n+/g,' / ')).join(' || ')"),g.evaluate('document.documentElement.scrollWidth'),E)
    g.goto(B+'/'); g.wait_for_timeout(1500); print('LIVE Menü',g.evaluate("[...document.querySelectorAll('a')].filter(a=>/Ein Tag am/.test(a.textContent)).map(a=>a.textContent.trim().slice(0,60))"))
