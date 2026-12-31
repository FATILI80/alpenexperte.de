import urllib.request,re,random
s=urllib.request.urlopen(urllib.request.Request('https://alpenexperte.de/gravel.html?x=%d'%random.randint(1,9**9),headers={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}),timeout=30).read().decode()
for m in re.finditer('touren-title|sec-regional50">',s): print('LIVE',repr(s[max(0,m.start()-40):m.end()+60]))
print('LIVE',len(s))
