import requests,re,os,html,json,time
os.makedirs('daten',exist_ok=True)
S=requests.Session(); S.headers.update({'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/143 Safari/537.36','Accept-Language':'de'})
def text(h):
    h=re.sub(r'(?s)<!--.*?-->',' ',h); h=re.sub(r'(?s)<(script|style|noscript|svg).*?</\1>',' ',h); h=re.sub(r'(?i)<(br|/p|/li|/h\d|/tr|/div|/td|/dt|/dd)[^>]*>','\n',h)
    t=html.unescape(re.sub(r'<[^>]+>',' ',h)); t=re.sub(r'[ \t\xa0]+',' ',t); return re.sub(r'\n\s*\n+','\n',t)
def hol(u,n=None):
    try: r=S.get(u,timeout=35)
    except Exception as e: print('LIVE !!',u,type(e).__name__); return ''
    n=n or re.sub(r'[^a-z0-9]+','_',u.split('//')[1].lower())[:95]
    if 'pdf' in r.headers.get('content-type',''): open('daten/'+n+'.pdf','wb').write(r.content); print('LIVE pdf',r.status_code,len(r.content),u); return ''
    r.encoding=r.encoding if r.encoding and r.encoding.lower()!='iso-8859-1' else r.apparent_encoding
    open('daten/'+n+'.txt','w').write(u+' | '+str(r.status_code)+' | '+r.url+'\n'+text(r.text)); print('LIVE',r.status_code,len(r.text),u); return r.text
h=hol('https://www.neureuth.com/de/anreise'); 
for x in sorted({requests.compat.urljoin('https://www.neureuth.com/de/anreise',a) for a in re.findall(r'href="([^"]+\.pdf)"',h)}): hol(x)
for u in ('https://www.neureuth.com/media/Tegernsee.pdf','https://www.muenchen.de/freizeit/ausflugsziele/riederstein','https://www.muenchen.de/freizeit/ausflugsziele/neureuth','https://www.muenchen.de/freizeit/berge-uebersicht/berghuetten/spitzingsee','https://www.muenchen.de/freizeit/berge-uebersicht/berghuetten/tegernsee','https://www.muenchen.de/freizeit/berge-uebersicht/berghuetten/berghuetten-am-wendelstein','https://www.alpenverein-muenchen-oberland.de/huetten/alpenvereinshuetten/albert-link-huette','https://www.alpenverein-muenchen-oberland.de/taubensteinhaus','https://www.alpenverein-muenchen-oberland.de/huetten/alpenvereinshuetten/schoenfeldhuette','https://www.alpbachtal.at/de/suchen-buchen/touren/Erzherzog-Johann-Tour-342_tour_10446','https://www.kufstein.com/de/thiersee/info/kala-alm.html','https://tegernseerhuette.de/kommen','https://www.tegernsee.com/touren/bergtour-ross-und-buchstein-tegernseer-huette','https://www.tegernsee.com/pois/riedersteinkapelle','https://www.priener-huette.de','https://www.prienerhuette.com','https://www.alpenverein.de/artikel/schwierigkeitsgrade-von-bergwegen_aid_28820.html','https://alpenverein.de/huetten-wege-touren/wege/schwierigkeitsgrade-von-bergwegen_aid_28820.html','https://www.tegernsee-schliersee.de/a-auf-dem-prinzenweg-vom-schliersee-an-den-tegernsee','https://www.tegernsee.com/touren/gindelalm-neureuth-ueber-gasse-tour-nr-36-aus-dem-radltraum-sued'): hol(u)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(locale='de-DE',viewport={'width':1280,'height':1600}); s=c.new_page()
    for u in ('https://www.tegernsee-schliersee.de/a-prinzenweg-rundtour-tour-nr-19-aus-dem-radltraum-sued','https://www.tegernsee-schliersee.de/a-auf-dem-prinzenweg-vom-schliersee-an-den-tegernsee','https://www.tegernsee-schliersee.de/a-vom-hennerer-zum-bodenschneidhaus','https://www.tegernsee-schliersee.de/winterwandern','https://www.tegernsee-schliersee.de/barrierefrei-erleben-3'):
        for v in range(2):
            try:
                s.goto(u,wait_until='networkidle',timeout=70000); s.wait_for_timeout(6000)
                for f in s.frames:
                    try: 
                        t=f.inner_text('body')
                        if len(t)>400: open('daten/pw_'+re.sub(r'[^a-z0-9]+','_',u.split('//')[1])[:70]+'_'+str(s.frames.index(f))+'.txt','w').write(u+'\n'+t)
                    except Exception: pass
                print('LIVE pw',u,len(s.inner_text('body')),len(s.frames)); break
            except Exception as e: print('LIVE pw !!',u,str(e)[:80])
    b.close()
U={'User-Agent':'alpenexperte.de Datenpruefung/1.0 (+https://alpenexperte.de)'}
def br(n,p,pr='hiking-mountain'):
    for v in range(4):
        try:
            r=requests.get('https://brouter.de/brouter',params={'lonlats':'|'.join('%.6f,%.6f'%(b,a) for a,b in p),'profile':pr,'alternativeidx':0,'format':'geojson'},headers=U,timeout=70)
            if r.ok and r.text.startswith('{'):
                f=r.json()['features'][0]; open('daten/br_'+n+'.json','w').write(r.text); P=f['properties']; hh=[c[2] for c in f['geometry']['coordinates'] if len(c)>2]
                print('LIVE BR',n,round(int(P['track-length'])/1000,2),'km · filtered',P.get('filtered ascend'),'· plain',P.get('plain-ascend'),'· max',max(hh),'min',min(hh)); return
            print('LIVE BR !!',n,r.status_code,r.text[:100])
        except Exception as e: print('LIVE BR !!',n,type(e).__name__)
        time.sleep(8)
ki,tb,no,we,wu,al=(47.66189,11.88806),(47.66638,11.88854),(47.66950,11.88600),(47.66560,11.88260),(47.66092,11.88529),(47.65491,11.88682)
br('see_runde',[ki,tb,no,we,wu,ki]); time.sleep(4); br('see_albertlink',[ki,tb,no,we,wu,al,ki]); time.sleep(4); br('neureuth_tegernsee',[(47.72510,11.78900),(47.71480,11.77180)])
