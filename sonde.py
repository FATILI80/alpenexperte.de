import json,urllib.request,os,subprocess
os.makedirs('daten',exist_ok=True); os.makedirs('ph',exist_ok=True)
UA={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}
g=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=300).read()
j=lambda u:json.loads(g(u))
def hol(u,f): os.makedirs(os.path.dirname(f),exist_ok=True); open(f,'wb').write(g(u))
for k,r in(('fir_tree_01','2k'),('fir_sapling_medium','2k'),('fir_sapling','1k')):
    b=j('https://api.polyhaven.com/files/'+k)['blend'][r]['blend']; hol(b['url'],f'ph/{k}/{k}.blend')
    for p,w in b.get('include',{}).items():
        if 'nor' in p or 'diff' in p or 'alpha' in p or 'rough' in p or 'mask' in p: hol(w['url'],f'ph/{k}/{p}')
    print('LIVE',k,os.path.getsize(f'ph/{k}/{k}.blend')//10**6)
for k in('snow_02','snow_field_aerial'):
    d=j('https://api.polyhaven.com/files/'+k); print('LIVE',k,list(d)[:12])
    for m in('Diffuse','nor_gl','Displacement','Rough'):
        if m in d: w=d[m]['2k']['jpg']; hol(w['url'],f'ph/tex/{k}_{m}.jpg')
for k in('horn-koppe_snow','winter_sky','snowy_hillside'):
    d=j('https://api.polyhaven.com/files/'+k); w=d['hdri']['2k']['hdr']; hol(w['url'],f'ph/hdri/{k}.hdr'); hol(d['tonemapped']['url'],f'ph/hdri/{k}_voll.jpg')
    subprocess.run(['python3','-c',f"from PIL import Image;Image.MAX_IMAGE_PIXELS=None;i=Image.open('ph/hdri/{k}_voll.jpg');i.thumbnail((1600,800));i.save('ph/hdri/{k}.jpg')"]); os.remove(f'ph/hdri/{k}_voll.jpg')
subprocess.run('tar c ph | zstd -12 -T0 | split -b 90M - daten/ph.tzst.',shell=True); print('LIVE',os.popen('ls -la daten').read().replace('\n',' | '))
