import requests,re
from concurrent.futures import ThreadPoolExecutor
B='https://alpenexperte.de/'; H={'User-Agent':'Mozilla/5.0','Cache-Control':'no-cache'}
P={'anreise.html': '<title>Spitzingsee parken: Kosten, Spitzingsattel 8 €, Bus 362', 'wetter-webcams.html': '<title>Spitzingsee Webcam, Wetter und Schnee: Obere Firstalm live', 'huetten.html': '<title>Spitzingsee Hütten: Öffnungszeiten, Ruhetage, Almen', 'content/wandern/index.html': '<title>Spitzingsee wandern: 36 Touren mit Karte und GPX', 'content/winter/schneeschuh/spitzingsee-runde.html': '<title>Spitzingsee Rundweg: Länge, Dauer, im Winter', 'content/winter/rodeln-familie.html': '<title>Rodeln Schliersee, Spitzingsee, Tegernsee: Bahnen im Überblick', 'content/limnologie/index.html': '<title>Wassertemperatur und Eis: Spitzingsee, Schliersee, Tegernsee', 'gravel.html': '71 Touren, Karten, GPX', 'content/heimweg/index.html': '<title>Taxi Schliersee und letzter Bus vom Spitzingsattel', 'content/schlechtwetter/index.html': '<title>Schliersee bei Regen: Museen, Sauna, Destillerien', 'content/faq/index.html': 'ausdrücklich freigibt', 'content/familie/index.html': 'Entdeckerpass', 'css/neu.css?v=20261227e': 'stroke:#fff', 'index.html': 'eingang'}
for u,t in P.items():
    r=requests.get(B+u,headers=H,timeout=40); print('LIVE','OK' if r.status_code==200 and t in r.text else 'FEHLER',r.status_code,u)
r=requests.get(B+'robots.txt',headers=H); print('LIVE robots','json' not in r.text)
L=re.findall('<loc>(.*?)</loc>',requests.get(B+'sitemap.xml',headers=H,timeout=40).text)
with ThreadPoolExecutor(6) as e: C=list(e.map(lambda u:(requests.get(u,headers=H,timeout=40).status_code,u),L))
print('LIVE Sitemap',len(C),'davon 200:',sum(c==200 for c,_ in C),[x for x in C if x[0]!=200])
