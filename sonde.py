import requests,re,html
H={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36','Accept-Language':'de'}
def show(u,k,w=260,n=6):
    try:
        r=requests.get(u,headers=H,timeout=30); print('LIVE ##',r.status_code,r.url,len(r.content),r.headers.get('content-type'))
        if 'pdf' in r.headers.get('content-type',''): return
        t=re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>',' ',r.content.decode('utf8','replace')); t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t))); last=-9999;c=0
        for m in re.finditer(k,t):
            if m.start()-last>w and c<n: print('LIVE  >',t[max(0,m.start()-150):m.start()+w]); last=m.start(); c+=1
    except Exception as e: print('LIVE ##',u,repr(e)[:90])
for h in ('www2','test-www','www'): show(f'https://{h}.erzbistum-muenchen.de/cms-media/media-11943820.pdf','x')
show('https://www.muenchen.de/freizeit/seen/spitzingsee','18|16,3|Boot|Liege|Höhe|kühl')
show('https://www.muenchen.de/freizeit/seen/tegernsee','tief|Tiefe|km²|Fläche|Sand|Hund|Strandbad',220,8)
show('https://www.tegernsee.com/a-strandbad-point','Sand|flach|steil')
show('https://servus-schliersee.de/?p=6742','950|metre|meter|dry|rodel|toboggan|Alpine|Alpen')
show('https://servus-schliersee.de/?p=7416','winter|Winter|clear|snow')
show('https://www.hoehenrausch.de/wandern/kinder/schliersbergalm/','rodel|Rodel|Alpenroller|Spielplatz')
show('https://www.muenchen.travel/pois/berge-seen/schliersee','Spielplatz|Erlebnispfad|km|Rundweg')
show('https://www.schliersee.de/sommer/schliersee-erleben/erlebenswert/','odelbahn|Spielplatz|Baumerlebnis|Schliersbergalm|Rundweg',350,9)
show('https://www.seenschifffahrt.de/de/tegernsee/','Advent|Pendel|Weihnacht')
