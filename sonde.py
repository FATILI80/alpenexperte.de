import requests,re,os,gzip,html,json
os.makedirs('daten',exist_ok=True)
S=requests.Session(); S.headers.update({'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/143 Safari/537.36','Accept-Language':'de'})
def g(u,t=40):
    try: return S.get(u,timeout=t)
    except Exception as e: print('LIVE !!',u,type(e).__name__); return None
def text(h):
    h=re.sub(r'(?s)<(script|style|noscript|svg).*?</\1>',' ',h); h=re.sub(r'(?i)<(br|/p|/li|/h\d|/tr|/div|/td)[^>]*>','\n',h)
    t=html.unescape(re.sub(r'<[^>]+>',' ',h)); t=re.sub(r'[ \t\xa0]+',' ',t); return re.sub(r'\n\s*\n+','\n',t)
def sichern(u,name=None):
    r=g(u); 
    if r is None: return ''
    n=name or re.sub(r'[^a-z0-9]+','_',u.split('//')[1].lower())[:90]; ct=r.headers.get('content-type','')
    if 'pdf' in ct: open('daten/'+n+'.pdf','wb').write(r.content); print('LIVE pdf',r.status_code,len(r.content),u); return ''
    r.encoding=r.encoding if r.encoding and r.encoding.lower()!='iso-8859-1' else r.apparent_encoding
    t=text(r.text); open('daten/'+n+'.txt','w').write(u+' | '+str(r.status_code)+' | '+r.url+'\n'+t); print('LIVE',r.status_code,len(t),u,'->',n); return r.text
def karte(u,tiefe=0):
    r=g(u); 
    if r is None or not r.ok: return []
    b=r.content
    if u.endswith('.gz'):
        try: b=gzip.decompress(b)
        except Exception: pass
    s=b.decode('utf8','replace'); L=[html.unescape(x) for x in re.findall(r'<loc>\s*([^<]+?)\s*</loc>',s)]
    if '<sitemapindex' in s[:2000] and tiefe<2: return [y for x in L[:60] for y in karte(x,tiefe+1)]
    return L
B='https://www.tegernsee-schliersee.de/'
for x in 'a-albert-link-huette a-rund-um-den-spitzingsee a-berggasthof-blecksteinhaus a-kreuzbergalm a-berggasthof-obere-firstalm a-obere-firstalm a-rodelbahn-obere-firstalm a-prinzenweg-rundtour-tour-nr-19-aus-dem-radltraum-sued a-auf-dem-prinzenweg-vom-schliersee-an-den-tegernsee a-bodenschneidhaus a-vom-spitzingsee-auf-die-bodenschneid a-vom-hennerer-zum-bodenschneidhaus rodeln winterwandern-rodeln'.split(): sichern(B+x)
A=karte('https://www.tegernsee.com/sitemap.xml'); R=sorted({x for x in A if re.search(r'rodel|galaun|riederstein|neureuth|wallberghaus|buchstein|tegernseer-huette|kreuzbergalm|bodenschneid',x,re.I) and '/en/' not in x}); print('LIVE Karte',len(A),len(R))
for x in R: print('LIVE  ',x)
for x in [y for y in R if re.search(r'rodel|gastronomie/(altes-wall|tegernseer|berggast)|buchstein|kreuzbergalm|riederstein|galaun',y)][:40]: sichern(x)
for u in ('https://www.fischbachau.de/a-bergwirtschaft-kesselalm','https://www.fischbachau.de/a-zur-kesselalm','https://www.fischbachau.de/winterwandern-rodeln','https://www.kufstein.com/de/tours/naturrodelbahn-kala-alm.html','https://kesselalm.com/','https://firstalm.de/wegbeschreibung'): sichern(u)
for d in ('https://www.blecksteinhaus.com','https://www.kala-alm.at','https://www.tegernseerhuette.de','https://bodenschneidhaus.de','https://kesselalm.com'):
    h=sichern(d); 
    L=sorted({requests.compat.urljoin(d+'/',html.unescape(x)).split('#')[0] for x in re.findall(r'href="([^"#]+)"',h)}); L=[x for x in L if d.split('//')[1].replace('www.','') in x and not re.search(r'\.(css|js|png|jpe?g|svg|ico|webp|woff2?|xml|json)(\?|$)|feed|wp-json|xmlrpc',x)]
    print('LIVE Links',d,len(L))
    for x in L[:25]: print('LIVE  ',x); sichern(x)
K=karte('https://www.kufstein.com/sitemap.xml'); 
for x in sorted({x for x in K if re.search(r'34[0-9]|325|erzherzog|ackernalm|kala|mountainbike|valepp|sonnwendjoch',x,re.I)})[:40]: print('LIVE K',x)
