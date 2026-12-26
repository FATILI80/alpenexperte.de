import requests,re,html,io
from pypdf import PdfReader
H={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36','Accept-Language':'de'}
def txt(u):
    r=requests.get(u,headers=H,timeout=30); t=r.content.decode('utf8','replace')
    ln=re.findall(r'href="([^"]+)"',t); t=re.sub(r'(?s)<(script|style|nav|header|footer)[^>]*>.*?</\1>',' ',t)
    return r.status_code,r.url,re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t))),ln
for u,a in [('https://www.monte-mare.de/tegernsee/preise-zeiten',2500),('https://www.monte-mare.de/tegernsee/saunaschiff',1200),('https://www.museumtegernseertal.de/oeffnung.html',1800),('https://www.schliersee.de/sommer/kultur-lebensart/museen/',3000),('https://www.tegernsee.com/familie/praktische-infos/urlaub-mit-hund/hundestraende',2500),('https://www.schliersbergalm.de/preise.html',2500),('https://www.schliersbergalm.de/',800),('https://www.hausham.de/de/freizeit/museen/bergbaumuseum/',6000)]:
    try:
        s,v,t,l=txt(u); print('LIVE ##',s,v); 
        i=max(0,t.find('Bergbaumuseum')) if 'hausham' in u else 0
        print('LIVE',t[i:i+a]); print('LIVE L',[x for x in sorted(set(l)) if re.search('museum|Museum|heimat|sauna|rodel|freizeit|spiel|oeffn|Bade',x)][:25])
    except Exception as e: print('LIVE ##',u,repr(e)[:100])
for u,k in [('https://www.hausham.de/fileadmin/Dateien/Cross7/Root/de/Gemeinde/Wissenswertes/Gemeindenachrichten/Gemeindeblatt_35_2025.pdf','museum'),('https://www.hausham.de/fileadmin/Dateien/Cross7/Root/de/Gemeinde/Wissenswertes/Burgerinformationsbroschure/Broschure.pdf','museum'),('https://www.erzbistum-muenchen.de/cms-media/media-11943820.pdf','1673|1710|Statue|Gnadenbild')]:
    try:
        r=requests.get(u,headers=H,timeout=60); print('LIVE ##',r.status_code,u,len(r.content))
        x=' '.join((p.extract_text() or '') for p in PdfReader(io.BytesIO(r.content)).pages); x=re.sub(r'\s+',' ',x)
        last=-999
        for m in re.finditer(k,x):
            if m.start()-last>400: print('LIVE  >',x[max(0,m.start()-200):m.start()+400]); last=m.start()
    except Exception as e: print('LIVE ##',u,repr(e)[:100])
