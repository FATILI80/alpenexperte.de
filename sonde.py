import requests,re,html
H={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36','Accept-Language':'de'}
def show(u,k,w=300,n=5):
    try:
        r=requests.get(u,headers=H,timeout=30); print('LIVE ##',r.status_code,r.url,len(r.content))
        t=re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>',' ',r.content.decode('utf8','replace')); L=[x for x in sorted(set(re.findall(r'href="([^"]+)"',t))) if re.search('rodel|anfahrt|anreise|weg|winter|rotwand',x)][:12]
        t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t))); last=-9999;c=0
        for m in re.finditer(k,t):
            if m.start()-last>w and c<n: print('LIVE  >',t[max(0,m.start()-150):m.start()+w]); last=m.start(); c+=1
        print('LIVE  L',L)
    except Exception as e: print('LIVE ##',u,repr(e)[:90])
R='[Rr]odel'
show('https://www.firstalm.de/','Minuten|Spitzingsattel|Gehzeit')
show('https://www.firstalm.de/anfahrt','Minuten|Spitzingsattel|Gehzeit')
show('https://www.obere-firstalm.de/','Minuten|Spitzingsattel|Gehzeit')
show('https://www.wildkogel-arena.at/de/winter/rodeln.html','14 ?km|1\\.?300|Höhen')
show('https://www.wildkogel-arena.at/de/rodeln','14 ?km|1\\.?300|Höhen')
show('https://www.rotwandhaus.de/','1\\.?737|Rodel|Winter')
show('https://www.aueralm.de/',R); show('https://www.aueralm.de/winter',R)
show('https://www.neureuth.com/',R); show('https://www.hirschberghaus.de/',R)
show('https://www.tegernsee.com/rodeln',R+'.{0,80}(km|Meter)|Aueralm|Hirschberg|Neureuth',400,9)
show('https://www.tegernsee-schliersee.de/rodeln','Aueralm|Hirschberg|Neureuth|Riederstein|Rotwand',400,9)
show('https://www.tegernsee.com/aktiv/winter/rodeln','Aueralm|Hirschberg|Neureuth|Riederstein',400,9)
show('https://www.alpenverein-muenchen-oberland.de/huetten/alpenvereinshuetten/albert-link-huette','Spitzingsee.{0,60}(Min|Std|Stunde)|Kinderwagen|Gehzeit|Aufstieg')
show('https://maps.tirol.gv.at/','x')
show('https://www.thiersee.at/','342|Erzherzog')
show('https://www.alpbachtal.at/de/sommer/rad-und-mountainbike/mountainbike/erzherzog-johann-klause','342|Klause')
