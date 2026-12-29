import requests,re,io,pdfplumber
H={'User-Agent':'Mozilla/5.0'}; D='https://www.alpenverein-muenchen-oberland.de/uploads/images/'
for u in('bNwTvBzKKrd1lPjvRbvmAg/netz-oberland-winter-2026-12-13.pdf','w4MlcQVNCDfUdfP20keM6A/netz-oberland-werktags-winter-2026-12-13.pdf'):
    r=requests.get(D+u,headers=H,timeout=40)
    with pdfplumber.open(io.BytesIO(r.content)) as p:
        for x in p.pages:
            t=x.extract_text() or ''
            if 'RB 57' in t: print('\n'.join('LIVE '+l for l in t.split('\n') if re.search(r'RB 57|356|355|359|360|Sutten|gratis|Angaben|Moni|Gmund',l)))
    print('LIVE =====')
for p in('wassertemperatur','wasserstand'):
    r=requests.get(f'https://www.gkd.bayern.de/de/seen/{p}/bayern/gmund_tegernsee-18201303/messwerte',headers=H,timeout=40); print('LIVE',p,r.status_code,re.findall(r'(\d\d\.\d\d\.\d{4} \d\d:\d\d)(?:(?!\d\d\.\d\d\.\d{4})[\s\S]){0,250}?<td[^>]*>\s*(-?\d+(?:,\d+)?)\s*<',r.text)[:3])
for u in('https://www.wallbergbahn.de/winter/betriebszeiten/','https://www.wallbergbahn.de/'):
    t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style).*?</\1>','',requests.get(u,headers=H,timeout=40).text,flags=re.S))); print('LIVE',u,[t[max(0,m.start()-100):m.start()+160] for m in re.finditer(r'(?i)rodelbahn',t)][:4])
