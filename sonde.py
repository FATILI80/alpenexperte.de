import urllib.request
g=lambda u:urllib.request.urlopen(urllib.request.Request('https://alpenexperte.de'+u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read().decode()
for u in ('/restaurants.html','/content/en/index.html','/suche.html'): t=g(u); print('LIVE',u,'glöckerl' in t.lower(),'26 Lokale' in t)
