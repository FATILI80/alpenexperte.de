# A: Radiosonden München (IGRA), Wendelstein stündlich, Schnee + Temperaturraster
import requests,io,zipfile,os,re,math,gzip,csv,json
os.makedirs('daten',exist_ok=True)
H={'User-Agent':'alpenexperte.de (Datenauswertung; Kontakt siehe Impressum)'}
def hol(u):
    for _ in range(3):
        try:
            r=requests.get(u,headers=H,timeout=300)
            if r.ok: return r.content
            print('LIVE',r.status_code,u); return None
        except Exception as e: print('LIVE wdh',repr(e)[:80])
def num(s):
    s=s.strip()
    try: v=int(s)
    except ValueError: return None
    return None if v in(-9999,-8888) else v
def sonden(name):
    b=hol(f'https://www.ncei.noaa.gov/pub/data/igra/data/data-por/{name}-data.txt.zip'); z=zipfile.ZipFile(io.BytesIO(b)); f=io.TextIOWrapper(z.open(z.namelist()[0]),encoding='ascii',errors='replace')
    kopf=None; L=[]
    for l in f:
        if l[0]=='#':
            if kopf: yield kopf,L
            kopf=(int(l[13:17]),int(l[18:20]),int(l[21:23]),int(l[24:26]),l[27:31].strip()); L=[]
        else:
            p=num(l[9:15]); g=num(l[16:21]); t=num(l[22:27]); r=num(l[28:33]); d=num(l[34:39]); wd=num(l[40:45]); ws=num(l[46:51])
            L.append((p,g,None if t is None else t/10,r,d,wd,ws))
    if kopf: yield kopf,L
def hoehen(L,z0):
    # Druckflächen mit Temperatur; fehlende Höhen hypsometrisch aus der nächsten bekannten Höhe
    P=[[p,g,t] for p,g,t,*_ in L if p and p>0 and t is not None and p>=30000]
    P.sort(key=lambda x:-x[0])
    if len(P)<4: return []
    if P[0][1] is None:
        # Bodenniveau: Stationshöhe einsetzen, wenn erste Zeile Boden ist
        P[0][1]=z0
    for i in range(1,len(P)):
        if P[i][1] is None:
            tm=(P[i][2]+P[i-1][2])/2+273.15; P[i][1]=P[i-1][1]+29.27*tm*math.log(P[i-1][0]/P[i][0])
    return [(z,t) for p,z,t in P]
def bei(H_,z):
    for (a,ta),(b,tb) in zip(H_,H_[1:]):
        if a<=z<=b and b>a: return ta+(tb-ta)*(z-a)/(b-a)
def null(H_):
    # oberster Durchgang durch 0 Grad
    for (a,ta),(b,tb) in reversed(list(zip(H_,H_[1:]))):
        if ta>0>=tb and b>a: return a+(b-a)*ta/(ta-tb)
    return None if H_[0][1]>0 else -1
n=0
with open('daten/sonde.csv','w') as o:
    o.write('station,jahr,monat,tag,stunde,t1375,t1625,t1832,null_m,t_boden,z_boden,max_inv\n')
    for st,z0 in (('GMM00010866',529),('GMM00010868',489)):
        k=0
        for (j,m,d,h,rel),L in sonden(st):
            HH=hoehen(L,z0)
            if len(HH)<4: continue
            a,b,c=bei(HH,1375),bei(HH,1625),bei(HH,1832); nn=null(HH)
            o.write(f"{st[-5:]},{j},{m},{d},{h},{'' if a is None else round(a,1)},{'' if b is None else round(b,1)},{'' if c is None else round(c,1)},{'' if nn is None else round(nn)},{HH[0][1]},{round(HH[0][0])},\n"); k+=1
        print('LIVE',st,k)
# Wendelstein stündlich
def dwdliste(u): return re.findall(r'href="([^"]+)"',hol(u).decode('utf8','replace'))
B='https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/'
for sub,pre in (('hourly/air_temperature/historical/','stundenwerte_TU_05467'),('hourly/wind/historical/','stundenwerte_FF_05467'),('daily/more_precip/historical/','tageswerte_RR_04617'),('daily/more_precip/recent/','tageswerte_RR_04617')):
    for f in dwdliste(B+sub):
        if f.startswith(pre):
            z=zipfile.ZipFile(io.BytesIO(hol(B+sub+f))); n=[x for x in z.namelist() if x.startswith('produkt')][0]; b=z.read(n); print('LIVE',f,len(b),b[:120]); open('daten/'+(pre+('_akt' if 'recent' in sub else ''))+'.txt.gz','wb').write(gzip.compress(b))
# Temperatur- und Niederschlagsraster Monat (1 km) am Punkt Alm und Spitzingsee
def gk3(lat,lon): # Gauß-Krüger Zone 3 (Bessel) näherungsweise über pyproj
    from pyproj import Transformer
    return Transformer.from_crs(4326,31467,always_xy=True).transform(lon,lat)
P={'alm':(47.6701,11.8544),'schwarzenkopf':(47.6612,11.9069),'see':(47.6655,11.8870)}
XY={k:gk3(*v) for k,v in P.items()}; out={}
for par,ordner in (('t','air_temperature_mean'),):
    for mi,mn in enumerate(['01_Jan','02_Feb','03_Mar','04_Apr','05_May','06_Jun','07_Jul','08_Aug','09_Sep','10_Oct','11_Nov','12_Dec'],1):
        u=f'https://opendata.dwd.de/climate_environment/CDC/grids_germany/monthly/{ordner}/{mn}/'
        for f in dwdliste(u):
            m=re.search(r'_(\d{4})(\d{2})\.asc\.gz$',f)
            if not m: continue
            b=hol(u+f)
            if not b: continue
            Z=gzip.decompress(b).decode().split('\n'); hd={x.split()[0].lower():float(x.split()[1]) for x in Z[:6]}
            for k,(x,y) in XY.items():
                c=int((x-hd['xllcorner'])/hd['cellsize']); r=int(hd['nrows']-1-int((y-hd['yllcorner'])/hd['cellsize'])); v=float(Z[6+r].split()[c]); out[(int(m[1]),int(m[2]),k)]=v/10
    print('LIVE Raster',par,len(out))
with open('daten/traster.csv','w') as o:
    o.write('jahr,monat,ort,t\n')
    for (j,m,k),v in sorted(out.items()): o.write(f'{j},{m},{k},{v}\n')
