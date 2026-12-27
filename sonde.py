import requests,re,os,collections
os.makedirs('daten',exist_ok=True); open('daten/x','w').write('x'); S=requests.Session(); S.headers['User-Agent']='Mozilla/5.0 (alpenexperte.de)'
B='https://opendata.dwd.de/climate_environment/CDC/'
ST={}
for n in ('Jahresmelder','Sofortmelder'):
    r=S.get(B+f'help/PH_Beschreibung_Phaenologie_Stationen_{n}.txt',timeout=60); r.encoding='latin1'; A=[]
    for z in r.text.split('\n')[1:]:
        p=[x.strip() for x in z.split(';')]
        if len(p)>10 and re.fullmatch(r'\d+(\.\d+)?',p[4] or 'x'): A.append((float(p[4]),p[0],p[1],p[9],p[10])); ST[p[0]]=(float(p[4]),p[1],p[9])
        elif len(p)>5: print('LIVE ohne Höhe',p[:6])
    A.sort(reverse=True); print('LIVE',n,'alle',len(A),'aktiv',sum(not a[3] for a in A)); print('LIVE  höchste überhaupt',A[:14]); print('LIVE  höchste aktive',[a for a in A if not a[3]][:14])
# tatsächliche Meldungen: höchste Stellen mit Daten 2024-2026
H=collections.defaultdict(set)
for g in ('annual_reporters','immediate_reporters'):
    for sub in ('recent','historical'):
        u=B+f'observations_germany/phenology/{g}/wild/{sub}/'; F=re.findall(r'href="(PH_[^"]+\.txt)"',S.get(u,timeout=60).text)
        for f in F:
            if not re.search('Loewenzahn|Huflattich|Fichte|Eberesche|Hasel',f) or 'eschreibung' in f: continue
            t=S.get(u+f,timeout=180); t.encoding='latin1'
            for z in t.text.split('\n')[1:]:
                p=[x.strip() for x in z.split(';')]
                if len(p)>5 and p[0] in ST and p[1].isdigit(): H[p[0]].add(int(p[1]))
for ab in (2024,2015,2000):
    L=sorted(((ST[s][0],ST[s][1],max(j)) for s,j in H.items() if max(j)>=ab),reverse=True); print('LIVE gemeldet seit',ab,len(L),'ab 1000 m:',sum(x[0]>=1000 for x in L),L[:10])
