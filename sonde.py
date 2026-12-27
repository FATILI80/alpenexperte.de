import requests,re,time,json,os,html
os.makedirs('daten',exist_ok=True)
H={'User-Agent':'alpenexperte.de Datenpruefung/1.0 (+https://alpenexperte.de)','Cache-Control':'no-cache'}
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129 Safari/537.36','Accept-Language':'de,en;q=0.7'}
def hol(u,name=None,n=2,to=45):
    for i in range(n):
        try:
            r=requests.get(u,headers=UA,timeout=to,allow_redirects=True); break
        except Exception as e:
            r=None; f=type(e).__name__; time.sleep(3)
    if r is None: print('LIVE XX',f,u); return None
    ct=r.headers.get('content-type','')
    if name:
        if 'pdf' in ct or r.content[:4]==b'%PDF': open('daten/'+name+'.pdf','wb').write(r.content)
        else:
            t=r.text; x=re.sub(r'(?s)<(script|style|noscript)[^>]*>.*?</\1>',' ',t); L=re.findall(r'href="([^"]+)"',t); x=html.unescape(re.sub(r'<[^>]+>',' ',x)); open('daten/'+name+'.txt','w',encoding='utf8').write(u+'\n'+re.sub(r'\s+',' ',x)+'\nLINKS\n'+'\n'.join(sorted(set(L))))
    ti=re.search(r'(?s)<title[^>]*>(.*?)</title>',r.text) if 'html' in ct else None
    print('LIVE',r.status_code,len(r.content),u,('-> '+r.url) if r.url!=u else '','|',re.sub(r'\s+',' ',ti.group(1)).strip()[:90] if ti else ct[:30])
    return r
def links(u,pat,n=14):
    try:
        r=requests.get(u,headers=UA,timeout=60); L=re.findall(r'href="([^"]+)"[^>]*>(.*?)</a>',r.text,re.S)
        T=[(html.unescape(a),re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',b)).strip()[:80]) for a,b in L if re.search(pat,a+' '+re.sub(r'<[^>]+>',' ',b),re.I)]
        print('LIVE LINKS',r.status_code,len(L),u); [print('LIVE    ',a,'|',b) for a,b in dict.fromkeys(T[:200]) if True][:n]
    except Exception as e: print('LIVE LINKS XX',u,type(e).__name__)
for u in ['https://www.merkur.de/suche/?tt=1&tx=&sb=&td=&fd=&qr=Brecherspitz+t%C3%B6dlich','https://www.br.de/nachrichten/suche?param=Brecherspitz','https://www.abendzeitung-muenchen.de/suche?q=Brecherspitz','https://www.sueddeutsche.de/suche?search=Brecherspitz','https://www.tegernseerstimme.de/?s=Brecherspitz','https://schlierseemagazin.de/?s=Brecherspitz','https://www.rosenheim24.de/suche/?qr=Brecherspitz','https://www.zeit.de/suche/index?q=Brecherspitz','https://www.ovb-online.de/suche/?qr=Brecherspitz','https://www.radio-alpenwelle.de/?s=Brecherspitz','https://www.alpin.de/suche.html?q=Brecherspitz','https://www.bergwacht-bayern.de/?s=Brecherspitz']: links(u,r'Brecherspitz',8)
for n,u in [('gruene','https://gruene-miesbach.de/2026/10/22/neuer-weg-beim-landschaftsschutz-im-landkreis-miesbach-erfolg-mit-augenmass/'),('lk_lsg','https://www.landkreis-miesbach.de/index.php?object=tx,2716.5&ModID=7&FID=2823.5008.1'),('lk_such','https://www.landkreis-miesbach.de/index.php?ModID=255&FID=2823.1.1&search=Landschaftsschutzgebiet'),('bsz','https://www.bayerische-staatszeitung.de/staatszeitung/kommunales/detailansicht-kommunales/artikel/schlammschlacht-im-alpenidyll.html'),
('gc_wc','https://climate.weather.gc.ca/glossary_e.html'),('gc_wc2','https://www.canada.ca/en/environment-climate-change/services/weather-health/wind-chill-cold-weather/wind-chill-index.html'),
('ris1','https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=LrT&Gesetzesnummer=20000831'),('ris2','https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=LrT&Gesetzesnummer=20001067'),
('bavk','https://www.bavarikon.de/object/bav:BSB-CMS-0000000000002404'),('augs','https://opus.bibliothek.uni-augsburg.de/opus4/frontdoor/deliver/index/docId/40887/file/40887.pdf'),('icking','https://icking.de/_Resources/Persistent/7/b/4/2/7b42abb593e2efcc57d693e4294d0628abfc1fac/Gemeinde_Apian_Info_070414_3_.pdf'),
('teg_leo','https://www.tegernsee.com/kultur-tradition/brauchtum/brauchtumsfeste/leonhardifahrt-kreuth'),('teg_leo2','https://www.tegernsee.com/veranstaltungen/leonhardifahrt-kreuth'),('teg_par','https://www.tegernsee.com/aktiv/sonstiges/paragliding'),('teg_gs','https://www.tegernsee.com/pois/paragliding-tegernsee-gleitschirmschule'),('teg_start','https://www.tegernsee.com/pois/startplatz-fuer-drachen-und-gleitschirmflieger'),('teg_land','https://www.tegernsee.com/pois/landeplatz-fuer-gleitschirmflieger'),
('wb_ski','https://www.wallbergbahn.de/de/skirouten.html'),('lwf_pub','https://www.lwf.bayern.de/cms04/service/publikationen/index.php'),('lwf_wt','https://www.lwf.bayern.de/cms04/wissenstransfer/index.php'),
('campb','https://www.campagnolo.com/'),('campde','https://www.campagnolo.com/de-de/'),('campww','https://www.campagnolo.com/ww-de/'),('mobsp','https://www.mobilesport.ch/')]: hol(u,n)
links('https://www.lwf.bayern.de/cms04/service/publikationen/index.php',r'merkbl|mb-?49|amphib',20)
links('https://www.lwf.bayern.de/cms04/wissenstransfer/index.php',r'merkbl|amphib',20)
links('https://www.campagnolo.com/',r'ekar|gravel',10); links('https://www.campagnolo.com/de-de/',r'ekar|gravel',10)
links('https://www.landkreis-miesbach.de/',r'landschaftsschutz|LSG|Kreistag',15)
links('https://www.landkreis-miesbach.de/index.php?object=tx,2716.5&ModID=7&FID=2823.5008.1',r'landschaftsschutz|LSG|PDF|verordnung',40)
