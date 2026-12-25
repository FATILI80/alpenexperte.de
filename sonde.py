import urllib.request as u,re
for x in ['content/obere-firstalm/index.html','anreise.html','wetter-webcams.html','content/wandern/index.html','','sitemap.xml']:
    r=u.urlopen(u.Request('https://alpenexperte.de/'+x,headers={'User-Agent':'Mozilla/5.0'}));h=r.read().decode();m=re.search('<title>(.*?)</title>',h);print('LIVE',x or 'start',r.status,m and m[1],'obere-firstalm/' in h)
r=u.urlopen(u.Request('https://firstalm.de/speisen-getraenke',headers={'User-Agent':'Mozilla/5.0'}));print('LIVE karte',r.status)
print('LIVE Z',u.urlopen('https://alpenexperte.de/content/obere-firstalm/index.html').geturl())
B=[]
for x in re.findall('<loc>(.*?)</loc>',u.urlopen('https://alpenexperte.de/sitemap.xml').read().decode()):
    if u.urlopen(x).geturl()!=x: B.append(x)
print('LIVE umgeleitet',B)
