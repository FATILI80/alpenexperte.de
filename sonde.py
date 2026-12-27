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

L=['https://climate.weather.gc.ca/glossary_e.html', 'https://efa.mvv-muenchen.de/ttb2/mvv_19360___H_s27_1.pdf', 'https://efa.mvv-muenchen.de/ttb2/mvv_19362___H_s27_1.pdf', 'https://efa.mvv-muenchen.de/ttb2/mvv_19365___H_s27_1.pdf', 'https://ils-rosenheim.de/', 'https://planetarycomputer.microsoft.com/dataset/landsat-c2-l2', 'https://tegernseerstimme.de/toedlicher-unfall-an-der-brecherspitz-32-jaehriger-tot/', 'https://www.alpenverein.de/artikel/bergseile_9e6e4e17-e227-4875-8b13-ceba229946a3', 'https://www.alpenverein.de/artikel/notruf-und-rettung-in-den-alpen_3802c636-0bd1-4f83-a33a-e9b266bd51d8', 'https://www.alpenverein.de/verband/natur-und-klima/natur/naturschutzverfahren-und-raumordnung/massive-einschraenkungen-zum-radfahren-in-landschaftsschutzgebieten-im-landkreis-miesbach-vorgesehen', 'https://www.anl.bayern.de/publikationen/anliegen/doc/an42121demartin_et_al_2020_klip_moore.pdf', 'https://www.bayern.de/pdf/printpdf.php?id=134141', 'https://www.brb.de/de/fahrplaene/linienuebersicht-fahrplaene', 'https://www.campagnolo.com/de-de/ekar-gt-gruppe/', 'https://www.digitale-sammlungen.de/de/details/bsb00105818', 'https://www.dinmedia.de/en/standard/din-en-958/380548267', 'https://www.earth-night.info/', 'https://www.helsana.ch/de/blog/koerper/bewegung/nordic-walking-technik.html', 'https://www.ike.bayern.de/verzeichnis/000822/index.html', 'https://www.kufstein.com/de/tours/naturrodelbahn-kala-alm.html', 'https://www.landkreis-miesbach.de/Bauen-Sicherheit-Umwelt/Umwelt-und-Naturschutz/Ausweisungsverfahren-Landschaftsschutzgebiete/', 'https://www.ldbv.bayern.de/mam/ldbv/dateien/philipp_apian_die_gro%C3%9Fe_karte_bf.pdf', 'https://www.lfu.bayern.de/natur/natura2000_managementplaene/8027_8672/doc/8336_371/karten/de8336371_k_karte2_04_ffin_nfin.pdf', 'https://www.lra-toelz.de/de/buergerservice/themen-a-z/toelzer-moorachse/', 'https://www.lwf.bayern.de/service/publikationen/lwf_merkblatt/273965/index.php', 'https://www.merkur.de/lokales/region-miesbach/miesbach-ort29062/landschaftsschutz-kreistag-schlaegt-gemeinsam-neuen-weg-ein-94552401.html', 'https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=LrT&Gesetzesnummer=20000831', 'https://www.sonntagsblatt.de/artikel/epd/waldbericht-naturschuetzer-fordern-mehr-foerster-bayern', 'https://www.stmelf.bayern.de/wald/waldschutz/waldbericht-und-kronenzustandserhebung-waldzustand-in/index.html', 'https://www.tegernsee.com/aktiv/sonstiges/paragliding', 'https://www.tegernsee.com/gesundheit-wellness/nordic-aktiv', 'https://www.tegernsee.com/kultur-tradition/museen', 'https://www.tegernsee.com/pois/startplatz-fuer-drachen-und-gleitschirmflieger', 'https://www.tegernsee.com/veranstaltungen/leonhardifahrt-kreuth', 'https://www.usgs.gov/landsat-missions/landsat-collection-2-surface-temperature', 'https://www.wallbergbahn.de/de/skirouten.html', 'https://www.weather.gov/safety/cold-faqs']
b=0
for u in L:
    try:
        r=requests.get(u,headers=UA,timeout=60); ok=r.status_code==200
        if not ok: b+=1; print('LIVE Link',r.status_code,u)
        elif r.url.rstrip('/')!=u.rstrip('/'): print('LIVE weiter',u[:110],'->',r.url[:150])
    except Exception as e: b+=1; print('LIVE Link FEHLER',u,type(e).__name__)
print('LIVE neue Quellenlinks',len(L),'auffaellig',b)
for n,u in [('ruod','https://www.digitale-sammlungen.de/de/details/bsb00105818'),('ruod2','https://app.digitale-sammlungen.de/bookshelf/bsb00105818'),('ruod3','https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb00105818/manifest'),('brbl','https://www.brb.de/de/fahrplaene/linienuebersicht-fahrplaene')]: hol(u,n)
