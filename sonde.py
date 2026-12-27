import requests,re
from concurrent.futures import ThreadPoolExecutor
B='https://alpenexperte.de/'; H={'User-Agent':'Mozilla/5.0','Cache-Control':'no-cache'}
P={'index.html':'class="eingang"','content/eingang/gaeste.html':'Ist die Rodelbahn offen','content/eingang/schulen.html':'Wird der Schnee weniger','content/eingang/behoerden.html':'Wie werden die Daten zitiert','content/winter/firstalm-rodelbahn.html':'wird nicht gerodelt','content/winter/index.html':'<meta name="description"','content/obere-firstalm/index.html':'id="anreise"','wetter-webcams.html':'Gemessen oder gerechnet','content/satellit/index.html':'region.html#inversion','neuigkeiten.html':'drei Einstiege','js/neu.js?v=20261227d':'eingang/schulen','gravel.html':'20261227d','js/suche-index.json':'eingang'}
for u,t in P.items():
    r=requests.get(B+u,headers=H,timeout=40); print('LIVE','OK' if r.status_code==200 and t in r.text else 'FEHLER',r.status_code,u)
L=re.findall('<loc>(.*?)</loc>',requests.get(B+'sitemap.xml',headers=H,timeout=40).text)
with ThreadPoolExecutor(6) as e: C=list(e.map(lambda u:(requests.get(u,headers=H,timeout=40).status_code,u),L))
print('LIVE Sitemap',len(C),'davon 200:',sum(c==200 for c,_ in C),[x for x in C if x[0]!=200])
