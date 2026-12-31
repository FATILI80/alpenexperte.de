import urllib.request
for u in ['https://www.berggasthaus-riederstein-am-galaun.de/','https://www.berggasthaus-riederstein-am-galaun.de/kontakt','https://bavaria.travel/accessible-holidays/','https://www.klosterstueberl-fischbachau.de/','https://alpenexperte.de/api/jetzt']:
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}),timeout=25); t=r.read().decode('utf8','ignore'); import re
        print('LIVE',r.status,u,r.geturl(),re.findall('<title>(.*?)</title>',t,re.S)[:1], [x for x in re.findall(r'href="([^"]+)"',t) if re.search('kontakt|impress|ffnung',x,re.I)][:6], re.findall(r'"rodel.{0,200}',t)[:1])
    except Exception as e: print('LIVE X',u,e)
