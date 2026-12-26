import requests,re,html,io
H={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36','Accept-Language':'de'}
def txt(u):
    r=requests.get(u,headers=H,timeout=30); t=r.content.decode('utf8','replace')
    ln=re.findall(r'href="([^"]+)"',t); t=re.sub(r'(?s)<(script|style|nav|header|footer)[^>]*>.*?</\1>',' ',t)
    return r.status_code,r.url,re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t))),ln
def show(u,k,w=300,n=8):
    try:
        s,v,t,l=txt(u); print('LIVE ##',s,v,len(t)); last=-9999; c=0
        for m in re.finditer(k,t):
            if m.start()-last>w and c<n: print('LIVE  >',t[max(0,m.start()-120):m.start()+w]); last=m.start(); c+=1
        return l
    except Exception as e: print('LIVE ##',u,repr(e)[:100]); return []
show('https://www.schliersee.de/sommer/kultur-lebensart/museen/','Heimatmuseum|ffnungszeit|Eintritt|Uhr',500)
l=show('https://www.schliersee.de/','Seen')
print('LIVE L',[x for x in sorted(set(l)) if re.search('see|wander|winter|park|wetter|familie|kirch',x)][:90])
show('https://www.monte-mare.de/tegernsee/saunaschiff-irmingard','1925|Schulschiff|Schiff',500,3)
show('https://www.schliersbergalm.de/oeffnungszeiten.html','.',900,1)
show('https://www.schliersbergalm.de/kontakt.html','.',300,1)
for u in ['https://www.schliersee.de/sommer/unsere-seen/','https://www.schliersee.de/sommer/schliersee-erleben/unsere-seen/','https://www.schliersee.de/sommer/unsere-seen/spitzingsee/','https://www.schliersee.de/winter/','https://www.schliersee.de/winter/winterwandern/','https://www.schliersee.de/sommer/kultur-lebensart/kirchen/','https://www.schliersee.de/sommer/service-information/schlechtwetter/']:
    show(u,'Spitzingsee|Baden|geräumt|Rundweg|Strandbad|Spielplatz',350,7)
for u in ['https://www.tegernsee-schliersee.de/winterwandern','https://www.tegernsee-schliersee.de/spitzingsee','https://www.tegernsee-schliersee.de/schliersee','https://www.tegernsee-schliersee.de/a-rundweg-um-den-schliersee','https://www.tegernsee-schliersee.de/tegernsee','https://www.wwa-ro.bayern.de/fluesse_seen/massnahmen/spitzingsee/index.htm','https://www.erzbistum-muenchen.de/pfarrei/pv-oberes-leitzachtal/cont/73094','https://www.kloster-birkenstein.de/','https://www.birkenstein-wallfahrt.de/','https://www.arme-schulschwestern.de/birkenstein','https://www.fischbachau.de/birkenstein','https://www.wildtierportal.bayern.de/rotwild','https://www.wildtierportal.bayern.de/wildtiere_bayern/098904/index.php']:
    show(u,'Spitzingsee|Rundweg|geräumt|km²|Tiefe|tief|1710|1673|Loreto|Brunft',350,6)
