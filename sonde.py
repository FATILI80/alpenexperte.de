# C: Pegel (Wege suchen), KOSTRA, Niederschlag Firstalm 10 min, Bahndaten
import requests,re,io,zipfile,os,gzip,json,math
os.makedirs('daten',exist_ok=True); H={'User-Agent':'Mozilla/5.0 (alpenexperte.de Datenauswertung)','Accept-Language':'de'}
S=requests.Session(); S.headers.update(H)
def g(u):
    r=S.get(u,timeout=120); print('LIVE ##',r.status_code,len(r.content),u[:170]); return r
r=g('https://www.gkd.bayern.de/de/fluesse/abfluss/bayern/tabellen'); L=dict((m[1],m[0]) for m in re.findall(r'href="(https://www\.gkd\.bayern\.de/de/fluesse/abfluss/[a-z_]+/([a-z0-9-]+-\d+))',r.text))
for s in('stauden-18242005','erb-18246006','miesbach-18226009','oberach-18212004','rottach-18216005','valley-18203003','bad-kreuth-18214000','schmerold-q-18202001'):
    r=g(L[s]); t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'(?s)<(script|style).*?</\1>','',r.text))); i=t.find('Gewässer'); print('LIVE',s,re.findall(r'(?:Gewässer|Einzugsgebiet|Pegelnullpunkt|Messstellen-Nr|Daten ab|Zeitraum)[^A-Z]{0,60}',t)[:8])
r=S.get(L['stauden-18242005']); print('LIVE Links',sorted(set(re.findall(r'href="([^"]*stauden[^"]*)"',r.text)))[:40])
r=S.get(L['stauden-18242005']+'/statistik'); t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',r.text)); i=t.find('Hauptwerte'); print('LIVE Statistik',r.status_code,t[i:i+1500])
for q in('/messwerte/tabelle?beginn=01.01.1990&ende=31.12.1990','/tageswerte?beginn=01.01.1990&ende=31.12.1990','/jahreswerte/tabelle','/monatswerte/tabelle','/gesamtzeitraum/tabelle','/download'):
    r=S.get(L['stauden-18242005']+q,timeout=60); t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'(?s)<(script|style).*?</\1>','',r.text))); print('LIVE Weg',q,r.status_code,len(t),t[1200:1900])
# KOSTRA
B='https://opendata.dwd.de/climate_environment/CDC/grids_germany/return_periods/precipitation/KOSTRA/KOSTRA_DWD_2020/asc/'
r=S.get(B); F=re.findall(r'href="(StatRR[^"]+\.zip)"',r.text); from pyproj import Transformer; res={}
for f in F:
    z=zipfile.ZipFile(io.BytesIO(S.get(B+f,timeout=120).content))
    for n in z.namelist():
        if not n.lower().endswith('.asc'): continue
        Z=z.read(n).decode('latin1').split('\n'); hd={}
        i=0
        while re.match(r'[A-Za-z]',Z[i].strip() or '0'): p=Z[i].split(); hd[p[0].lower()]=float(p[1]); i+=1
        if 'x' not in hd.get('_xy',{}):
            pass
        for crs in(3034,):
            x,y=Transformer.from_crs(4326,crs,always_xy=True).transform(11.8544,47.6701)
        c=int((x-hd['xllcorner'])/hd['cellsize']); rr=int(hd['nrows'])-1-int((y-hd['yllcorner'])/hd['cellsize'])
        if 0<=rr<hd['nrows'] and 0<=c<hd['ncols']: res[n]=float(Z[i+rr].split()[c])
        else: res[n]=('außerhalb',x,y,hd)
json.dump(res,open('daten/kostra.json','w'),default=str); print('LIVE KOSTRA',len(res),list(res.items())[:6])
z=zipfile.ZipFile(io.BytesIO(S.get(B+F[0]).content)); print('LIVE',z.namelist()[:6])
# Niederschlag Firstalm 10 min
C='https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/10_minutes/precipitation/'
A=[]
for sub in('historical/','recent/','now/'):
    for f in re.findall(r'href="([^"]*04617[^"]*\.zip)"',S.get(C+sub).text):
        z=zipfile.ZipFile(io.BytesIO(S.get(C+sub+f,timeout=120).content)); n=[x for x in z.namelist() if x.startswith('produkt')][0]; t=z.read(n).decode('latin1').split('\n'); print('LIVE',f,len(t),t[0][:90]); A+=t[1:]
open('daten/rr10.txt.gz','wb').write(gzip.compress('\n'.join(A).encode()))
j=S.get('https://celestrak.org/NORAD/elements/gp.php?GROUP=active&FORMAT=json',timeout=120).json()
open('daten/aktiv.json.gz','wb').write(gzip.compress(json.dumps(j).encode())); print('LIVE aktiv',len(j))
r=S.get('https://celestrak.org/pub/satcat.csv',timeout=120); print('LIVE satcat',r.status_code,len(r.content),r.text[:200]); open('daten/satcat.csv.gz','wb').write(gzip.compress(r.content)) if r.ok else None
