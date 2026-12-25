import urllib.request,re,html
def tx(u):
    r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) Chrome/130','Accept-Language':'de'}),timeout=30); h=r.read().decode('utf8','ignore'); h=re.sub(r'<(script|style|nav).*?</\1>',' ',h,flags=re.S); return h,re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',h)))

for u,k,n in [('https://www.der-blomberg.de/winterrodeln','odel',3500),('https://www.der-blomberg.de/nachtrodeln','odel',2500),('https://www.der-blomberg.de/winter-2026','odel',2500),('https://www.wendelsteinbahn.de/skigebiet-wendelstein-2','Skigebiet Wendelstein',4000),('https://www.christlum.at/skigebiet','Abfahrten 1',1200),('https://www.brauneck-bergbahn.de/de/skigebiet.html','ki',2500),('https://www.wildkogel-arena.at/de/aktivitaeten-erleben/rodeln.html','im Überblick',2500),('https://www.hocheck.com/angebote/winter-angebote/winterrodelbahn/','3 km lang',1500),('https://www.sudelfeld.de/pistenplan/','31 Kilo',900)]:
    try:
        h,t=tx(u); i=max(0,t.find(k)-60); print('LIVE §',u,'::',t[i:i+n])
    except Exception as e: print('LIVE §',u,repr(e)[:80])
