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
for n,u in [('aok','https://www.aok.de/pk/magazin/sport/fitness/nordic-walking-das-ideale-ausdauertraining/'),('helsana','https://www.helsana.ch/de/blog/themen/gesundheitstipps/nordic-walking-technik.html'),('kit','https://www.ifss.kit.edu/walking/downloads/(Nordic)Walking_bei_Schulter-_und_Nackenbeschwerden.pdf'),('dak','https://www.dak.de/dak/gesundheit/bewegung-und-sport/sportarten/nordic-walking-die-technik_14176'),('gvat','https://www.gesundheit.gv.at/leben/bewegung/sportarten/ganzjaehrige-sportarten/nordic-walking.html')]: hol(u,n)
t=requests.get('https://www.ike.bayern.de/verzeichnis/index.html',headers=UA,timeout=60); t.encoding='utf-8'; t=t.text
for m in list(re.finditer('Kreuther Leonhardifahrt',t))[:4]: print('LIVE IKE',re.findall(r'/verzeichnis/\d+/index\.html',t[max(0,m.start()-2500):m.end()+2500])[:6], re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t[m.start():m.end()+900]))[:400])
for u in dict.fromkeys(re.findall(r'/verzeichnis/\d+/index\.html',t)):
    if any(k in t[max(0,t.find(u)-10):t.find(u)+500] for k in ('Leonhardi','Kreuth')): print('LIVE IKE-Seite',u); hol('https://www.ike.bayern.de'+u,'ike_'+re.sub(r'\D','',u))
