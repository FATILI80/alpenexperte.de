import requests,re,os,io,zipfile,json
os.makedirs('daten',exist_ok=True); H={'User-Agent':'Mozilla/5.0 (alpenexperte.de Datenauswertung)','Accept-Language':'de'}
S=requests.Session(); S.headers.update(H)
B='https://www.gkd.bayern.de/de/'
P={'leitzach_stauden':'fluesse/abfluss/isar/stauden-18242005','leitzach_erb':'fluesse/abfluss/isar/erb-18246006','schlierach_miesbach':'fluesse/abfluss/isar/miesbach-18226009','weissach_oberach':'fluesse/abfluss/isar/oberach-18212004','rottach_rottach':'fluesse/abfluss/isar/rottach-18216005','mangfall_valley':'fluesse/abfluss/isar/valley-18203003','weissach_badkreuth':'fluesse/abfluss/isar/bad-kreuth-18214000','mangfall_schmerold':'fluesse/abfluss/isar/schmerold-q-18202001'}
de=lambda s:s.replace('.','').replace(',','.') if ',' in s else s
with open('daten/pegel.csv','w') as o:
    o.write('pegel,datum,mittel,max,min\n')
    for k,p in P.items():
        try: r=S.get(B+p+'/gesamtzeitraum/tabelle',timeout=300)
        except Exception as e: print('LIVE',k,repr(e)[:80]); continue
        R=re.findall(r'<tr[^>]*>\s*<td[^>]*>\s*(\d\d)\.(\d\d)\.(\d{4})\s*</td>\s*<td[^>]*>\s*([^<]*)</td>\s*<td[^>]*>\s*([^<]*)</td>\s*<td[^>]*>\s*([^<]*)</td>',r.text)
        print('LIVE',k,r.status_code,len(r.content),len(R),R[:1],R[-1:]); 
        for d,m,j,a,b,c in R: o.write(f"{k},{j}-{m}-{d},{de(a.strip())},{de(b.strip())},{de(c.strip())}\n")
        s=S.get(B+p+'/statistik',timeout=60).text; t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',s)); i=t.find('Höchste Abfl',t.find('Höchste Abfl')+20); print('LIVE  ',t[i:i+700]); i=t.find('Hauptwerte',t.find('NQ &nbsp;')); print('LIVE  HW',re.findall(r'(?:HQ|MHQ|MQ|MNQ|NQ)\s+[\d.,]+[^A-Z]{0,40}',t)[:14])
B2='https://opendata.dwd.de/climate_environment/CDC/grids_germany/return_periods/precipitation/KOSTRA/KOSTRA_DWD_2020/asc/'
from pyproj import Transformer; res={}; F=re.findall(r'href="(StatRR[^"]+\.zip)"',S.get(B2).text); x,y=Transformer.from_crs(4326,3035,always_xy=True).transform(11.8544,47.6701); erst=True
for f in F:
    z=zipfile.ZipFile(io.BytesIO(S.get(B2+f,timeout=120).content))
    for n in z.namelist():
        if not n.lower().endswith('.asc') or not n.startswith(('Hn','UC')): continue
        Z=z.read(n).decode('latin1').split('\n'); hd={}; i=0
        while re.match(r'[A-Za-z]',Z[i].strip() or '0'): q=Z[i].split(); hd[q[0].lower()]=float(q[1]); i+=1
        c=int((x-hd['xllcorner'])/hd['cellsize']); rr=int(hd['nrows'])-1-int((y-hd['yllcorner'])/hd['cellsize'])
        if erst: print('LIVE Kopf',hd,x,y,c,rr); erst=False
        res[n]=float(Z[i+rr].split()[c]) if 0<=rr<hd['nrows'] and 0<=c<hd['ncols'] else None
json.dump(res,open('daten/kostra.json','w')); print('LIVE KOSTRA',{k:v for k,v in res.items() if 'Hn' in k and ('D00060' in k or 'D01440' in k)})
r=S.get('https://opendata.dwd.de/climate_environment/CDC/grids_germany/return_periods/precipitation/KOSTRA/KOSTRA_DWD_2020/'); print('LIVE',re.findall(r'href="([^"]+)"',r.text))
