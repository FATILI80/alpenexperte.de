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
for n,u in [('ag19','https://digi.bib.uni-mannheim.de/~jkamlah/Handbuch_dt_AG_old/Auflage_15-24/1006345701_191900231/pdf/1006345701_1203.pdf'),('ag33','https://digi.bib.uni-mannheim.de/~jkamlah/Handbuch_dt_AG_old/Auflage_25-45/1006345701_193300382/pdf/1006345701_0399.pdf'),('ag19b','https://digi.bib.uni-mannheim.de/~jkamlah/Handbuch_dt_AG_old/Auflage_15-24/1006345701_191900232/pdf/1006345701_1203.pdf'),('agdir','https://digi.bib.uni-mannheim.de/~jkamlah/Handbuch_dt_AG_old/'),('agdir2','https://digi.bib.uni-mannheim.de/~jkamlah/Handbuch_dt_AG_old/Auflage_15-24/'),
('polraise','https://www.stmelf.bayern.de/wald/waldschutz/waldbericht-und-kronenzustandserhebung-waldzustand-in'),('stmelf2','https://www.stmelf.bayern.de/wald/waldschutz/waldbericht-und-kronenzustandserhebung-waldzustand-in/index.html'),
('merkur','https://www.merkur.de/lokales/region-miesbach/miesbach-ort29062/landschaftsschutz-kreistag-schlaegt-gemeinsam-neuen-weg-ein-94552401.html'),('ps','https://www.landkreis-miesbach.de/media/custom/2823_6641_1.PDF?1763630337'),('regb','https://www.regierung.oberbayern.bayern.de/mam/dokumente/bereich5/sg51/natura2000/mpl-entwuerfe/8137_301_n_wattersdorf_rt.pdf'),('davbus','https://www.alpenverein-muenchen-oberland.de/umwelt/mit-bahn-und-bus-in-die-berge'),('brb','https://www.brb.de/de/strecken-fahrplaene/oberland')]: hol(u,n)
