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
for n,u in [('nwbremen','https://lsb-bremen.vibss.de/fileadmin/Medienablage/Sportpraxis/PH_Praevention/PH_P_HKS_TN-Info_10_Regeln_der_Nordic-Walking-Technik.pdf'),('nwbb','https://lsb-brandenburg.vibss.de:443/fileadmin/Medienablage/Sportpraxis/PH_Sport_der_Aelteren/Fitness/2008_Nordic_Walking_-_6_Lernschritte_zum_Ziel.pdf'),
('ap1','https://www.ldbv.bayern.de/mam/ldbv/dateien/philipp_apian_die_gro%C3%9Fe_karte_bf.pdf'),('ap2','https://www.ldbv.bayern.de/mam/ldbv/dateien/philipp_apian_die_grosse_karte_bf.pdf'),('ap3','https://www.ldbv.bayern.de/mam/ldbv/dateien/philipp_apian_erster_vermesser_und_kartograf_bayerns_bf.pdf'),('ap4','https://opus.bibliothek.uni-augsburg.de/opus4/files/40887/40887.pdf'),('ap5','https://www.historisches-lexikon-bayerns.de/Lexikon/Landesaufnahme_(Fr%C3%BChe_Neuzeit)'),('ap6','https://www.deutsche-biographie.de/sfz1121.html'),
('moor1','https://www.lfu.bayern.de/natur/moore/index.htm'),('moor2','https://www.lfu.bayern.de/natur/moore/renaturierung/index.htm'),('moor3','https://www.lfu.bayern.de/natur/moore/moorrenaturierung/index.htm'),('moor4','https://www.lbv.de/naturschutz/lebensraeume-schuetzen/moore/'),('moor5','https://www.lra-toelz.de/de/buergerservice/themen-a-z/toelzer-moorachse/projekte/'),('moor6','https://www.moore.bayern.de/'),
('fs21','https://alpenverein.de/files/DAV-Unfallstatistik-Fact-Sheet-2021_32935.pdf'),('fs22','https://alpenverein.de/files/unfallstatistik-fact-sheet-2022.pdf'),
('nws','https://www.weather.gov/safety/cold-faqs'),('nws2','https://www.weather.gov/media/epz/wxcalc/windChill.pdf'),('nws3','https://www.weather.gov/safety/cold-wind-chill-chart'),
('kuf','https://www.kufstein.com/de/tours/naturrodelbahn-kala-alm.html'),('tegmus','https://www.tegernsee.com/kultur-tradition/museen'),('en','https://www.earth-night.info/'),('ris','https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=LrT&Gesetzesnummer=20000831'),
('bypm24','https://www.stmfh.bayern.de/internet/stmf/aktuelles/pressemitteilungen/25491/'),('ike1','https://www.ike.bayern.de/verzeichnis/index.html'),('ike2','https://www.ike.bayern.de/verzeichnis/index.php')]: hol(u,n)
r=requests.get('https://www.bayern.de/pdf/printpdf.php?id=148894',headers=H,timeout=60); print('LIVE ike',r.status_code,len(r.content),r.headers.get('content-type')); open('daten/ike2.bin','wb').write(r.content)
def links(u,pat,n=20):
    try:
        r=requests.get(u,headers=UA,timeout=60); T=[(html.unescape(a),re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',b)).strip()[:80]) for a,b in re.findall(r'(?s)href="([^"]+)"[^>]*>(.*?)</a>',r.text)]
        for a,b in list(dict.fromkeys(x for x in T if re.search(pat,x[0]+' '+x[1],re.I)))[:n]: print('LIVE   ',a,'|',b)
    except Exception as e: print('LIVE XX',u,type(e).__name__)
links('https://www.lfu.bayern.de/natur/moore/index.htm',r'moor|renatur'); links('https://www.ike.bayern.de/',r'verzeichnis|leonh'); links('https://www.ike.bayern.de/verzeichnis/index.html',r'leonh|kreuth')
