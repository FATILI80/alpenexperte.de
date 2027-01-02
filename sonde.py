import json,urllib.request,os
os.makedirs('daten',exist_ok=True)
def j(u): return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}),timeout=40).read())
A=j('https://api.polyhaven.com/assets?t=models')
for k,v in A.items():
    s=(k+' '+v['name']+' '+' '.join(v.get('tags',[]))+' '+' '.join(v.get('categories',[]))).lower()
    if any(x in s for x in('fir','spruce','pine','conifer')) and not 'fire' in k: print('LIVE M',k,v.get('polycount'),v.get('dimensions'),v.get('tags')[:8])
for t in('textures','hdris'):
    for k,v in j('https://api.polyhaven.com/assets?t='+t).items():
        s=(k+' '+' '.join(v.get('tags',[]))+' '+' '.join(v.get('categories',[]))).lower()
        if 'snow' in s or 'winter' in s: print('LIVE',t[0],k,v.get('dimensions'),v.get('evs_cap'),v.get('categories'))
for k in('fir_tree_01','pine_tree_01','fir_sapling_medium','fir_sapling'):
    try:
        f=j('https://api.polyhaven.com/files/'+k); print('LIVE F',k,{a:{r:round((x.get(a) or x.get('blend') or {}).get('size',0)/1e6) for r,x in f.get(a,{}).items()} for a in('blend','gltf')}, [(u[-50:],round(w['size']/1e6)) for u,w in list(f['blend']['1k']['blend'].get('include',{}).items())][:14])
    except Exception as e: print('LIVE F fehlt',k,e)
