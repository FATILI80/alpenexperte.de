import urllib.request
def g(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read().decode('utf8','ignore')
B='https://alpenexperte.de'
t=g(B+'/huetten.html'); print('LIVE huetten','30. April geschlossen' in t,'schlemmer' in t); t=g(B+'/restaurants.html'); print('LIVE rest','GenussVerweilerei' in t,'swipein' in t,'wanderlog' in t); print('LIVE schlecht','365 Tage' in g(B+'/content/schlechtwetter/index.html'))
try: print('LIVE dav','2026/2027' in g('https://www.alpenverein.de/artikel/geoeffnete-hutten-im-winter_3d09094b-2404-40fb-86d5-13368d4da39a'))
except Exception as e: print('LIVE dav',e)
