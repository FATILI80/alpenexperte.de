exec(open('/tmp/w/quell.py').read().split('L=[')[0]) if False else None
import requests,re,html,io
from pypdf import PdfReader
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}
def g(u):
    try:
        r=requests.get(u,headers=H,timeout=40)
        if r.content[:4]==b'%PDF': t=' '.join((p.extract_text() or '') for p in PdfReader(io.BytesIO(r.content)).pages)
        else: t=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?s)<(script|style).*?</\1>','',r.text)))
        return r.status_code,re.sub(r'\s+',' ',t),r.url
    except Exception as e: return 0,repr(e)[:100],u
L=[('https://geodaten.bayern.de/denkmal_static_data/externe_denkmalliste/pdf/denkmalliste_merge_182131.pdf','St\\. Bernhard|Spitzingsee|Haindl'),
('https://geodaten.bayern.de/denkmal_static_data/externe_denkmalliste/pdf/denkmalliste_merge_187177.pdf','Maxlrain|Tuntenhausen'),
('https://geodaten.bayern.de/denkmal_static_data/externe_denkmalliste/pdf/denkmalliste_merge_187186.pdf','Maxlrain|Gemeinde Tunt'),
('https://geodaten.bayern.de/denkmal_static_data/externe_denkmalliste/pdf/denkmalliste_merge_187179.pdf','Maxlrain|Gemeinde Tunt'),
('https://geodaten.bayern.de/denkmal_static_data/externe_denkmalliste/pdf/denkmalliste_merge_182119.pdf','Birkenstein|Gemeinde Fisch'),
('https://geodaten.bayern.de/denkmal_static_data/externe_denkmalliste/pdf/denkmalliste_merge_182114.pdf','Birkenstein|Gemeinde Fisch'),
('https://test-www.erzbistum-muenchen.de/cms-media/media-11943820.pdf','1786'),
('https://www.achensee.com/de/map-detail/jausenstation-erzherzog-johann-klause-122258381/','(?i)geschlo|Klause'),
('https://www.tt.com/artikel/15704696/beliebtes-ausflugsgasthaus-in-brandenberg-bleibt-heuer-geschlossen','Pächter|2016'),
('https://www.forsthausvalepp.de/','2024|eröffn|Öffnungs'),('https://forsthausvalepp.de/','2024|eröffn|Öffnungs'),
('https://www.abendzeitung-muenchen.de/bayern/millionen-euro-fuer-die-sanierung-jetzt-faehrt-kein-bus-zu-manuel-neuers-wirtshaus-art-993210','August'),
('https://www.schliersee.de/josefsthaler-wasserfaelle','(?i)wasserf'),
('https://servus-schliersee.de/en/hiking/josefsthaler-waterfalls/','12 meter|45 min'),
('https://www.alpenbahnen-spitzingsee.de/de/','Taubenstein'),
('https://www.skiresort.info/ski-resort/spitzingsee-tegernsee/innovations','Taubenstein'),
('https://www.walleralm.de/','Winter|Uhr|Zufahrt|Gehzeit'),('https://www.lukas-alm.de/','Enterrottach|Moni|Std|Stunde'),
('https://www.milchhaeusl-schliersee.de/','Uhr|Kurweg'),
('https://www.alpenverein-muenchen-oberland.de/mitgliederservice/alpine-beratung-dav/tourentipps/bayerische-voralpen-mitte/ross-und-buchstein_bergwanderung','(?i)abgespeckt|speckig|glatt|II'),
('https://www.thecrag.com/en/climbing/germany/area/667366416','Westpfeiler')]
for u,p in L:
    c,t,z=g(u); print('LIVE ##',c,z[:115],len(t))
    if c!=200: continue
    for m in list(re.finditer(p,t))[:4]: print('LIVE   ',t[max(0,m.start()-110):m.end()+190])
