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
B='https://geodaten.bayern.de/denkmal_static_data/externe_denkmalliste/pdf/denkmalliste_merge_'
L=[(B+'182114.pdf','178[0-9]|Welden|geweiht'),(B+'187179.pdf','Rheinstein|Schloss Maxlrain'),
('https://www.fischbachau.de/wallfahrtskapelle-birkenstein','1786|Weihe'),('https://www.fischbachau.de/birkenstein','1786|Weihe'),
('https://www.wallfahrt-birkenstein.de/','1786|Weihe|Geschichte'),('https://www.wallfahrt-birkenstein.de/geschichte','1786'),
('https://www.erzbistum-muenchen.de/cms-media/media-11943820.pdf','1786|404'),
('https://de.wikipedia.org/wiki/Maxlrain_(Adelsgeschlecht)','1734|Rheinstein'),('https://de.wikipedia.org/wiki/Schloss_Maxlrain','1734|Rheinstein'),
('https://www.hdbg.eu/burgen/detail/schloss-maxlrain/','1734|Rheinstein'),
('https://services.alpenverein.de/chameleon/public/16666/brecherspitz-_berschreitung-23-2010_16666.pdf','Ostgrat|Grat'),
('https://www.alpenverein-muenchen-oberland.de/alpinwelt/archiv/spitzing-reportage-alpinwelt-4-2022','Ostgrat'),
('https://www.alpenverein-muenchen-oberland.de/uploads/images/ciG00F5aO3RT4lDLJhj4Rg/suedwestschmankerl_buchstein_bv.pdf','Buchsteinf|Kalk'),
('https://www.brandenberg.tirol.gv.at/','Klause'),
('https://www.schliersee.de/spitzingsee-parken','Kurvenlift'),('https://www.schliersee.de/parken','Kurvenlift')]
for u,p in L:
    c,t,z=g(u); print('LIVE ##',c,z[:120],len(t))
    if c==200:
        for m in list(re.finditer(p,t))[:4]: print('LIVE   ',t[max(0,m.start()-130):m.end()+200])
