import urllib.request,json,random,re
def g(u): return urllib.request.urlopen(urllib.request.Request('https://alpenexperte.de/'+u+('&' if '?' in u else '?')+'x=%d'%random.randint(1,9**9),headers={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}),timeout=40).read().decode()
b=json.loads(g('api/brecherspitz')); print('LIVE mess',b['abgerufen'],b['schnee'][:2],b['temperatur'][:1],b['wind'][:1])
f=json.loads(g('api/firstalm')); print('LIVE alm',f['zehn'][-1])
for u in ('','content/sternenhimmel/index.html','content/satellit/index.html','content/daten/index.html','content/klima/index.html'):
    s=g(u); print('LIVE',u,len(s),s.count('Alpen-Experte'),re.findall('<title>(.*?)</title>',s)[:1])
print('LIVE robots',g('robots.txt')[:300].replace('\n',' | '))
