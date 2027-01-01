import urllib.request,re,zipfile,io
UA={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}
def g(u): return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=90).read()
B='https://opendata.dwd.de/weather/nwp/snow4/'
t=g(B).decode(); D=re.findall(r'href="([^"]+/)"',t); print('LIVE',D)
for d in D:
    if d.startswith('..'): continue
    L=re.findall(r'href="([^"]+)"[^\n]*',g(B+d).decode()); R=re.findall(r'href="([^"]+)">[^<]*</a>\s+(\S+ \S+)\s+(\S+)',g(B+d).decode()); print('LIVE',d,R[-14:])
