import urllib.request,re,os,zipfile,io,json
os.makedirs('daten/n9',exist_ok=True)
UA={'User-Agent':'alpenexperte.de Datenauswertung'}
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=120).read()
B='https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/daily/weather_phenomena/'
for sub in ('historical','recent'):
    t=get(B+sub+'/').decode()
    for s in ('05467','02290','05792','01550','03857'):
        for f in re.findall(r'href="(wetter_tageswerte_%s_[^"]+\.zip)"'%s,t):
            z=zipfile.ZipFile(io.BytesIO(get(B+sub+'/'+f)))
            for n in z.namelist():
                if n.startswith('produkt') or 'Parameter' in n: open(f'daten/n9/{sub[:4]}_{s}_{os.path.basename(n)}','wb').write(z.read(n))
            print('LIVE',f,len(z.namelist()),flush=True)
print('LIVE',sorted(os.listdir('daten/n9')))
