from playwright.sync_api import sync_playwright as P
B='https://alpenexperte.de'
def t(n,ok): print('LIVE','OK    ' if ok else 'FEHLER',n)
with P() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':360,'height':800}); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:120]))
    for u in ['/','/huetten.html','/datenschutz.html','/content/winter/index.html','/packlisten.html']: g.goto(B+u); g.wait_for_timeout(1500)
    t('nichts gespeichert '+str(g.evaluate('Object.keys(localStorage)')),not g.evaluate('localStorage.length') and not c.cookies())
    x=g.locator('main input[type=checkbox]').first; x.check(); g.wait_for_timeout(300); g.reload(); g.wait_for_timeout(1500); t('Packliste merkt sich Haken',g.locator('main input[type=checkbox]').first.is_checked())
    g.goto(B+'/datenschutz.html'); m=g.inner_text('main'); t('Datenschutz neu','setzt selbst keine Cookies' in m and 'Schibsted' in m and 'Weltkugel' in m)
    g.goto(B+'/content/uebernachten/index.html'); g.wait_for_timeout(1500); H=[]; g.on('request',lambda r:H.append(r.url) if 'booking' in r.url or 'cj' in r.url.split('/')[2] else None); k=g.locator('button:has-text("Booking")').first; t('Booking erst nach Klick',not H); k.scroll_into_view_if_needed(); k.click(); g.wait_for_timeout(5000); t(f'Booking lädt nach Klick ({len(H)})',len(H)>0)
    g.goto(B+'/content/gravel/touren/f01.html'); g.wait_for_timeout(3000); t('Tourenkarte',g.locator('.leaflet-tile-loaded').count()>2); t('GPX',c.request.get(B+g.locator('a[href$=".gpx"]').first.get_attribute('href')).status==200); k=g.locator('button:has-text("3D-Ansicht laden")'); t('3D-Knopf',k.count()>0)
    g.goto(B+'/content/heute/index.html'); g.wait_for_timeout(800)
    k=g.locator('button:has-text("Vorschläge")').first; k.click(); g.wait_for_timeout(4000); t('Tourenfinder-Vorschläge',g.evaluate("[...document.querySelectorAll('main a')].filter(a=>a.offsetParent&&/touren|gravel|wandern|winter|rodel|huetten/.test(a.href)).length")>2)
    g.goto(B+'/content/heimweg/index.html'); t('Taxi antippen',g.locator('a[href^="tel:"]').count()>1)
    g.goto(B+'/kontakt.html'); t('Mail-Link',g.locator('main a[href^="mailto:"]').count()>0)
    g.goto(B+'/gibtesnicht.html'); g.wait_for_timeout(800); print('LIVE 404-Seite:',g.title(),'|',g.inner_text('body')[:120].replace('\n',' '))
    print('LIVE Fehler',er); b.close()
