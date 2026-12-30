import requests,re,html,io,subprocess
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}
def g(u):
    try:
        r=requests.get(u,headers=H,timeout=40)
        if 'pdf' in r.headers.get('content-type','') or u.endswith('.pdf'):
            open('/tmp/x.pdf','wb').write(r.content); from pypdf import PdfReader
            t=' '.join((p.extract_text() or '') for p in PdfReader('/tmp/x.pdf').pages)
        else: t=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?s)<(script|style).*?</\1>','',r.text)))
        return r.status_code,re.sub(r'\s+',' ',t)
    except Exception as e: return 0,repr(e)[:100]
L=[('https://geodaten.bayern.de/denkmal_static_data/externe_denkmalliste/pdf/denkmalliste_merge_182131.pdf','Bernhard|Forsthaus Valepp|Stand '),
('https://geodaten.bayern.de/denkmal_static_data/externe_denkmalliste/pdf/denkmalliste_merge_187177.pdf','Maxlrain'),
('https://www.alpbachtal.at/en/info-and-service-a-z/Jausenstation-Erzherzog-Johann-Klause_isd_37435','closed'),
('https://www.achensee.com/de/map-detail/jausenstation-erzherzog-johann-klause-122258381/','geschlossen'),
('https://www.alpenverein-muenchen-oberland.de/uploads/images/0OTA1iylzCyTbY4m0JIljw/dav_18_biketouren_online.pdf','Freudenreichs'),
('https://www.alpenverein-muenchen-oberland.de/mitgliederservice/alpine-beratung-dav/tourentipps/bayerische-voralpen-mitte/ross-und-buchstein_bergwanderung','Bayerwald|Tegernseer H|speck|Drahtseil|bewirt'),
('https://www.alpenverein-muenchen-oberland.de/uploads/images/ciG00F5aO3RT4lDLJhj4Rg/suedwestschmankerl_buchstein_bv.pdf','Schwierig|Zustieg'),
('https://www.alpenverein-muenchen-oberland.de/uploads/images/8jnQDY6VTlN95NrD5BU03Q/sonnbergalm.pdf','Klettern'),
('https://www.erzbistum-muenchen.de/cms-media/media-11943820.pdf','1786'),
('https://www.alpenbahnen-spitzingsee.de/de/taubensteinbahn.html','Winter|Oktober|Mai'),
('https://www.alpenbahnen-spitzingsee.de/de/preise-betriebszeiten.html','Taubenstein|Park'),
('https://www.alpenbahnen-spitzingsee.de/de/parken.html','Park'),
('https://www.br.de/nachrichten/bayern/neubeginn-mit-manuel-neuer-forsthaus-valepp-geoeffnet,ULWm31O','Valepp'),
('https://www.schloss-maxlrain.de/','Geschichte|Schloss'),
('https://www.maxlrain.de/','Geschichte|Schloss'),
('https://servus-schliersee.de/en/info-en/parking-at-spitzingsee/','Kurvenlift'),
('https://www.tegernsee-schliersee.de/josefsthaler-wasserfaelle','Wasserf'),
('https://www.schliersee.de/josefsthaler-wasserfaelle','Wasserf'),
('https://www.tegernseer-huette.de/','Mai|November|Aufstieg|Bayerwald'),
('https://www.firstalm.de/','beleucht|22|Rodel'),('https://www.mondscheinrodeln.de/','beleucht|Uhr'),
('https://www.alpenverein-muenchen-oberland.de/taubensteinhaus','Taubensteinbahn')]
for u,p in L:
    c,t=g(u); print('LIVE ##',c,u[:110])
    if c!=200: print('LIVE   ',t[:80]); continue
    n=0
    for m in re.finditer(p,t):
        if n>=5: break
        print('LIVE   ',t[max(0,m.start()-90):m.end()+170]); n+=1
