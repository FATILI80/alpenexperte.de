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
z=AUF[0]; P=subprocess.Popen([PY,'film.py']+z.split()+['out=../bilder'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
for q in P.stdout:
    if any(x in q for x in('BILD','Strecke','Weg','Rand','ger','rror','line ','ABBR','Killed')): print('LIVE',q.strip()[:220],flush=True)
print('LIVE Ende',P.wait(),len(glob.glob('../bilder/*.jpg')))
if 'einzeln=1' in z: subprocess.run('cp ../bilder/*.jpg ../daten/',shell=True)
else:
    subprocess.run('uv pip install -q --python ../v/bin/python imageio-ffmpeg',shell=True); FF=subprocess.check_output([PY,'-c','import imageio_ffmpeg as f;print(f.get_ffmpeg_exe())'],text=True).strip(); n0=min(int(os.path.basename(f)[1:5]) for f in glob.glob('../bilder/*.jpg'))
    subprocess.run([FF,'-y','-loglevel','error','-framerate','24','-start_number',str(n0),'-i','../bilder/f%04d.jpg','-c:v','libx264','-crf','12','-preset','slow','-pix_fmt','yuv420p',f'../daten/t{n0:04d}.mp4']); print('LIVE',os.popen('ls -la ../daten').read().replace(chr(10),' | '))
