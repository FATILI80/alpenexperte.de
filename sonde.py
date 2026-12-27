import requests
for u in ('https://voibos.rechenraum.com/voibos/voibos?name=hoehenservice&Koordinate=12.0914573,47.5671406&CRS=4326','https://voibos.rechenraum.com/voibos/voibos?name=hoehenservice&Koordinate=47.5671406,12.0914573&CRS=4326','https://www.geoland.at/','https://www.geoland.at/webgisviewer/geoland/map/Geoland_Viewer/Geoland','https://www.lyraalm.de/','https://www.lyra-alm-spitzingsee.de/','https://www.tegernsee-schliersee.de/a-lyra-alm','https://www.tegernsee-schliersee.de/a-lyraalm','https://www.alpenbahnen-spitzingsee.de/','https://www.alpenbahnen-spitzingsee.de/winter/huetten'):
    try:
        r=requests.get(u,headers={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129 Safari/537.36','Accept-Language':'de'},timeout=30); print('LIVE',r.status_code,u,'->',r.url[:90],'|',r.text[:230].replace('\n',' ')); 
        import re
        t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style).*?</\1>','',r.text,flags=re.S)))
        for m in list(re.finditer(r'[Ll]yra',t))[:6]: print('LIVE     …',t[max(0,m.start()-120):m.end()+220])
    except Exception as e: print('LIVE FEHLER',u,type(e).__name__,str(e)[:90])
