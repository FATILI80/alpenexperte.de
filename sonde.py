import requests,re,os,csv,time
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}; os.makedirs('daten',exist_ok=True)
for n,s in {'schliersee':'schliersee-18222008','tegernsee':'gmund_tegernsee-18201303'}.items():
    r=requests.get(f'https://www.gkd.bayern.de/de/seen/wassertemperatur/bayern/{s}/messwerte/tabelle?zr=gesamt',headers=H,timeout=180); t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',r.text))
    z=re.findall(r'(\d{2})\.(\d{2})\.(\d{4})\s+(-?\d+,\d|-+)\s+(-?\d+,\d|-+)\s+(-?\d+,\d|-+)',t); f=lambda x:x.replace(',','.') if x[0]!='-' or x[1:2].isdigit() else ''
    with open(f'daten/wt_{n}.csv','w',newline='') as fh: c=csv.writer(fh); c.writerow(['datum','mittel','max','min']); c.writerows(sorted((f'{a[2]}-{a[1]}-{a[0]}',f(a[3]),f(a[4]),f(a[5])) for a in z))
    print('LIVE',n,r.status_code,len(z),z[0],z[-1]); time.sleep(3)
