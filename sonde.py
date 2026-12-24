# Nachtlicht: Suomi NPP (VNP46A4) gegen NOAA-20 (VJ146A4) an denselben Orten
import sys,os,json,tempfile,urllib.request
os.makedirs('daten/n12',exist_ok=True)
open('nl.py','w').write(urllib.request.urlopen('https://raw.githubusercontent.com/FATILI80/alpenexperte.de/main/scripts/nachtlicht.py',timeout=60).read().decode())
import nl
R={}
for prod in ('VJ146A4','VNP46A4'):
    for j in range(2018,2026):
        if prod=='VNP46A4' and j not in (2024,2025): continue
        url=None
        for coll in ('5200','5201','5000'):
            try:
                L=json.loads(nl.hole(f'{nl.BASIS}/archive/allData/{coll}/{prod}/{j}/001.json')); L=L.get('content',L) if isinstance(L,dict) else L
                for e in L:
                    n=e.get('name','')
                    if '.h19v04.' in n and n.endswith('.h5'): url=f'{nl.BASIS}/archive/allData/{coll}/{prod}/{j}/001/{n}'; break
            except Exception as e: print('LIVE',prod,j,coll,repr(e)[:120],flush=True)
            if url: break
        if not url: print('LIVE',prod,j,'keine Datei',flush=True); continue
        with tempfile.NamedTemporaryFile(suffix='.h5') as t:
            nl.hole(url,t.name); w,ds,sk=nl.werte(t.name)
        R[f'{prod}_{j}']=w; print('LIVE',prod,j,w,url.rsplit('/',1)[1],flush=True); json.dump(R,open('daten/n12/vergleich.json','w'))
