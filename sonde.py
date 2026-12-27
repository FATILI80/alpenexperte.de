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
r=requests.get('https://www.lwf.bayern.de/service/publikationen/012448/index.php',headers=UA,timeout=40); t=r.text; i=t.find('Merkblatt 49'); print('LIVE LWF49',re.findall(r'href="([^"]+)"',t[max(0,i-1500):i+1800]))
for x in dict.fromkeys(re.findall(r'href="([^"]*(?:lwf_merkblatt|mb-?49)[^"]*)"',t[max(0,i-1500):i+1800])): hol('https://www.lwf.bayern.de'+x if x.startswith('/') else x,'lwf49_'+re.sub(r'\W','',x)[-20:])
for n,u in [('mvv360','https://efa.mvv-muenchen.de/ttb2/mvv_19360___H_s27_1.pdf'),('mvv361','https://efa.mvv-muenchen.de/ttb2/mvv_19361___H_s27_1.pdf'),('mvv356','https://efa.mvv-muenchen.de/ttb2/mvv_19356___H_s27_1.pdf'),('netz','https://www.alpenverein-muenchen-oberland.de/uploads/images/mHHnkg3WjZkU16C84XpGng/netz-oberland-2026-05-03.pdf'),('ike','https://www.bayern.de/pdf/printpdf.php?id=148894'),('lk_kt2','https://www.landkreis-miesbach.de/Landratsamt-Verwaltung-Aktuelles/Aktuelles-und-Presse-/Pressemitteilungen/Kreistag-stellt-Weichen-f%C3%BCr-die-Zukunft-des-Landkreises.php?object=tx,2716.5.1&ModID=7&FID=2823.6060.1'),('mobnw','https://www.mobilesport.ch/assets/lbwp-cdn/mobilesport/files/2011/03/Hm_pb_44_Nordicwalking_1_d.pdf'),('valepp_teg','https://www.tegernsee.com/gastronomie/forsthaus-valepp'),('moni','https://www.moni-alm.de/'),('valmaut','https://www.gemeinde-rottach-egern.de/'),('servusv','https://servus-schliersee.de/en/forsthaus-valepp/'),('davcampde','https://www.campagnolo.com/de-de/ekar-gt-gruppe/'),('mountw','https://www.wallbergbahn.de/de/skirouten.html')]: hol(u,n)
s=requests.get('https://www.tegernsee.com/anreise-verkehr',headers=UA,timeout=40); print('LIVE teg anreise',s.status_code)
