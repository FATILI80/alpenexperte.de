# HOSTRADA Wolken, 1995-2026, stuendlich, feste Punkte. Datei fuer Datei, Zwischenstand auf Platte, Zeitgrenze 45 min.
import urllib.request,re,os,gzip,time,concurrent.futures as cf,numpy as np
os.makedirs('daten/hostrada',exist_ok=True)
U='https://opendata.dwd.de/climate_environment/CDC/grids_germany/hourly/hostrada/cloud_cover/'
ORTE={'firstalm':(47.6701,11.8540),'schliersee':(47.7360,11.8600),'wendelstein':(47.7035,12.0119),'holzkirchen':(47.8780,11.7000),'muenchen':(48.1374,11.5755),'hohenpeissenberg':(47.8009,11.0108)}
def eins(f):
    import netCDF4
    for n in range(3):
        try:
            b=urllib.request.urlopen(urllib.request.Request(U+f,headers={'User-Agent':'alpenexperte.de'}),timeout=240).read(); d=netCDF4.Dataset('x',memory=b); la=d['lat'][:];lo=d['lon'][:]; P=[np.unravel_index(np.argmin((la-a)**2+((lo-c)*np.cos(np.radians(a)))**2),la.shape) for a,c in ORTE.values()]
            v=d['clt']; v.set_auto_mask(False); T=netCDF4.num2date(d['time'][:],d['time'].units,d['time'].calendar); o=[]
            for i in range(len(T)):
                A=v[i]; o.append(f"{T[i].strftime('%Y-%m-%d %H')},"+','.join('' if A[j,k]<0 else f'{float(A[j,k]):.1f}' for j,k in P))
            d.close(); return f,o
        except Exception as e: err=repr(e)[:160]; time.sleep(4)
    return f,err
if __name__=='__main__':
    F=re.findall(r'href="(clt_[^"]+\.nc)"',urllib.request.urlopen(U,timeout=60).read().decode()); t0=time.time(); n=0; schlecht=[]
    r=eins(F[0]); print('LIVE Probe',r[0],r[1][:2] if isinstance(r[1],list) else r[1],round(time.time()-t0,1),'s',flush=True)
    if not isinstance(r[1],list): raise SystemExit('LIVE Probe fehlgeschlagen')
    ex=cf.ProcessPoolExecutor(3,max_tasks_per_child=20)
    with gzip.open('daten/hostrada/wolken.csv.gz','wt') as g:
        g.write('utc,'+','.join(ORTE)+'\n')
        for f,o in ex.map(eins,F):
            n+=1
            if isinstance(o,str): schlecht.append((f,o)); continue
            g.write('\n'.join(o)+'\n')
            if n%40==0: print('LIVE Stand',n,round(time.time()-t0),'s',flush=True)
            if time.time()-t0>2700: print('LIVE Zeitgrenze'); break
    print('LIVE fertig',n,'von',len(F),'Fehler',schlecht[:5],round(time.time()-t0),'s',flush=True); os.system('ls -la daten/hostrada'); os._exit(0)
