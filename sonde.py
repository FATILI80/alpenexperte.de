import urllib.request,re,random
for u in ('gravel.html','content/wandern/index.html','suche.html','content/winter/index.html'):
    s=urllib.request.urlopen(urllib.request.Request('https://alpenexperte.de/'+u+'?x=%d'%random.randint(1,9**9),headers={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}),timeout=30).read().decode()
    print('LIVE',u,len(s),'aria-label="Touren ab der' in s,'<h2 id="touren-title"><span' in s,'aria-label="Suche auf alpenexperte.de"' in s,'aria-label="Aktivität"' in s)
