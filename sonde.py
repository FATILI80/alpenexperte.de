import requests,time,json
H={'User-Agent':'Mozilla/5.0'}
for u in ['/api/brecherspitz','/api/brecherspitz?debug=1&x=%d'%time.time(),'/api/brecherspitz','/api/seetemp']:
    t=time.time(); r=requests.get('https://alpenexperte.de'+u,headers=H,timeout=90); print('LIVE',u[:26],r.status_code,round(time.time()-t,1),'s',r.headers.get('x-vercel-cache'),'age',r.headers.get('age'))
    try:
        d=r.json(); print('LIVE   ',d.get('abgerufen'),{k:(len(v),v[0] if v else None) for k,v in d.items() if isinstance(v,list)}); print('LIVE   ',{k:(v if isinstance(v,str) else (v['status'],v['laenge'],v['ausschnitt'][:120])) for k,v in d.items() if k.startswith(('debug','fehler'))})
    except Exception as e: print('LIVE   ',e,r.text[:200])
for p in ['wind/bayern/brecherspitz-42711000','lufttemperatur/bayern/spitzingsee-freiland-1-42712000']:
    t=time.time()
    try: r=requests.get(f'https://www.gkd.bayern.de/de/meteo/{p}/messwerte',headers={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'},timeout=60); print('LIVE GKD direkt',r.status_code,len(r.text),round(time.time()-t,1))
    except Exception as e: print('LIVE GKD direkt',str(e)[:150])
