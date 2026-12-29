import subprocess,time,os,json
U='https://github.com/FATILI80/alpenexperte.de.git'
subprocess.run(['git','clone','-q','--depth','1','-b','vorhersage',U,'v'],check=True); subprocess.run(['git','clone','-q','--depth','1','-b','main','--filter=blob:none','--sparse',U,'m'],check=True); subprocess.run(['git','-C','m','sparse-checkout','set','scripts'],check=True)
r=json.load(open('v/roh.json')); print('LIVE roh',{k:(list(r[k])[:4] if isinstance(r[k],dict) else r[k]) for k in r}, 'tegernsee' in r.get('d2',{}), 'tegernsee' in r.get('eu',{}))
t=time.time()
p=subprocess.Popen(['python3','-u','m/scripts/vorhersage.py','v'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
import threading
def raus():
    for z in p.stdout: print('LIVE',round(time.time()-t),z.rstrip()[:300],flush=True)
th=threading.Thread(target=raus); th.start()
try: p.wait(420)
except subprocess.TimeoutExpired: print('LIVE ZEIT ABGELAUFEN'); subprocess.run(['bash','-c',"ps aux | grep vorhersage | head; cat /proc/$(pgrep -f scripts/vorhersage.py | head -1)/wchan"]); p.kill()
th.join(5); d=json.load(open('v/vorhersage.json')); print('LIVE',d['erzeugt'],'tegernsee' in d['punkte'],d['laeufe'])
if 'tegernsee' in d['punkte']: q=d['punkte']['tegernsee']; print('LIVE',q['modellhoehe'],q['abstand_km'],q['modell'],q['t'][44:70])
