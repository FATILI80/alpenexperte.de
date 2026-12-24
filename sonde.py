# HOSTRADA Wolken: je Datei ein eigener Prozess mit harter Zeitgrenze, damit nichts haengen bleibt.
import sys,os,re,time,gzip,subprocess,urllib.request,concurrent.futures as cf
U='https://opendata.dwd.de/climate_environment/CDC/grids_germany/hourly/hostrada/cloud_cover/'
ORTE={'firstalm':(47.6701,11.8540),'schliersee':(47.7360,11.8600),'wendelstein':(47.7035,12.0119),'holzkirchen':(47.8780,11.7000),'muenchen':(48.1374,11.5755),'hohenpeissenberg':(47.8009,11.0108)}
if len(sys.argv)>1 and sys.argv[1]=='eins':
    import numpy as np,netCDF4
    f=sys.argv[2]; t0=time.time(); p='/tmp/'+f
    subprocess.run(['curl','-sSf','--max-time','200','--retry','2','-o',p,U+f],check=True); t1=time.time(); gr=os.path.getsize(p)
    d=netCDF4.Dataset(p); la=d['lat'][:];lo=d['lon'][:]; P=[np.unravel_index(np.argmin((la-a)**2+((lo-c)*np.cos(np.radians(a)))**2),la.shape) for a,c in ORTE.values()]
    v=d['clt']; v.set_auto_mask(False); T=netCDF4.num2date(d['time'][:],d['time'].units,d['time'].calendar); ch=v.chunking(); o=[]; s=ch[0] if isinstance(ch,list) else 24
    s=max(1,min(s,120))
    for i in range(0,len(T),s):
        A=v[i:i+s]
        for q in range(A.shape[0]): o.append(f"{T[i+q].strftime('%Y-%m-%d %H')},"+','.join('' if A[q,j,k]<0 else f'{float(A[q,j,k]):.1f}' for j,k in P))
    d.close(); os.remove(p); open('daten/hostrada/'+f+'.csv','w').write('\n'.join(o)+'\n'); print(f'{gr/1e6:.0f} MB, laden {t1-t0:.0f} s, lesen {time.time()-t1:.0f} s, chunks {ch}'); sys.exit()
os.makedirs('daten/hostrada',exist_ok=True); GRENZE=float(os.environ.get('GRENZE','600')); t0=time.time()
F=re.findall(r'href="(clt_[^"]+\.nc)"',urllib.request.urlopen(U,timeout=60).read().decode()); AUSWAHL=lambda F:F[::55]
F=AUSWAHL(F); print('LIVE Dateien',len(F),F[0],F[-1],os.cpu_count(),'Kerne',flush=True)
def lauf(f):
    if time.time()-t0>GRENZE: return f,'nicht begonnen'
    try: r=subprocess.run([sys.executable,sys.argv[0],'eins',f],capture_output=True,text=True,timeout=400); return f,(r.stdout.strip() if r.returncode==0 else 'FEHLER '+r.stderr[-200:])
    except subprocess.TimeoutExpired: return f,'FEHLER Zeit'
n=0
with cf.ThreadPoolExecutor(3) as ex:
    for f,m in ex.map(lauf,F):
        n+=1
        if 'FEHLER' in m or 'nicht' in m or n<=6 or n%25==0: print('LIVE',n,f,m,round(time.time()-t0),'s',flush=True)
T=sorted(x for x in os.listdir('daten/hostrada') if x.endswith('.csv'))
with gzip.open('daten/hostrada/wolken.csv.gz','wt') as g:
    g.write('utc,'+','.join(ORTE)+'\n')
    for x in T: g.write(open('daten/hostrada/'+x).read()); os.remove('daten/hostrada/'+x)
print('LIVE fertig',len(T),'von',len(F),round(time.time()-t0),'s',flush=True)
