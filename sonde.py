import urllib.request
def g(u):
    r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30); return r.status,r.read().decode('utf8','replace')
s,t=g('https://alpenexperte.de/content/winter/schneeschuh/'); print('LIVE seite',s,'Empfehlung unter Freunden, unbezahlt' in t)
s,t=g('https://alpenexperte.de/'); print('LIVE home',s,'schneeschuh/index.html#guide' in t)
s,t=g('https://wildpfade.eu/'); print('LIVE ziel',s)
