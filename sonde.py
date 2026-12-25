import urllib.request
def g(u): r=urllib.request.urlopen(urllib.request.Request('https://alpenexperte.de'+u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60); return r.status,r.read()
s,t=g('/wetter-webcams.html'); print('LIVE seite',s,b'gravelbike-schnee' in t); s,t=g('/images/gravelbike-schnee-firstalm-nov-2026.webp'); print('LIVE bild',s,len(t))
