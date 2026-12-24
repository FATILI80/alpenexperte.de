import urllib.request as u,time,json,re
g=lambda x:u.urlopen(u.Request('https://alpenexperte.de/'+x,headers={'User-Agent':'alpenexperte Pruefung'}),timeout=40).read().decode()
t='?x=%d'%time.time()
s=g('gravel.html'+t);print('LIVE Gravel main.js',s.count('main.js?v='),'70 der 71' in s)
print('LIVE Affiliate',g('rechtliches/affiliate-transparenz.html'+t).count('/js/script.js'))
for f in('shopping.html','content/klima/index.html','wetter-webcams.html','content/mtb/index.html'): print('LIVE',f,re.search(r'og:title"\s+content="([^"]*)',g(f+t))[1])
v=re.search(r'suche-index.json\?v=\w+',g('suche.html'+t))[0];i=json.loads(g('js/'+v));print('LIVE Suche',len(i),any('w35' in x['u'] for x in i),any('routing' in x['u'] for x in i))
print('LIVE Navi','w35' in g('js/navi-index.json'+t))
