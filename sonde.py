import urllib.request,re,html
def tx(u):
    r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) Chrome/130','Accept-Language':'de'}),timeout=30); h=r.read().decode('utf8','ignore'); h=re.sub(r'<(script|style|nav).*?</\1>',' ',h,flags=re.S); return h,re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',h)))
for u,k,n in [('https://www.wallbergbahn.de/de/die-rodelbahn.html','6,5 km',2600),('https://www.wallbergbahn.de/de/infos-zur-rodelbahn.html','Rodel',2500),
 ('https://www.alpenbahnen-spitzingsee.de/de/highlights-im-skigebiet.html','Highlights',2600),('https://www.alpenbahnen-spitzingsee.de/de/pistenstatus.html','Piste',1800),('https://www.alpenbahnen-spitzingsee.de/de/liftstatus.html','Lift',1800),
 ('https://www.brauneck-bergbahn.de/de/pistenstatus.html','Weltcupabfahrt',1500),('https://www.brauneck-bergbahn.de/de/liftstatus.html','Lift',1600),
 ('https://www.wendelsteinbahn.de/skigebiet','Skigebiet',2500),('https://www.wendelsteinbahn.de/wintersaison','Skigebiet',2500),
 ('https://oedberg.de/familien-ski-resort-oedberg/','geöffnet',3000),('https://oedberg.de/','geöffnet',1500),
 ('https://www.christlum.at/skigebiet','Skigebiet',2500),('https://www.hirschberglifte.de/lifte.html','Lifte',1500),('https://www.hirschberglifte.de/hauptseite.html','Unter',1300),
 ('https://www.kirchberglifte.de/','ift',1500),('https://www.der-blomberg.de/','odel',2500),('https://www.sudelfeld.de/skigebiet-sudelfeld/','Lifte',1500),('https://www.wallbergbahn.de/de/skifahren.html','ki',1500),('https://www.tegernsee.com/skigebiete','ki',1500)]:
    try:
        h,t=tx(u); i=max(0,t.find(k)-60); print('LIVE §',u,'::',t[i:i+n])
        if 'wendelstein' in u or 'wallberg' in u or 'blomberg' in u: print('LIVE links',sorted(set(re.findall(r'href="([^"]*(?:ski|pist|rodel|winter)[^"]*)"',h)))[:25])
    except Exception as e: print('LIVE §',u,repr(e)[:80])
