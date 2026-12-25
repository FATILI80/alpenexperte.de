import urllib.request as u,re,subprocess,os,urllib.parse as q
H={'User-Agent':'Mozilla/5.0 (alpenexperte.de)'}
def g(x): return u.urlopen(u.Request(x,headers=H),timeout=45).read()
L=['https://efa.mvv-muenchen.de/ttb2/mvv_19362___H_s26_1.pdf','https://efa.mvv-muenchen.de/ttb2/mvv_19362___H_s27_1.pdf','https://efa.mvv-muenchen.de/ttb2/mvv_19362___H_s27.pdf','https://efa.mvv-muenchen.de/ttb2/mvv_19362___H_j27_1.pdf']
try:
    t=g('https://www.alpenbahnen-spitzingsee.de/de/anfahrt-kontakt.html').decode('utf8','ignore')
    for m in re.findall(r'href="([^"]+)"[^>]*>(?:(?!</a>).)*?362',t,re.S)+re.findall(r'href="([^"]+\.pdf[^"]*)"',t): L.append(q.urljoin('https://www.alpenbahnen-spitzingsee.de/',m))
except Exception as e: print('LIVE ab',e)
os.makedirs('daten',exist_ok=True)
for i,x in enumerate(dict.fromkeys(L)):
    try:
        b=g(x);print('LIVE OK',x,len(b),b[:5])
        if b[:4]==b'%PDF': open(f'daten/b{i}.pdf','wb').write(b)
    except Exception as e: print('LIVE NEIN',x,e)
