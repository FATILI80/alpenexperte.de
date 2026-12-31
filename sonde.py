import urllib.request,zipfile,io,json,os,datetime as D
B='https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/'
def z(p):
    f=zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(urllib.request.Request(B+p,headers={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}),timeout=90).read())); n=[x for x in f.namelist() if x.startswith('produkt')][0]; return [[c.strip() for c in l.split(';')] for l in f.read(n).decode('latin1').strip().split('\n')[1:]]
T={c[1]:float(c[4]) for c in z('10_minutes/precipitation/recent/10minutenwerte_nieder_04617_akt.zip') if c[1]>='202610150000'}
H={c[1]:float(c[3]) for c in z('hourly/precipitation/recent/stundenwerte_RR_04617_akt.zip') if c[1]>='2026101600'}
for name,R in (('0..-50',range(0,60,10)),('-10..-60',range(10,70,10)),('+0..+50',range(-50,10,10))):
    n=ok=0
    for k,v in H.items():
        t=D.datetime.strptime(k,'%Y%m%d%H'); w=[T.get((t-D.timedelta(minutes=m)).strftime('%Y%m%d%H%M')) for m in R]
        if v<=0 or None in w or min(w)<0: continue
        n+=1; ok+=abs(sum(w)-v)<=0.06
    print('LIVE',name,'nasse Stunden',n,'gleich',ok)
os.makedirs('daten',exist_ok=True); json.dump({k:v for k,v in H.items() if k>='2026121900'},open('daten/std.json','w')); print('LIVE fehlend std',sorted(k for k,v in H.items() if v<0 and k>='2026122000')[:3],sum(v<0 for k,v in H.items() if k>='2026122000'))
