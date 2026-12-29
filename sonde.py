import requests,re,io,subprocess,sys
H={'User-Agent':'Mozilla/5.0'}

import pdfplumber
def pdf(u,n=6000,pat=None):
    r=requests.get(u,headers=H,timeout=40); print('LIVE',r.status_code,len(r.content),u[-90:],r.headers.get('last-modified'))
    if r.status_code!=200 or not r.content.startswith(b'%PDF'): return
    with pdfplumber.open(io.BytesIO(r.content)) as p:
        t='\n'.join((x.extract_text() or '') for x in p.pages[:4])
    print('\n'.join('LIVE '+l for l in t[:n].split('\n')))
pdf('https://www.seenschifffahrt.de/fileadmin/user_upload/Fahrplaene/TS/TS_timetable_winter_2026-27.pdf',5200)
B='https://www.mvv-muenchen.de/fileadmin/mediapool/downloads/fahrplanmedien/'
for l in('356','359','360','358'):
    for v in('2027/%s-s27-1-MFP_M.pdf','2027/%s-j27-1-MFP_M.pdf','2026/%s-s26-1-MFP_M.pdf'):
        r=requests.head(B+v%l,headers=H,timeout=30); print('LIVE',r.status_code,v%l,r.headers.get('last-modified'))
r=requests.get('https://www.mvv-muenchen.de/plaene-bahnhoefe/fahrplanauskunft/minifahrplaene/index.html',headers=H,timeout=40); print('LIVE mini',r.status_code,len(r.text),re.findall(r'href="([^"]*35[69][^"]*)"',r.text)[:10])
for p in('seen/wassertemperatur/bayern/gmund_tegernsee-18201303','seen/wasserstand/bayern/gmund_tegernsee-18201303'):
    r=requests.get(f'https://www.gkd.bayern.de/de/{p}/messwerte',headers=H,timeout=40); print('LIVE',r.status_code,re.findall(r'(\d\d\.\d\d\.\d{4} \d\d:\d\d)(?: Uhr)?</td><td[^>]*>\s*([\d,]+)',r.text)[:3])
D='https://www.alpenverein-muenchen-oberland.de/uploads/images/'
pdf(D+'bNwTvBzKKrd1lPjvRbvmAg/netz-oberland-winter-2026-12-13.pdf',7000)
pdf(B+'2026/359-s26-1-MFP_M.pdf',2500)
