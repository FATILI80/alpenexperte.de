import urllib.request
t=urllib.request.urlopen(urllib.request.Request('https://alpenexperte.de/content/satellit/index.html',headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read().decode()
print('LIVE',all(x in t for x in ['30 bis 40 Minuten alt','vor der Küste Westafrikas','Lichter der Städte']),'fest über Afrika' in t)
w=urllib.request.urlopen(urllib.request.Request('https://alpenexperte.de/api/warnung',headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read().decode(); print('LIVE warnung',w[:60])
