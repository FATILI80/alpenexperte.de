import subprocess,os,json,time,urllib.request
def g(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read().decode()
j=json.loads(g('https://alpenexperte.de/api/warnung')); print('LIVE stand',json.dumps(j,ensure_ascii=False)[:900],flush=True)
R='https://raw.githubusercontent.com/FATILI80/alpenexperte.de/main/'
os.makedirs('w/api',exist_ok=True)
for f in ['api/_warnung.js','api/wetter.js','warnung-sw.js']: open('w/'+f,'w').write(g(R+f))
open('w/s.js','w').write('''
const http=require('http'),fs=require('fs'),crypto=require('crypto'),W=require('./api/_warnung.js');
const jwk=crypto.generateKeyPairSync('ec',{namedCurve:'P-256'}).privateKey.export({format:'jwk'});
http.createServer(async(q,r)=>{const u=q.url;
 if(u==='/key')return r.end(W.oeffentlich(jwk));
 if(u==='/warnung-sw.js'){r.setHeader('Content-Type','text/javascript');return r.end(fs.readFileSync('warnung-sw.js'));}
 if(u==='/send'){let b='';for await(const c of q)b+=c;const a=JSON.parse(b);const x=await fetch(a.endpoint,{method:'POST',body:W.verschluesseln(a,JSON.stringify({titel:'✅ Test',text:'Hallo Alm',id:'test'})),headers:{Authorization:W.vapid(jwk,a.endpoint),'Content-Encoding':'aes128gcm','Content-Type':'application/octet-stream',TTL:'1800',Urgency:'high'}});return r.end(x.status+' '+await x.text());}
 r.setHeader('Content-Type','text/html');r.end('<h1>x</h1>');}).listen(8080);''')
subprocess.Popen(['node','s.js'],cwd='w'); time.sleep(2)
subprocess.Popen(['Xvfb',':9','-screen','0','900x700x24']); os.environ['DISPLAY']=':9'; time.sleep(1)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    c=p.chromium.launch_persistent_context('/tmp/prof',channel='chrome',headless=False,ignore_default_args=['--disable-background-networking','--disable-component-update','--disable-sync'])
    print('LIVE chrome',c.browser.version if c.browser else '')
    c.grant_permissions(['notifications'],origin='http://localhost:8080'); pg=c.new_page(); pg.goto('http://localhost:8080/content/warnung/index.html')
    print('LIVE ergebnis',pg.evaluate('''async()=>{const k=await (await fetch('/key')).text();const b=Uint8Array.from(atob(k.replace(/-/g,'+').replace(/_/g,'/')+'='),c=>c.charCodeAt(0));
     const r=await navigator.serviceWorker.register('/warnung-sw.js',{scope:'/content/warnung/'});await new Promise(o=>{const t=setInterval(()=>{if(r.active){clearInterval(t);o()}},100)});
     let a,err;for(let i=0;i<5;i++){try{a=await r.pushManager.subscribe({userVisibleOnly:true,applicationServerKey:b});break}catch(e){err=e.message;await new Promise(o=>setTimeout(o,4000))}} if(!a)return 'abo fehler '+err;
     const s=await (await fetch('/send',{method:'POST',body:JSON.stringify(a)})).text();
     for(let i=0;i<40;i++){const n=await r.getNotifications();if(n.length)return s+' | ANGEZEIGT nach '+i/2+'s: '+n[0].title+' / '+n[0].body+' / '+JSON.stringify(n[0].actions);await new Promise(o=>setTimeout(o,500))}
     return s+' | nichts angezeigt '+new URL(a.endpoint).host}'''))
    c.close()
