import urllib.request as u,re
for x in ['https://alpenexperte.de/','https://alpenexperte.de/wetter-webcams.html','https://alpenexperte.de/content/heute/','https://alpenexperte.de/sitemap.xml']:
    r=u.urlopen(u.Request(x,headers={'User-Agent':'Mozilla/5.0'}),timeout=20);b=r.read();print('LIVE',x,r.status,len(b)//1024,'KB')
h=u.urlopen(u.Request('https://alpenexperte.de/',headers={'User-Agent':'Mozilla/5.0'})).read().decode()
s=re.search(r'<img[^>]*src="([^"]*logo[^"]*)"',h).group(1)
r=u.urlopen(u.Request('https://alpenexperte.de/'+s.lstrip('/'),headers={'User-Agent':'Mozilla/5.0'}));print('LIVE logo',s,r.status,r.headers['content-type'],len(r.read()))
try:
    r=u.urlopen(u.Request('https://14-tage-wettervorhersage.de/news/thema/191120/',headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read().decode('utf8','ignore');t=re.sub(r'(?s)<(script|style).*?</\1>|<[^>]+>',' ',r);t=re.sub(r'\s+',' ',t);print('LIVE foehn',re.search('<title>(.*?)</title>',r,re.S).group(1));
    for m in list(re.finditer('Deutscher Wetterdienst|DWD|Thema des Tages|Orkan',t))[:8]: print('LIVE ..',t[max(0,m.start()-90):m.end()+90])
except Exception as e: print('LIVE foehn',e)
