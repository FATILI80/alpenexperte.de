import requests,re,os,html,json,time
os.makedirs('daten',exist_ok=True)
S=requests.Session(); S.headers.update({'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/143 Safari/537.36','Accept-Language':'de'})
def text(h):
    h=re.sub(r'(?s)<!--.*?-->',' ',h); h=re.sub(r'(?s)<(script|style|noscript|svg).*?</\1>',' ',h); h=re.sub(r'(?i)<(br|/p|/li|/h\d|/tr|/div|/td|/dt|/dd)[^>]*>','\n',h)
    t=html.unescape(re.sub(r'<[^>]+>',' ',h)); t=re.sub(r'[ \t\xa0]+',' ',t); return re.sub(r'\n\s*\n+','\n',t)
def hol(u):
    try: r=S.get(u,timeout=35)
    except Exception as e: print('LIVE !!',u,type(e).__name__); return ''
    n=re.sub(r'[^a-z0-9]+','_',u.split('//')[1].lower())[:95]
    if 'pdf' in r.headers.get('content-type',''): open('daten/'+n+'.pdf','wb').write(r.content); print('LIVE pdf',r.status_code,u); return ''
    r.encoding=r.encoding if r.encoding and r.encoding.lower()!='iso-8859-1' else r.apparent_encoding
    open('daten/'+n+'.txt','w').write(u+' | '+str(r.status_code)+' | '+r.url+'\n'+text(r.text)); print('LIVE',r.status_code,len(r.text),u); return r.text
B='https://www.tegernsee-schliersee.de/'
for x in 'a-berggasthof-klausenhuette a-almbad-huberspitz-1 a-freudenreich-alm a-obere-maxlraineralm a-obere-maxlraineralm-1 a-rotwandhaus a-schoenfeldhuette-1 a-dav-huette-taubensteinhaus-1 a-gindelalm-1 a-gindelalm-2 a-gindelalm-3 a-berggasthof-untere-firstalm a-alte-wurzhuette a-bodenschneidhaus a-schliersbergalm1 a-valepper'.split(): hol(B+x)
for u in ('https://www.bayrischzell.de/a-berggasthof-walleralm','https://www.lenggrieserhuette.de/kontakt.html','https://www.lenggrieserhuette.de/uebernachten.html','https://www.lenggrieserhuette.de/impressum-agb.html','https://www.rotwandhaus.de/anfahrt-kontakt','https://www.rotwandhaus.de/kontakt','https://www.rotwandhaus.de/aufstieg','https://www.obere-maxlraineralm.com/','https://www.erfurterhuette.at/','https://www.tegernsee.com/pois/hirschberg-rodelbahn'): hol(u)
for d,m in (('https://www.obere-maxlraineralm.com/','kontakt|uebernacht|impressum|anreise|aufstieg|oeffnung'),('https://www.lenggrieserhuette.de/','kontakt|impressum|uebernacht|lage|aufstieg|raeum'),('https://www.rotwandhaus.de/','kontakt|anfahrt|uebernacht|aufstieg'),('https://www.erfurterhuette.at/','oeffnung|öffnung|preise|kontakt'),('https://www.walleralm.de/','kontakt|anfahrt|oeffnung|winter|impressum'),('https://www.forsthausvalepp.de/','oeffn|öffn|kontakt'),('https://almbad.de/','huberspitz')):
    h=hol(d); L=sorted({requests.compat.urljoin(d,html.unescape(x)).split('#')[0] for x in re.findall(r'href=["\']([^"\'#]+)["\']',h)}); dom=d.split('//')[1].split('/')[0].replace('www.','')
    for x in [x for x in L if dom in x and re.search(m,x,re.I) and not re.search(r'\.(css|js|png|jpe?g|svg|ico|webp|woff2?|xml|json|pdf)(\?|$)',x)][:9]: hol(x)
U={'User-Agent':'alpenexperte.de Datenpruefung/1.0 (+https://alpenexperte.de)'}
def br(n,p):
    for pr in ('hiking-mountain','trekking'):
        for v in range(3):
            try:
                r=requests.get('https://brouter.de/brouter',params={'lonlats':'|'.join('%.6f,%.6f'%(b,a) for a,b in p),'profile':pr,'alternativeidx':0,'format':'geojson'},headers=U,timeout=60)
                if r.ok and r.text.startswith('{'):
                    f=r.json()['features'][0]; open('daten/br_'+n+'_'+pr+'.json','w').write(r.text); P=f['properties']; h=[c[2] for c in f['geometry']['coordinates'] if len(c)>2]
                    print('LIVE BR',n,pr,round(int(P['track-length'])/1000,2),'km · filtered',P.get('filtered ascend'),'· plain',P.get('plain-ascend'),'· Höhe',h[0],'→',h[-1],'max',max(h),'min',min(h)); break
                print('LIVE BR !!',n,pr,r.status_code,r.text[:90])
            except Exception as e: print('LIVE BR !!',n,type(e).__name__)
            time.sleep(6)
        time.sleep(2)
tb,uf,of=(47.66638,11.88854),(47.66757,11.85151),(47.67025,11.85404); ki,al,wu=(47.66189,11.88806),(47.65491,11.88682),(47.66092,11.88529); kl=(47.66638,11.87420)
br('taubenstein_untere_obere',[tb,uf,of]); br('kirche_untere_obere',[ki,uf,of]); br('sattel_obere',[(47.67245,11.88625),of]); br('bahnhof_duernbach',[(47.70626,11.87338),(47.70020,11.86685)]); br('kirche_albertlink',[ki,al])
