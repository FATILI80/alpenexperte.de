import urllib.request,zipfile,io,collections,os,json
B='https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/'
def z(p):
    r=urllib.request.urlopen(urllib.request.Request(B+p,headers={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}),timeout=90).read(); f=zipfile.ZipFile(io.BytesIO(r)); n=[x for x in f.namelist() if x.startswith('produkt')][0]; return f.read(n).decode('latin1').strip().split('\n')
os.makedirs('daten',exist_ok=True); out={}
for p in ('10_minutes/precipitation/recent/10minutenwerte_nieder_04617_akt.zip','10_minutes/precipitation/now/10minutenwerte_nieder_04617_now.zip'):
    try:
        L=z(p); print('LIVE',p,L[0].strip(),L[-1].strip())
        for l in L[1:]:
            c=[x.strip() for x in l.split(';')]
            if c[1]>='202612190000': out[c[1]]=float(c[4])
    except Exception as e: print('LIVE X',p,e)
json.dump(out,open('daten/zehn.json','w'))
print('LIVE',len(out),min(out),max(out),collections.Counter(k[:8] for k in out),'fehlend -999:',collections.Counter(k[:8] for k,v in out.items() if v<0))
try:
    L=z('hourly/precipitation/recent/stundenwerte_RR_04617_akt.zip'); print('LIVE h',L[0].strip()); [print('LIVE h',x.strip()) for x in L[-3:]]; print('LIVE h20',[x for x in L if ';2026122010' in x or ';2026122011' in x or ';2026122012' in x])
except Exception as e: print('LIVE X h',e)
