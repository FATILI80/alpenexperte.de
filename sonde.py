import urllib.request as u,time
g=lambda x:u.urlopen(u.Request('https://alpenexperte.de/'+x,headers={'User-Agent':'alpenexperte Pruefung'}),timeout=40).read().decode()
print('LIVE','sternatlas.js?v=20261224b' in g('content/sternenhimmel/index.html?x=%d'%time.time()),'lern-box.voll' in g('js/sternatlas.js?v=20261224b'))
