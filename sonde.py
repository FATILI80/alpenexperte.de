import urllib.request as u,re,zipfile,io,json,csv,collections,os,datetime as dt
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}
def g(x): return u.urlopen(u.Request(x,headers=H),timeout=60).read()
B='https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/daily/more_precip/historical/'
l=g(B).decode('latin1');z=re.findall(r'tageswerte_RR_04617_[^"]+\.zip',l);print('LIVE zip',z[:1])
Z=zipfile.ZipFile(io.BytesIO(g(B+z[0])))
for n in Z.namelist():
    if n.startswith('Metadaten') and n.endswith('.txt'):
        t=Z.read(n).decode('latin1');print('LIVE META',n)
        for q in t.split('\n')[:14]: print('LIVE  |',q.strip()[:330])
os.makedirs('daten',exist_ok=True)
for n in Z.namelist():
    if n.startswith('produkt'): open('daten/rr_hist.txt','wb').write(Z.read(n))
R=B.replace('historical','recent');l=g(R).decode('latin1');n=re.findall(r'tageswerte_RR_04617_akt\.zip',l)
if n:
    Z=zipfile.ZipFile(io.BytesIO(g(R+n[0])))
    for k in Z.namelist():
        if k.startswith('produkt'): open('daten/rr_akt.txt','wb').write(Z.read(k))
for p in ['lufttemperatur/bayern/brecherspitz-42711000','schnee/bayern/spitzingsee-freiland-1-42712000','lufttemperatur/bayern/spitzingsee-freiland-1-42712000','wind/bayern/brecherspitz-42711000']:
    for e in ['/stammdaten','']:
        try:
            t=g('https://www.gkd.bayern.de/de/meteo/'+p+e).decode('utf8','ignore');t=re.sub(r'(?s)<(script|style|nav).*?</\1>','',t);t=re.sub(r'<[^>]+>','|',t);t=re.sub(r'[|\s]*\|[|\s]*',' | ',t)
            i=max(0,t.find('Stammdaten',2000) if e else t.find('Messstellen'));m=re.search(r'(Messstellen-Nr|Messstellennummer|Betreiber|Geländehöhe|Ostwert).{0,900}',t);print('LIVE GKD',p,e,m.group(0)[:900] if m else t[i:i+500])
        except Exception as x: print('LIVE GKD',p,e,x)
