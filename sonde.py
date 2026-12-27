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
B='https://www.landkreis-miesbach.de/Bauen-Sicherheit-Umwelt/Umwelt-und-Naturschutz/Ausweisungsverfahren-Landschaftsschutzgebiete/'
for n,u in [('lsg0',B),('lsg_h',B+'Hintergrundinformationen/'),('lsg_f',B+'FAQs/'),('lsg_2',B+'Unterlagen-2-Auslegung/'),('lsg_e',B+'Einwendungen/'),('lk_kt','https://www.landkreis-miesbach.de/index.php?object=tx,2716.5&ModID=7&FID=2823.6104.1'),('lk_pm','https://www.landkreis-miesbach.de/Landratsamt-Verwaltung-Aktuelles/Aktuelles-und-Presse-/Pressemitteilungen/'),
('ts1','https://tegernseerstimme.de/toedlicher-unfall-an-der-brecherspitz-32-jaehriger-tot/'),('ts2','https://tegernseerstimme.de/tod-an-brecherspitz/'),('ts_lsg','https://www.tegernseerstimme.de/?s=Landschaftsschutzgebiet'),
('lwf_ml','https://www.lwf.bayern.de/cms04/service/publikationen/012448/index.php'),('camp_ekgt','https://www.campagnolo.com/de-de/ekar-gt-gruppe/'),('camp_ekgt2','https://www.campagnolo.com/us-en/ekar-gt-groupset/'),
('dimb','https://www.dimb.de/2025/04/30/radfahrverbote-miesbach/'),('dimb2','https://www.dimb.de/?s=Miesbach'),('teg_tandem','https://www.tegernsee.com/pois/tandemfliegen-tegernsee'),('dav_lsg2','https://www.alpenverein.de/files/251219-sn-dav-lsg-miesbach.pdf')]: hol(u,n)
r=requests.get('https://gruene-miesbach.de/2026/10/22/neuer-weg-beim-landschaftsschutz-im-landkreis-miesbach-erfolg-mit-augenmass/',headers=UA,timeout=40); print('LIVE Merkur',[x for x in re.findall(r'href="([^"]+)"',r.text) if 'merkur' in x][:4])
for x in [x for x in re.findall(r'href="([^"]+)"',r.text) if 'merkur' in x][:2]: hol(html.unescape(x),'merkur_lsg')
r=requests.get('https://www.lwf.bayern.de/cms04/service/publikationen/012448/index.php',headers=UA,timeout=40)
for a,b in re.findall(r'(?s)href="([^"]+)"[^>]*>(.*?)</a>',r.text):
    b=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',b)).strip()
    if re.search(r'mphib|49|merkblatt',a+b,re.I): print('LIVE LWF',a,'|',b[:80])
s=requests.get('https://www.tegernseerstimme.de/?s=Landschaftsschutzgebiet',headers=UA,timeout=40).text
for a,b in dict.fromkeys(re.findall(r'(?s)href="(https://tegernseerstimme\.de/[^"]+)"[^>]*>(.*?)</a>',s)):
    b=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',b)).strip()
    if len(b)>25 and '{' not in b: print('LIVE TS',a,'|',b[:120])
