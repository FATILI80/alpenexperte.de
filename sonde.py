import requests,re,io,pdfplumber
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}
for l in('355','356','359'):
    for v in('s27_2','s27_3','s27_4','s27_5','j27_1','j27_2'):
        u=f'https://efa.mvv-muenchen.de/ttb2/mvv_19{l}___H_{v}.pdf'; q=requests.get(u,headers=H,timeout=60)
        if q.content[:4]!=b'%PDF': continue
        print('LIVE #####',u)
        with pdfplumber.open(io.BytesIO(q.content)) as p: t='\n'.join((x.extract_text() or '') for x in p.pages)
        for z in t.split('\n'):
            if re.search(r'(?i)Bahnhof|Wallbergbahn|gültig|Schliersee|Wiessee, Linden|^\d{3} |Zone Mo',z): print('LIVE',z[:330])
        break
