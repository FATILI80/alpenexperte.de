import urllib.request,random
def g(u):
    r=urllib.request.urlopen(urllib.request.Request('https://alpenexperte.de/'+u+('&' if '?' in u else '?')+'x=%d'%random.randint(1,9**9),headers={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}),timeout=40); return r.status,r.read().decode()
for u in ['content/tr/index.html','content/tr/guvenlik.html','content/tr/kizak.html','content/tr/ulasim.html','content/tr/yildizlar.html','content/en/safety.html','content/en/stars.html','content/en/tobogganing.html','content/en/getting-there.html','offline-sw.js','offline-hinweis.html','js/offline.js','js/neu.js?v=20261231t']:
    try: s,t=g(u); print('LIVE',s,u,len(t))
    except Exception as e: print('LIVE FEHLER',u,e)
s,t=g(''); print('LIVE start','href="/content/tr/index.html" hreflang' in t)
s,t=g('api/warnung?aktion=wache'); print('LIVE wache',s,t[:200])
s,t=g('api/warnung'); print('LIVE stand',s,t[:160])
