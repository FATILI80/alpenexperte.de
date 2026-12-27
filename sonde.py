import requests,re
from concurrent.futures import ThreadPoolExecutor
B='https://alpenexperte.de/'; H={'User-Agent':'Mozilla/5.0','Cache-Control':'no-cache'}
g=lambda u:requests.get(B+u,headers=H,timeout=40)
W=['Schätz mal','Heute hier','Berge in Zahlen','Für Schulen','content/schule','content/forschung','content/eingang']
for u in ['index.html','neuigkeiten.html','js/neu.js?v=20261228c','js/suche-index.json','content/klima/region.html','content/methodik/index.html','rechtliches/datennutzung.html','llms.txt']:
    r=g(u); print('LIVE',r.status_code,u,'Reste:',[w for w in W if w in r.text])
t=g('content/klima/region.html').text; print('LIVE Downloads auf Klima:',len(re.findall(r'<a[^>]* download',t)),'Grafiken:',t.count('<figure class="kd">'),'Feld:','id="blick-feld"' in t)
T=g('data/klima-themen.json').json(); print('LIVE Themen',len(T),[(x['kurz'],'Zeichnung' if 'svg' in x else requests.get(x['url'] if x['url'].startswith('http') else B+x['url'][1:],headers=H,timeout=40).status_code) for x in T])
print('LIVE js',g('js/datenblick.js?v=20261228c').status_code)
for u in ['content/schule/index.html','content/behoerden/index.html','content/forschung/index.html','content/eingang/gaeste.html']:
    r=g(u); print('LIVE Umleitung',u,'->',r.url,r.status_code)
for u in ['data/schule/unterrichtspaket.zip','data/forschung/langzeitdaten.zip','downloads/gpx-wandern.zip','downloads/gpx-gravel.zip']: print('LIVE',requests.head(B+u,headers=H,timeout=40).status_code,u)
L=re.findall('<loc>(.*?)</loc>',g('sitemap.xml').text)
with ThreadPoolExecutor(6) as e: C=list(e.map(lambda u:(requests.get(u,headers=H,timeout=40).status_code,u),L))
print('LIVE Sitemap',len(C),'davon 200:',sum(c==200 for c,_ in C),[x for x in C if x[0]!=200])
