import urllib.request
def g(u): r=urllib.request.urlopen(urllib.request.Request('https://alpenexperte.de'+u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60); return r.status,r.read().decode()
s,t=g('/entdecken.html'); print('LIVE seite',s,len(t),'alpenQuizContainer' in t,'Klassiker-Routen' in t); s,t=g('/'); print('LIVE start',s,'Quiz, Schwurbel-Alarm und häufige Fragen' in t,'bottom:84px' in t)
