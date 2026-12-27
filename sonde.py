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

import datetime as D,collections
def dwdliste(u): return re.findall(r'href="([^"]+)"',hol(u).decode('utf8','replace'))
B='https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/hourly/air_temperature/'
ST={}
for st,z in (('05792',2964),('02290',977)):
    T={}
    for sub in ('historical/','recent/'):
        for f in dwdliste(B+sub):
            if f.startswith('stundenwerte_TU_'+st):
                zz=zipfile.ZipFile(io.BytesIO(hol(B+sub+f))); n=[x for x in zz.namelist() if x.startswith('produkt')][0]
                for l in io.TextIOWrapper(zz.open(n)):
                    p=l.split(';')
                    if p[1].strip().isdigit() and p[1].strip()[8:] in('00','11','12','23') and float(p[3])>-90: T[p[1].strip()]=float(p[3])
    ST[st]=(z,T); print('LIVE',st,len(T),min(T),max(T))
X=collections.defaultdict(list)
with open('daten/pruefhoehen.csv','w') as o:
    o.write('datum_utc,stunde,t977,t2964\n')
    for st,z0 in (('GMM00010866',529),('GMM00010868',489)):
        for (j,m,d,h,rel),L in sonden(st):
            if h not in(0,2,11,12,23): continue
            HH=hoehen(L,z0)
            if len(HH)<4: continue
            a,b=bei(HH,977),bei(HH,2964); o.write(f"{j}-{m:02d}-{d:02d},{h},{'' if a is None else round(a,1)},{'' if b is None else round(b,1)}\n")
            for s,v in (('05792',b),('02290',a)):
                w=ST[s][1].get(f'{j}{m:02d}{d:02d}{0 if h==2 else h:02d}')
                if v is not None and w is not None: X[(s,'12' if h in(11,12) else '00',j)].append(v-w)
for s in ('05792','02290'):
    for t in ('00','12'): print('LIVE',s,t,' '.join(f"{j}:{sum(v)/len(v):+.2f}" for (ss,tt,j),v in sorted(X.items()) if ss==s and tt==t and len(v)>200))
