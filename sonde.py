src=open(__file__.replace('q3.py','q3.py')).read()
import requests,re,html,io
from pypdf import PdfReader
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}
def g(u):
    try:
        r=requests.get(u,headers=H,timeout=60)
        if r.content[:4]==b'%PDF': t=' '.join((p.extract_text() or '') for p in PdfReader(io.BytesIO(r.content)).pages)
        else: t=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?s)<(script|style).*?</\1>','',r.text)))
        return r.status_code,re.sub(r'\s+',' ',t),r.url
    except Exception as e: return 0,repr(e)[:100],u
D='https://www.alpenverein-muenchen-oberland.de/mitgliederservice/alpine-beratung-dav/tourentipps/bayerische-voralpen-mitte/'
L=[(D+'leonhardstein_bergwanderung','Ausgangspunkt|Schwierigkeit|Einkehr|I\\)'),(D.rstrip('/'),'Leonhard|Brecherspitz'),
('https://www.mondscheinrodeln.de/','Dezember|März|beleuchtet'),
(D+'ross-und-buchstein_bergwanderung','Schwierigkeit|Drahtseil|Nordseite|Altweiber'),
('https://www.tegernseer-huette.de/anreise','Bayerwald|Steig')]
for u,p in L:
    c,t,z=g(u); print('LIVE ##',c,z[:120],len(t))
    if c==200:
        for m in list(re.finditer(p,t))[:4]: print('LIVE   ',t[max(0,m.start()-130):m.end()+200])
