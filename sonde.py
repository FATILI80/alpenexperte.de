import urllib.request,json,random
def g(u): return urllib.request.urlopen(urllib.request.Request('https://alpenexperte.de/'+u+('&' if '?' in u else '?')+'x=%d'%random.randint(1,9**9),headers={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}),timeout=40).read().decode()
N=json.loads(g('api/messlog'))['nied']; print('LIVE nied',len(N),round(sum(x['mess'] for x in N),1),round(sum(x['mod'] for x in N),1))
print('LIVE fehlerbuch','wertlos' in g('content/methodik/index.html'),'sm / sg' in g('js/wz/prognose.js?v=20261231w'),'20261231w' in g('content/werkzeuge/index.html'))
