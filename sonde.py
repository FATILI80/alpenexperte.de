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
def such(u,pat,n=14):
    try:
        r=requests.get(u,headers=UA,timeout=60); L=re.findall(r'<loc>(.*?)</loc>',r.text) or re.findall(r'href="([^"]+)"',r.text)
        T=[x for x in dict.fromkeys(L) if re.search(pat,x,re.I)]
        print('LIVE SITEMAP',r.status_code,len(L),u); [print('LIVE    ',html.unescape(x)) for x in T[:n]]
        return r.text
    except Exception as e: print('LIVE SITEMAP XX',u,type(e).__name__); return ''
t=requests.get('https://www.tegernsee.com/sitemap.xml',headers=UA,timeout=60).text
for u in re.findall(r'<loc>(.*?)</loc>',t): such(html.unescape(u),r'leonhard|paragl|gleitsch|nordic|walking|flieg|sutten',30)
such('https://www.alpenbahnen-spitzingsee.de/',r'funslope|highlight|snowpark|park|skigebiet',25)
such('https://www.lwf.bayern.de/',r'merkbl|publika|waldzustand|wissenstransfer',25)
such('https://www.campagnolo.com/sitemap_index.xml',r'de-de|ekar',10)
for n,u in [('dav_notruf','https://www.alpenverein.de/artikel/notruf-und-rettung-in-den-alpen_3802c636-0bd1-4f83-a33a-e9b266bd51d8'),('dav_seile','https://www.alpenverein.de/artikel/bergseile_9e6e4e17-e227-4875-8b13-ceba229946a3'),('dav_unfall','https://www.alpenverein.de/artikel/unfallzahlen-auf-hoechststand_3c5df368-d9c5-41a6-866f-437d192661b1'),('dav_bus','https://www.alpenverein.de/verband/bergsport/sicherheitsforschung/bergunfallstatistik'),('dav_12','https://www.alpenverein.de/verband/bergsport/sicherheitsforschung/bergunfallstatistik/bergunfallstatistik-2012-13'),('dav_14','https://www.alpenverein.de/verband/bergsport/sicherheitsforschung/bergunfallstatistik/bergunfallstatistik-2014-15'),
('dav_ava','https://www.alpenverein.de/verband/services/alpenvereinaktiv-com'),('ava1','https://www.alpenvereinaktiv.com'),('ava2','https://www.alpenvereinaktiv.com/de/tour/sportklettern-an-der-krettenburg/801954409/'),('ava3','https://www.alpenvereinaktiv.com/de/touren/'),
('alm_recht','https://www.tirol.gv.at/landwirtschaft-forstwirtschaft/agrar/agrarrecht/almschutz/rechtsgrundlagen-fuer-den-almschutz/'),('lko3','https://tirol.lko.at/sicher-unterwegs-auf-tirols-almen+2400+4405074'),('lko4','https://tirol.lko.at/sicher-unterwegs-auf-tirols-almen+2400+4422321'),
('apian','https://bayernlabs.bayern.de/mam/ldbv/dateien/philipp_apian_die_gro%C3%9Fe_karte_bf.pdf'),('anl_moor','https://www.anl.bayern.de/publikationen/anliegen/doc/an42121demartin_et_al_2020_klip_moore.pdf'),('moorachse','https://www.lra-toelz.de/buergerservice/themen-a-z/toelzer-moorachse/'),('moorachse2','https://www.lra-toelz.de/de/buergerservice/themen-a-z/toelzer-moorachse/'),
('auss1','https://aussiedlerbote.de/en/munich-man-falls-150-meters-down-a-mountain-and-dies'),('auss2','https://aussiedlerbote.de/en/several-mountain-accidents-over-the-weekend-injured-and-dead'),
('lwf_a','https://www.lwf.bayern.de/mam/cms04/wissenstransfer/dateien/mb49_amphibien_rz_web_bf.pdf'),('lwf_b','https://www.lwf.bayern.de/mam/cms04/wissenstransfer/dateien/mb49_amphibien_bf.pdf'),('lwf_c','https://www.lwf.bayern.de/mam/cms04/service/dateien/mb49_amphibien_bf.pdf'),('lwf_wze','https://www.lwf.bayern.de/boden-klima/waldzustandserhebung/index.php'),('lwf_wze2','https://www.lwf.bayern.de/boden-klima/waldzustandserhebung/index.html'),('forstwz','https://www.forst.bayern.de/waldzustand'),
('pm26','https://www.stmelf.bayern.de/service/presse/pm/2026/index.html'),('pm26b','https://www.stmelf.bayern.de/service/presse/pressemitteilungen/index.html'),('bypm','https://www.bayern.de/presse/pressemitteilungen/'),('wz26c','https://www.stmelf.bayern.de/mam/cms01/wald/forstverwaltung/dateien/waldbericht_2026_bf.pdf'),('wz26d','https://www.stmelf.bayern.de/mam/cms01/wald/forstverwaltung/dateien/waldzustandsbericht_2026_bf.pdf'),('wz26e','https://www.stmelf.bayern.de/wald/forstverwaltung/waldbericht/index.html'),
('teg_gsott','https://www.tegernsee.com/pois/museum-im-gsotthaber-hof'),('teg_nordic','https://www.tegernsee.com/gesundheit-wellness/nordic-aktiv'),('teg_brauch','https://www.tegernsee.com/kultur-tradition/brauchtum'),('teg_sonst','https://www.tegernsee.com/aktiv/sonstiges'),
('dwdw','https://www.dwd.de/DE/service/lexikon/Functions/glossar.html?lv2=102936'),('spitz_h','https://www.alpenbahnen-spitzingsee.de/de/highlights-im-skigebiet.html'),('uma2','https://digi.bib.uni-mannheim.de/~jkamlah/Handbuch_dt_AG/'),('uma3','https://digi.bib.uni-mannheim.de/periodika/'),
('wallbg','https://www.wallbergbahn.de/'),('kreuth','https://www.gemeinde-kreuth.de/'),('paten3','https://www.paten-der-nacht.de/projekte/'),('en_info','https://www.earth-night.info/mitmachen/')]: hol(u,n)
x=open('daten/dwdw.txt').read() if os.path.exists('daten/dwdw.txt') else ''
print('LIVE DWD',re.findall(r'.{0,30}indchill.{0,60}',x)[:4])
r=requests.get('https://www.dwd.de/DE/service/lexikon/Functions/glossar.html?lv2=102936',headers=UA,timeout=60); print('LIVE DWD-Link',re.findall(r'href="([^"]+)"[^>]*>\s*[^<]*[Ww]indchill',r.text)[:3], re.findall(r'href="([^"]+)"[^>]*>\s*[^<]*efühlte',r.text)[:3])
