import requests,re,html
U=['https://www.monte-mare.de/de/tegernsee.html','https://www.monte-mare.de/de/tegernsee/oeffnungszeiten-preise.html','https://www.monte-mare.de/tegernsee',
'https://www.museumtegernseertal.de/','https://www.hausham.de/de/freizeit/museen/bergbaumuseum/','https://www.tegernsee-schliersee.de/e-schlierseer-heimatmuseum','https://museen-in-bayern.de/en/museums/museum-details/heimatmuseum-schliersee','https://museen-in-bayern.de/en/museums/museum-details/museum-tegernseer-tal',
'https://www.tegernsee.com/a-warmfreibad-kreuth','https://www.lantenhammer.de/pages/erlebnis-destillerie','https://www.lantenhammer.de/pages/standorte',
'https://www.schliersbergalm.de/','https://www.schliersbergalm.de/freizeit/','https://www.schliersbergalm.de/alpenrodelbahn/','https://www.hoehenrausch.de/wandern/kinder/spitzingsee/','https://www.tegernsee-schliersee.de/a-spitzingsee-rundweg','https://www.tegernsee-schliersee.de/a-rundweg-spitzingsee','https://www.tegernsee-schliersee.de/urlaub-mit-hund','https://www.tegernsee.com/urlaub-mit-hund','https://www.rottach-egern.de/hunde','https://www.gkd.bayern.de/de/seen/wassertemperatur/isar/spitzingsee-18201303','https://www.alpenverein-muenchen-oberland.de/huetten/alpenvereinshuetten/albert-link-huette','https://www.tegernsee-schliersee.de/a-parkstrandbad-schliersee','https://www.tegernsee-schliersee.de/a-rundweg-um-den-schliersee']
H={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36','Accept-Language':'de'}
K=r'ffnungszeit|geöffnet|geschlossen|Uhr|Kinderwagen|Hund|1925|Irmingard|Höhenmeter|\bkm\b|Eintritt|kostenlos|frei|20 ?°|20 Grad|Führung|Rodel|Spielplatz|Minigolf|Trampolin|Termin|Vereinbarung|open'
for u in U:
    try:
        r=requests.get(u,headers=H,timeout=25); t=r.content.decode('utf8','replace')
        links=sorted(set(re.findall(r'href="([^"]*(?:oeffn|preise|hund|rodel|alpenroller|heimatmuseum|kinderwagen|spitzingsee)[^"]*)"',t)))[:14]
        t=re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>',' ',t); L=[re.sub(r'\s+',' ',html.unescape(x)).strip() for x in re.split(r'<[^>]+>',t)]; L=[x for x in L if x]
        print('LIVE ##',r.status_code,u,'->',r.url,len(L)); out=[]; 
        for i,x in enumerate(L):
            if re.search(K,x): out+=[j for j in (i-1,i,i+1) if 0<=j<len(L)]
        s=' | '.join(L[j][:260] for j in sorted(set(out)))
        print('LIVE   ',s[:2300]); print('LIVE   links',links)
    except Exception as e: print('LIVE ##',u,repr(e)[:120])
