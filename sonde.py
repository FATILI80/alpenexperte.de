import urllib.request,re,html,ssl
from urllib.parse import urljoin,urlparse
S={'wallberg':('https://www.wallbergbahn.de/',r'rodel|skiroute|winter|preise|zeiten',r'\d[\d.,]* ?(?:km|m\b|Hm|Höhenmeter)|Kleinkind|Verleih|Naturrodelbahn|Glaslhang'),
'blomberg':('https://www.blombergbahn.de/',r'rodel|winter|blitz|preise|zeiten',r'\d[\d.,]* ?(?:km|Hm|Höhenmeter)|Nachtrodeln|samstag|Naturrodelbahn|ganzjährig'),
'spitzing':('https://www.alpenbahnen-spitzingsee.de/',r'ski|pist|park|taubenstein|langlauf|loipe|winter|lift|anlagen|zahlen',r'\d[\d.,]* ?(?:km|Hm)|Taubenstein|Snowpark|Funslope|Loipe|Saison'),
'brauneck':('https://www.brauneck-bergbahn.de/',r'ski|pist|winter|zahlen|lift|preise',r'\d[\d.,]* ?(?:km|Höhenmeter)|Weltcup|Saison|Lifte'),
'sudelfeld':('https://www.sudelfeld.de/',r'ski|pist|winter|zahlen|lift',r'\d[\d.,]* ?km|Saison|Abfahrten|beschnei|Lifte'),
'wendelstein':('https://www.wendelsteinbahn.de/',r'ski|pist|winter|saison',r'\d[\d.,]* ?km|Saison|Westabfahrt|beschnei|Schlepplift|Skibetrieb'),
'oedberg':('https://www.oedberg.de/',r'ski|pist|winter|rodel|flutlicht|preise|zeiten',r'\d[\d.,]* ?(?:km|m\b)|Flutlicht|Tubing|Rodel'),
'christlum':('https://www.christlum.at/',r'ski|pist|winter|zahlen|lift|saison',r'\d[\d.,]* ?km|Saison|beschnei|Lifte'),
'hocheck':('https://www.hocheck.com/',r'ski|rodel|winter|flutlicht',r'\d[\d.,]* ?(?:km|m\b)|Flutlicht|Kurven'),
'kreuth':('https://www.hirschberglifte.de/',r'ski|pist|winter|lift',r'\d[\d.,]* ?km|Saison|Lift'),
'wildkogel':('https://www.wildkogel-arena.at/',r'rodel',r'14 km|\d+ ?(?:Minuten|Min)|Saison|montag')}
def g(u):
    r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) Chrome/130','Accept-Language':'de'}),timeout=25); return r.geturl(),r.read(3000000).decode('utf8','ignore')
def tx(h): return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',re.sub(r'<(script|style).*?</\1>',' ',h,flags=re.S))))
for n,(u,L,K) in S.items():
    try: b,h=g(u)
    except Exception as e: print('LIVE',n,u,repr(e)[:90]); continue
    d=urlparse(b).netloc; seen={b}; todo=[]
    for a in re.findall(r'href="([^"#]+)"',h):
        x=urljoin(b,html.unescape(a))
        if urlparse(x).netloc==d and x not in seen and re.search(L,x,re.I) and not re.search(r'\.(pdf|jpg|png|css|js|webp|svg)|/en/|/it/|wp-json|feed',x): seen.add(x); todo.append(x)
    print('LIVE ##',n,b,len(todo)); seenT=set()
    for x in [b]+todo[:22]:
        try: t=tx(g(x)[1])
        except Exception as e: continue
        o=[]
        for m in re.finditer(K,t,re.I):
            s=t[max(0,m.start()-70):m.end()+60]; k=s[40:90]
            if k not in seenT and (re.search(r'\d',s)): seenT.add(k); o.append(s)
        if o: print('LIVE',n,x,'::',' ¦ '.join(o[:9])[:1300])
