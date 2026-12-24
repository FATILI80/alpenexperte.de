# Global Meteor Network: gemessene Sternschnuppen, deren Leuchtspur im Umkreis der Alm lag
import urllib.request,re,os,math,csv,concurrent.futures as cf,json,collections
os.makedirs('daten/gmn',exist_ok=True)
B='https://globalmeteornetwork.org/data/traj_summary_data/monthly/'
UA={'User-Agent':'alpenexperte.de (Auswertung, CC BY 4.0)'}
def km(a,b,c=47.6701,d=11.854):
    p=math.pi/180; return 6371*math.acos(min(1,math.sin(a*p)*math.sin(c*p)+math.cos(a*p)*math.cos(c*p)*math.cos((b-d)*p)))
L=sorted(set(re.findall(r'traj_summary_monthly_\d{6}\.txt',urllib.request.urlopen(urllib.request.Request(B,headers=UA),timeout=60).read().decode())))
print('LIVE Monate',len(L),L[0],L[-1],flush=True)
def monat(f):
    o=[];n=0;by=0
    import time
    for v in range(5):
        try:
            time.sleep(v*45); o=[];n=0;by=0
            with urllib.request.urlopen(urllib.request.Request(B+f,headers=UA),timeout=300) as r:
                rest=b''
                while True:
                    c=r.read(1<<20)
                    if not c: break
                    by+=len(c); c=rest+c; Z=c.split(b'\n'); rest=Z.pop()
                    for z in (q.strip() for q in Z):
                        if len(z)<200 or z[:1]==b'#': continue
                        p=[x.strip() for x in z.decode('latin1').split(';')]; n+=1
                        try: la1,lo1,h1,la2,lo2,h2=(float(p[i]) for i in (63,65,67,69,71,73))
                        except Exception:
                            continue
                        if not (45<la1<51 and 6<lo1<18): continue
                        d=min(km(la1,lo1),km(la2,lo2),km((la1+la2)/2,(lo1+lo2)/2))
                        if d<=200: o.append([p[0],p[2][:19],p[4],p[15],round(la1,4),round(lo1,4),h1,round(la2,4),round(lo2,4),h2,p[75],p[76],round(d,1),p[82] if len(p)>82 else '',p[-1]])
            return f,n,by,o
        except Exception as e: err=e
    return f,-1,by,[['FEHLER',str(err)]]
# Spaltenpruefung an einer Datei
z=urllib.request.urlopen(urllib.request.Request(B+L[-1],headers=UA),timeout=60).read(9000).decode('latin1').splitlines()
K=[[x.strip() for x in q.split(';')] for q in z if q.startswith('#') and ';' in q][:2]; D=[q for q in z if q and q[0]!='#' and len(q)>200][0].split(';')
print('LIVE Spalten',[(i,K[0][i] if i<len(K[0]) else '',D[i].strip()) for i in range(len(D))],flush=True)
ges=collections.OrderedDict(); alle=[]
import time
# Der Server hat ein Abruflimit (HTTP 429): deshalb nur das Jahr 2026, eine Datei nach der anderen, mit Pausen
for f in [x for x in L if x[-10:-6]=='2026']:
    time.sleep(12); f,n,by,o=monat(f); ges[f[-10:-4]]=(n,round(by/1e6),len(o)); alle+=(o if n>=0 else [])
    print('LIVE',f[-10:-4],n,round(by/1e6),'MB nahe',len(o),o[:1] if n<0 else '',flush=True)
with open('daten/gmn/nahe200km.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow('id utc schauer vgeo lat1 lon1 h1 lat2 lon2 h2 dauer absmag dist nst stationen'.split()); w.writerows(alle)
json.dump(ges,open('daten/gmn/monate.json','w'))
