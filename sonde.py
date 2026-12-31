import urllib.request,random
def g(u): return urllib.request.urlopen(urllib.request.Request('https://alpenexperte.de/'+u+('&' if '?' in u else '?')+'x=%d'%random.randint(1,9**9),headers={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}),timeout=30).read().decode()
print('LIVE start',g('').count('<details'), 'Sind die Daten aktuell?' in g(''))
j=g('js/neu.js?v=20261231a'); print('LIVE neu.js',j.count('<summary>'))
print('LIVE css','#menue details{' in g('css/neu.css?v=20261231a'))
s=g('content/sternenhimmel/index.html'); print('LIVE sterne','himmel-heute.js?v=20261231' in s,'neu.js?v=20261231a' in s)
print('LIVE himmel','Wann kommt was über den Berg?' in g('js/himmel-heute.js?v=20261231'))
print('LIVE neu','wirklich über den Berg kommen' in g('neuigkeiten.html'))
