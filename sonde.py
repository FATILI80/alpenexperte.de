# B: Lawinenstufen-Archiv, Ortsdosisleistung, Phänologie
import requests,json,os,datetime as D,re,math,csv,collections
os.makedirs('daten',exist_ok=True); H={'User-Agent':'alpenexperte.de (Datenauswertung; Kontakt siehe Impressum)'}
S=requests.Session(); S.headers.update(H)
out=[]; heute=D.date(2026,12,27); d=D.date(2021,10,1); typ=collections.Counter(); fehl=collections.Counter(); regs=set()
while d<=heute:
    if d.month in(6,7,8,9): d=D.date(d.year,10,1); continue
    t=d.isoformat(); j=None
    for sp in('_de',''):
        try:
            r=S.get(f'https://static.avalanche.report/eaws_bulletins/{t}/{t}-DE-BY{sp}.json',timeout=30)
            if r.ok: j=r.json(); break
        except Exception as e: fehl[repr(e)[:40]]+=1
    if j:
        for b in j.get('bulletins') or []:
            R=[x.get('regionID') for x in b.get('regions') or []]; regs.update(R)
            if 'DE-BY-42' in R:
                out.append({'d':t,'pub':b.get('publicationTime'),'valid':b.get('validTime'),'dr':b.get('dangerRatings'),'ap':[{k:p.get(k) for k in('problemType','aspects','elevation','validTimePeriod','snowpackStability','frequency','avalancheSize')} for p in b.get('avalancheProblems') or []]})
                for p in b.get('avalancheProblems') or []: typ[p.get('problemType')]+=1
    d+=D.timedelta(1)
json.dump(out,open('daten/lawinen.json','w'),ensure_ascii=False); print('LIVE Berichte',len(out),out[0]['d'],out[-1]['d'],typ,fehl,sorted(x for x in regs if x)[:20])
W='https://www.imis.bfs.de/ogc/opendata/ows'
r=S.get(W+'?service=WFS&version=1.1.0&request=GetFeature&typeName=opendata:odlinfo_timeseries_odl_24h&outputFormat=application/json&viewparams=kenn:091821242',timeout=60); print('LIVE',r.status_code,r.text[:600].replace('\n',' '))
for tn in('odlinfo_timeseries_odl_24h','odl_brutto_24h_timeseries','odlinfo_timeseries_odl_1h','odlinfo_timeseries_precipitation_15min'):
    for q in('&viewparams=kenn:091821242','&CQL_FILTER=kenn=%27091821242%27','&viewparams=kenn:091821242;start:2024-01-01;end:2026-12-27'):
        try:
            r=S.get(W+f'?service=WFS&version=1.1.0&request=GetFeature&typeName=opendata:{tn}&outputFormat=application/json{q}',timeout=90)
            try: F=r.json()['features']; print('LIVE ODL',tn,q[:40],len(F),(F[0]['properties'],F[-1]['properties']) if F else '')
            except Exception: print('LIVE ODL',tn,q[:40],r.status_code,re.sub(r'<[^>]+>',' ',r.text)[:200].replace('\n',' '))
        except Exception as e: print('LIVE',tn,repr(e)[:80])
# Phänologie: alle Dateien, nur Stationen der Gegend
km=lambda lo,la:math.hypot((lo-11.8544)*74.9,(la-47.6701)*111.2)
B='https://opendata.dwd.de/climate_environment/CDC/'
r=S.get(B+'help/PH_Beschreibung_Phaenologie_Stationen_Jahresmelder.txt',timeout=60); r.encoding='latin1'; ST={}
for z in r.text.split('\n')[1:]:
    z=[x.strip() for x in z.split(';')]
    try: k=km(float(z[3]),float(z[2])); 
    except Exception: continue
    if k<=30 and float(z[4])<=1000: ST[z[0]]=(z[1],round(k,1),z[4],z[9])
print('LIVE Stationen',len(ST),ST)
r=S.get(B+'help/PH_Beschreibung_Phase.txt',timeout=60); r.encoding='latin1'; print('LIVE',r.status_code,r.text[:200].replace('\n','|')); open('daten/ph_phasen.txt','w').write(r.text)
n=0
with open('daten/phaenologie.csv','w') as o:
    o.write('art,stat,jahr,phase,datum,tag\n')
    for g in('wild','fruit','crops'):
        for sub in('historical','recent'):
            u=f'{B}observations_germany/phenology/annual_reporters/{g}/{sub}/'; r=S.get(u,timeout=60); F=re.findall(r'href="(PH_[^"]+\.txt)"',r.text); neu={}
            for f in F:
                if 'Beschreibung' in f or 'Spezifizierung' in f: continue
                k=re.sub(r'_\d{4}_\d{4}_hist\.txt|_akt\.txt','',f); neu[k]=max(neu.get(k,''),f)
            for k,f in neu.items():
                art=k.split('_')[-1]
                if not re.search('Hasel|Schneegl|Huflattich|Apfel|Holunder|Rotbuche|Buche|Laerche|Fichte|Loewenzahn|Eberesche|Sal-Weide|Herbstzeitlose|Winter-Linde|Sommer-Linde|Rosskastanie|Esche|Forsythie|Windroeschen|Dauergr|Suesskirsche|Birne|Spitz-Ahorn|Berg-Ahorn|Hunds-Rose|Kornelkirsche',f): continue
                r=S.get(u+f,timeout=120); r.encoding='latin1'
                for z in r.text.split('\n')[1:]:
                    z=[x.strip() for x in z.split(';')]
                    if len(z)>7 and z[0] in ST: o.write(f'{f.split("Jahresmelder_")[-1].split("_19")[0].split("_akt")[0]},{z[0]},{z[1]},{z[4]},{z[5]},{z[7]}\n'); n+=1
print('LIVE Phänologie Zeilen',n); json.dump(ST,open('daten/ph_stationen.json','w'),ensure_ascii=False)
