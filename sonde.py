import urllib.request,re,html
def tx(u):
    h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) Chrome/130','Accept-Language':'de'}),timeout=25).read().decode('utf8','ignore'); return h,re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',re.sub(r'<(script|style).*?</\1>',' ',h,flags=re.S))))
for u,k,n in [('https://www.forsthausvalepp.de/oeffnungszeiten.html','31.',1100),('https://www.forsthausvalepp.de/oeffnungszeiten.html','ffnungszeiten |',900),('https://www.forsthausvalepp.de/kontakt.html','jedes Wochenende',900),('https://www.winklstueberl.de/','Hier finden Sie uns',800),('https://www.klosterhof-bayrischzell.com/','Uhr',500),('https://www.monte-mare.de/de/tegernsee.html','ffnungszeiten',900),('https://www.lantenhammer.de/erlebnisdestillerie/','Uhr',700),('https://www.lantenhammer.de/','Uhr',500)]:
    try: h,t=tx(u); i=max(0,t.find(k)-300); print('LIVE §',u,'::',t[i:i+n])
    except Exception as e: print('LIVE §',u,repr(e)[:80])
