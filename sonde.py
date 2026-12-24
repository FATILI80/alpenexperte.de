import urllib.request
def h(u):
    r=urllib.request.urlopen(urllib.request.Request('https://alpenexperte.de'+u,headers={'User-Agent':'Mozilla/5.0'}),timeout=40); return r.status,r.read()
s,b=h('/'); print('LIVE start',s,b'id="weihnachtsgruss"' in b)
for e in('jpg','webp'): s,b=h('/images/weihnachtsgruss-2026.'+e); print('LIVE bild',e,s,len(b))
