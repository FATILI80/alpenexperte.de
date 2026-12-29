import subprocess,sys,requests,re,io,pdfplumber
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}; B='https://alpenexperte.de'
for u in ('/tegernsee','/content/tegernsee/index.html','/region/tegernsee/','/api/seetemp?see=tegernsee','/api/seetemp','/sitemap.xml','/neuigkeiten.html'):
    r=requests.get(B+u,headers=H,timeout=40); print('LIVE',r.status_code,u,'->',r.url[23:],r.text[:150].replace('\n',' ') if 'api' in u else r.text.count('content/tegernsee'))
subprocess.run([sys.executable,'-m','playwright','install','--with-deps','chromium'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':360,'height':740},timezone_id='America/New_York'); E=[]; g.on('pageerror',lambda e:E.append(str(e)[:100])); g.goto(B+'/content/tegernsee/index.html'); g.wait_for_timeout(5000); print('LIVE',g.evaluate("[...document.querySelectorAll('.ts-j>div')].map(d=>d.innerText.replace(/\\n+/g,' / ')).join(' || ')"),E); g.goto(B+'/'); g.wait_for_timeout(1500); print('LIVE Menü',g.evaluate("[...document.querySelectorAll('a')].filter(a=>/Tegernsee/.test(a.textContent)).map(a=>a.textContent.trim().slice(0,60))"))
# Schliersee
S=requests.get('https://www.schliersee.de/',headers=H,timeout=40); print('LIVE schliersee.de',S.status_code)
for l in('355','352','X380'):
    for v in('s27_1','s27_2'):
        q=requests.get(f'https://efa.mvv-muenchen.de/ttb2/mvv_19{l}___H_{v}.pdf',headers=H,timeout=40); print('LIVE',l,v,q.status_code)
q=requests.get('https://efa.mvv-muenchen.de/ttb2/mvv_19362___H_s27_1.pdf',headers=H,timeout=40)
with pdfplumber.open(io.BytesIO(q.content)) as d: t='\n'.join((x.extract_text() or '') for x in d.pages)
print('\n'.join('LIVE362 '+z[:330] for z in t.split('\n') if re.search(r'Schliersee, |Spitzings|Gültig|Zone Mo|Neuhaus|362 ',z)))
