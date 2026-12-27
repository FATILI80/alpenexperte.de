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
for n,u in [('davstock','https://www.alpenverein.de/artikel/so-geht-das-trekkingstocke-richtig-einsetzen_d294025d-018e-4cb3-b1ab-d12c1311476b'),('brb0','https://www.brb.de/'),('brbde','https://www.brb.de/de'),('mvvrb','https://www.mvv-muenchen.de/plaene-bahnhoefe/netzplaene/index.html'),('oeffimap','https://www.alpenverein-muenchen-oberland.de/uploads/images/1qm6Q66JSLrGYWlSyCnh0A/dav_oeffi-map_sommer_cmichael-vitzthum_2026.pdf')]: hol(u,n)
r=requests.get('https://www.brb.de/',headers=UA,timeout=60)
for a,b in dict.fromkeys((html.unescape(x),re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',y)).strip()[:80]) for x,y in re.findall(r'(?s)href="([^"]+)"[^>]*>(.*?)</a>',r.text)):
    if re.search(r'oberland|RB ?55|fahrpl|strecke|bayrischzell',a+' '+b,re.I): print('LIVE BRB',a,'|',b)
