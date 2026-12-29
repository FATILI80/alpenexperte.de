import requests,re,io,pdfplumber
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}
for u in ('https://www.gkd.bayern.de/de/seen/wassertemperatur/bayern/gmund_tegernsee-18201303/messwerte',):
    q=requests.get(u,headers=H,timeout=40); print('LIVE',q.status_code,len(q.text),re.findall(r'(\d\d\.\d\d\.\d{4} \d\d:\d\d)(?:(?!\d\d\.\d\d\.\d{4})[\s\S]){0,250}?<td[^>]*>\s*(-?\d+(?:,\d+)?)\s*<',q.text)[:3])
U='https://efa.mvv-muenchen.de/ttb2/mvv_19360___H_s27_1.pdf'
for l in('355','356','359','360'):
    u=U.replace('360',l); q=requests.get(u,headers=H,timeout=60); print('LIVE #####',l,q.status_code,u[-60:])
    if q.content[:4]==b'%PDF':
        with pdfplumber.open(io.BytesIO(q.content)) as p:
            t='\n'.join((x.extract_text() or '') for x in p.pages)
        for z in t.split('\n'):
            if re.search(r'(?i)Bahnhof|Wallbergbahn|Moni-Alm|gültig|Betrieb|Schliersee|Fahrplanstand|Ringlinie|Söllbach|Bad Wiessee, Linden|Samstag',z): print('LIVE',z[:330])
