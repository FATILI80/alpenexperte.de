import urllib.request as u,time,json
g=lambda x:u.urlopen(u.Request('https://alpenexperte.de/'+x,headers={'User-Agent':'alpenexperte Pruefung'}),timeout=40).read().decode()
t='?x=%d'%time.time();s=g('content/sternenhimmel/index.html'+t);print('LIVE','lern-karte' in s,'ausblick.js' in s,len(json.loads(g('data/sternatlas.json'+t))['sterne']),len(g('js/sternatlas.js?v=20261224')),'Sternatlas' in g('index.html'+t))
