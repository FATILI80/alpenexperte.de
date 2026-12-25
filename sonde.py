import urllib.request as u,re,urllib.parse as q,html
H={'User-Agent':'Mozilla/5.0 (alpenexperte.de)'}
def g(x): r=u.urlopen(u.Request(x,headers=H),timeout=30);return r.geturl(),r.headers.get('content-type'),r.headers.get('last-modified'),r.read()
S={}
for b in ['https://www.firstalm.de/','https://www.mondscheinrodeln.de/']:
    try:
        U,c,l,t=g(b);t=t.decode('utf8','ignore');L=sorted({q.urljoin(U,m) for m in re.findall(r'href="([^"#]+)"',t)});print('LIVE',U,len(t),[x for x in L if 'firstalm' in x or 'mondschein' in x][:45])
        for x in L:
            if re.search('speise|karte|menu|essen|kueche|gastro|restaurant|\.pdf',x,re.I): S[x]=1
    except Exception as e: print('LIVE',b,e)
for x in list(S)[:14]:
    try:
        U,c,l,b=g(x);t='' if b'%PDF' in b[:9] else re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?s)<(script|style).*?</\1>','',b.decode('utf8','ignore')))));print('LIVE K',U,c,l,len(b),t[:900])
        for m in re.findall(r'href="([^"]+\.(?:pdf|jpg|png))"',b.decode('utf8','ignore') if t else '')[:12]: print('LIVE   ->',q.urljoin(U,m))
    except Exception as e: print('LIVE K',x,e)
