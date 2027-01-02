import json,urllib.request,os,subprocess,sys,time,glob
AUF=json.load(open('auftrag.json')); os.makedirs('daten',exist_ok=True); os.chdir('gang')
subprocess.run('uv venv -q --python 3.13 ../v && uv pip install -q --python ../v/bin/python bpy==5.3.1 numpy scipy pillow scikit-image',shell=True); PY=os.path.abspath('../v/bin/python')
UA={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}
g=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=300).read()
def hol(u,f): os.makedirs(os.path.dirname(f),exist_ok=True); open(f,'wb').write(g(u))
for k in('fir_tree_01','fir_sapling_medium'):
    b=json.loads(g('https://api.polyhaven.com/files/'+k))['blend']['2k']['blend']; hol(b['url'],f'ph/{k}/{k}.blend')
    for p,w in b.get('include',{}).items():
        if 'disp' not in p: hol(w['url'],f'ph/{k}/{p}')
print('LIVE Kerne',os.cpu_count(),os.popen('free -g|sed -n 2p').read().strip(),flush=True)
a=subprocess.run([PY,'baeume.py'],capture_output=True,text=True); print('LIVE',a.stdout.count('Schnee'),a.stderr[-200:].replace('\n',' '),flush=True)
for i,z in enumerate(AUF):
    t=time.time(); a=subprocess.run([PY,'szene.py']+z.split()+[f'out=../b{i}.png'],capture_output=True,text=True); subprocess.run([PY,'-c',f"from PIL import Image;Image.open('../b{i}.png').convert('RGB').save('../daten/b{i}.jpg',quality=93)"]); print('LIVE',i,z,round(time.time()-t),'s',a.returncode,[q[-150:] for q in a.stdout.split('\n') if 'bereit' in q or 'FERTIG' in q or 'rror' in q][-3:],a.stderr[-150:].replace('\n',' ') if a.returncode else '',flush=True)
