# HOSTRADA Wolkenbedeckung stuendlich 1995-2026, 1 km: Punkte rund um die Alm
import urllib.request,re,os,gzip,time,concurrent.futures as cf,numpy as np
os.makedirs('daten/hostrada',exist_ok=True)
U='https://opendata.dwd.de/climate_environment/CDC/grids_germany/hourly/hostrada/cloud_cover/'
ORTE={'firstalm':(47.6701,11.8540),'schliersee':(47.7360,11.8600),'wendelstein':(47.7035,12.0119),'holzkirchen':(47.8780,11.7000),'muenchen':(48.1374,11.5755),'hohenpeissenberg':(47.8009,11.0108),'winklmoos':(47.6560,12.5760)}
def get(u):
    for v in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'alpenexperte.de'}),timeout=300) as r: return r.read()
        except Exception as e: err=e; time.sleep(4)
    raise err
def eins(f):
    import netCDF4
    try:
        d=netCDF4.Dataset('x',memory=get(U+f)); la=d['lat'][:];lo=d['lon'][:]; P=[np.unravel_index(np.argmin((la-a)**2+((lo-c)*np.cos(np.radians(a)))**2),la.shape) for a,c in ORTE.values()]
        t=d['time']; T=netCDF4.num2date(t[:],t.units,t.calendar); v=d['clt']; v.set_auto_mask(False); o=[]
        for i in range(len(T)):
            A=v[i]; o.append(f"{str(T[i])[:13]},"+','.join('' if A[j,k]<-900 else f'{float(A[j,k]):.1f}' for j,k in P))
        return f,o
    except Exception as e: return f,'FEHLER '+repr(e)[:200]
if __name__=='__main__':
    F=re.findall(r'href="(clt_[^"]+\.nc)"',get(U).decode()); print('LIVE Dateien',len(F),flush=True); n=0; t0=time.time(); R={}
    with cf.ProcessPoolExecutor(4) as ex:
        for f,o in ex.map(eins,F):
            n+=1
            if isinstance(o,str): print('LIVE',f,o,flush=True); continue
            R[f]=o
            if n%30==0: print('LIVE Stand',n,round(time.time()-t0),'s',flush=True)
    with gzip.open('daten/hostrada/wolken.csv.gz','wt') as g:
        g.write('utc,'+','.join(ORTE)+'\n')
        for f in sorted(R): g.write('\n'.join(R[f])+'\n')
    print('LIVE fertig',n,len(R),round(time.time()-t0),'s')
