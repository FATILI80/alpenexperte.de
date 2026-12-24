import urllib.request as u,time
g=lambda x:u.urlopen(u.Request('https://alpenexperte.de/'+x,headers={'User-Agent':'alpenexperte Pruefung'}),timeout=40).read().decode()
t='?x=%d'%time.time();s=g('index.html'+t)
print('LIVE Start Gruß','weihnachtsgruss' in s,'lang.js neu','lang.js?v=20261224' in s)
print('LIVE Hinweis','uebersetzt-hinweis' in g('js/lang.js?v=20261224'),'Entdecken','früher auf der Startseite' not in g('entdecken.html'+t))
