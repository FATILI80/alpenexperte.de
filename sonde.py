import sys,os; os.makedirs('daten',exist_ok=True); sys.argv=['x','daten']
src=open('vorhersage.py').read().replace('\nmain()\n','\n'); exec(src)
import numpy as np
L=[l for l in laeufe('icon-d2')][-7:]
for mod,ll in (('icon-d2',L),('icon-eu',[l for l in laeufe('icon-eu') if zeit(l).hour in(0,6,12)][-2:])):
  F={}
  for p in ('CLAT','CLON','HSURF'): u=f'{NWP}{mod}/p/{p}/r/{ll[-2]}/s/'; F[p]=werte(hole(u+liste(u)[0]))
  la,lo=F['CLAT'],F['CLON']
  d=np.hypot((la-47.6701)*111.2,(lo-11.854)*74.9); idx=np.argsort(d)[:60 if mod=='icon-d2' else 9]
  for l in ll:
    try:
        t0=zeit(l); a=int((dt.datetime(2026,12,24,0,tzinfo=UTC)-t0).total_seconds()//3600); A=werte(hole(f'{NWP}{mod}/p/TOT_PREC/r/{l}/s/'+schritt(max(a,0)))) ; Bv=werte(hole(f'{NWP}{mod}/p/TOT_PREC/r/{l}/s/'+schritt(a+24)))
    except Exception as e: print(l,e); continue
    v=(Bv-A)[idx]; print(mod,l,'24.12.','Alm-Punkt',round(v[0],1),'Mittel 3km',round(v[d[idx]<3].mean(),1),'5km',round(v[d[idx]<5].mean(),1),'8km',round(v.mean(),1),'min/max',round(v.min(),1),round(v.max(),1))
  print([(round(float(d[i]),1),int(F['HSURF'][i]),round(float(x),0)) for i,x in zip(idx[:30],v)])
