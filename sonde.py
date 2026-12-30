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
L=[('https://alpbachtal.at/en/region/a-z/Jausenstation-Erzherzog-Johann-Klause_isd_829350','(?i)closed'),
('https://www.alpbachtal.at/de/region/a-z/Jausenstation-Erzherzog-Johann-Klause_isd_829350','(?i)geschlossen'),
('https://www.skijuwel.com/en/info-service/ski-juwel-a-z/Jausenstation-Erzherzog-Johann-Klause_isd_37435','(?i)closed'),
('https://www.achensee.com/en/map-detail/jausenstation-erzherzog-johann-klause-122258381/','(?i)closed'),
('https://www.fischbachau.de/wallfahrtskapelle-birkenstein-trachtenwallfahrt','1786|Weihe|geweiht'),
('https://iconographic.warburg.sas.ac.uk/object-wpc-wid-ebbo','1786|onsecrat|Welden'),
('https://de.wikipedia.org/wiki/Wallfahrtskapelle_Mari%C3%A4_Himmelfahrt_(Birkenstein)','1786'),
('https://de.wikipedia.org/wiki/Birkenstein_(Fischbachau)','1786|Welden'),
('https://de.wikipedia.org/wiki/Mari%C3%A4_Himmelfahrt_(Birkenstein)','1786|Welden'),
('https://www.geschichte-bayerns.de/files/repo/kblg/hab-ai/kblg.hab.ai.17/HAB-AI-17_Andrelang_1967.pdf','Tattenbach'),
('https://www.alpenverein-muenchen-oberland.de/mitgliederservice/alpine-beratung-dav/tourentipps/bayerische-voralpen-mitte/taubenstein_bikehike','Taubensteinbahn'),
('https://www.ig-klettern.org/','Taubenstein'),('https://www.ig-klettern-muenchen.de/','Taubenstein')]
for u,p in L:
    c,t,z=g(u); print('LIVE ##',c,z[:120],len(t))
    if c==200:
        for m in list(re.finditer(p,t))[:4]: print('LIVE   ',t[max(0,m.start()-130):m.end()+200])
