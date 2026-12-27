import requests,math,re,os,collections,io,csv
os.makedirs('daten',exist_ok=True); open('daten/x','w').write('x'); S=requests.Session(); S.headers['User-Agent']='Mozilla/5.0 (alpenexperte.de)'
B='https://opendata.dwd.de/climate_environment/CDC/help/'
for n in ('PH_Beschreibung_Phaenologie_Stationen_Jahresmelder.txt','PH_Beschreibung_Phaenologie_Stationen_Sofortmelder.txt'):
    r=S.get(B+n,timeout=60); r.encoding='latin1'; Z=r.text.split('\n'); print('LIVE',n,r.status_code,len(Z),Z[0][:200]); hoch=0
    for z in Z[1:]:
        p=[x.strip() for x in z.split(';')]
        try: k=math.hypot((float(p[3])-11.8544)*74.9,(float(p[2])-47.6701)*111.2); h=float(p[4])
        except Exception: continue
        if h>=1000 and not p[9]: hoch+=1
        if k<=40 and (h>700 or (k<=30 and not p[9])): print('LIVE  ',round(k,1),'km',p)
    print('LIVE aktive Stellen ab 1000 m bundesweit',hoch)
r=S.get('https://opendata.dwd.de/weather/crowdsourcing/',timeout=60); print('LIVE',r.status_code,re.findall(r'href="([^"]+)"',r.text)[:20])
r=S.get('https://opendata.dwd.de/weather/crowdsourcing/warnwetter/',timeout=60); print('LIVE',r.status_code,re.findall(r'href="([^"]+)"',r.text)[:20])
