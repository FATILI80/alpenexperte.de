import requests,re,html
H={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36','Accept-Language':'de'}
K=r'Betten|Schlafpl|Lager\b|Lagerpl|Matratzen|Gehzeit|Ruhetag|geöffnet|Öffnungszeit|geschlossen|Höhenmeter|\d,?\d* ?(?:Std|Stunden)'
def show(u,w=230,n=8):
    try:
        r=requests.get(u,headers=H,timeout=25); t=re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>',' ',r.content.decode('utf8','replace')); t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t))); print('LIVE ##',r.status_code,u,'->',r.url,len(t)); last=-999;c=0
        for m in re.finditer(K,t):
            if m.start()-last>w and c<n: print('LIVE  >',t[max(0,m.start()-90):m.start()+w]); last=m.start(); c+=1
    except Exception as e: print('LIVE ##',u,type(e).__name__)
D='https://www.alpenverein-muenchen-oberland.de/'
for u in [D+'rotwandhaus',D+'blecksteinhaus',D+'taubensteinhaus',D+'bodenschneidhaus',D+'selbstversorgerhuetten/haus-spitzingsee',D+'huetten/rotwandhaus','https://www.rotwandhaus.de/','https://www.blecksteinhaus.de/','https://www.bodenschneidhaus.de/','https://www.gindelalm.de/','https://www.kreuzbergalm.de/','https://www.mitteralm.de/','https://www.aueralm.de/','https://www.wallberghaus.de/','https://www.lenggrieser-huette.de/','https://www.brauneckgipfelhaus.de/','https://www.brauneck-gipfelhaus.de/','https://www.dalfazalm.at/','https://www.ruebezahl.at/','https://www.ruebezahlalm.at/','https://www.priener-huette.de/','https://www.firstalm.de/wegbeschreibung']: show(u)
