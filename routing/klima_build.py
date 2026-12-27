#!/usr/bin/env python3
"""Baut content/klima/index.html: alle Langzeit-Messreihen (vorher auf wetter-webcams.html). Kopf/Fuß von restaurants.html."""
import re, html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import langzeit_daten, langzeit_dwd, langzeit_ae
SRC, F = 'restaurants.html', 'content/klima/index.html'
CARD = '<div style="background:#fff;border:1px solid #cbd5e1;border-radius:12px;padding:14px 16px;margin:14px 0;">'
KARTEN = langzeit_daten.HTML.replace(CARD + '<h3 id="langzeit-schliersee"', langzeit_dwd.HTML + langzeit_ae.E + CARD + '<h3 id="langzeit-schliersee"', 1) \
                            .replace(CARD + '<h3 id="langzeit-nebelmeer"', langzeit_ae.D + CARD + '<h3 id="langzeit-nebelmeer"', 1)
assert KARTEN.count('<h3 id="langzeit-') == 7, KARTEN.count('<h3 id="langzeit-')
TOC = [(m.group(1), re.sub(r'<[^>]+>', '', m.group(2))) for m in re.finditer(r'<h3 id="(langzeit-[a-z-]+)"[^>]*>(.*?)</h3>', KARTEN)]
b = ['<main id="main"><article class="container" style="max-width:1100px;margin:0 auto;padding:24px 16px 48px;">',
     '<nav aria-label="Breadcrumb" style="font-size:.9rem;margin-bottom:12px;"><a href="/">Home</a> › <a href="/wetter-webcams.html">Wetter &amp; Webcams</a> › <span aria-current="page">Klima am Spitzing</span></nav>',
     '<header style="margin-bottom:14px;"><h1 style="color:#14532d;margin:0 0 8px;">📊 Klima am Spitzing – gemessen über die Jahre</h1>'
     '<p style="font-size:1.08rem;color:#1f2933;margin:0;">Echte Messreihen statt Modelle: Schnee seit 1961, Niederschlag seit 1951, der Schliersee, der Wendelstein-Gipfel und das Nebelmeer. Zu jeder Grafik steht, woher die Daten kommen und wo ihre Grenzen liegen.</p></header>',
     '<nav aria-label="Inhalt" style="background:#e8f5e9;border:1px solid #2e7d32;border-radius:10px;padding:10px 14px;margin:12px 0 16px;"><ul style="margin:0;padding-left:18px;line-height:1.8;">'
     + ''.join(f'<li><a href="#{i}">{html.escape(t, quote=False)}</a></li>' for i, t in TOC) + '</ul></nav>',
     '<a href="/content/klima/region.html" style="display:block;background:#fff;border:2px solid #14532d;border-radius:12px;padding:14px 16px;margin:0 0 18px;text-decoration:none;color:#1f2933;"><strong style="color:#14532d;font-size:1.05rem;">Neu: Was sich am Spitzingsee verändert hat →</strong><br><span style="font-size:.95rem;">Elf Auswertungen für die Region: Regen statt Schnee, Frostgrenze, Blühtermine, Bäche, Starkregen, Lawinen und Satelliten. Mit Daten zum Herunterladen.</span></a>',
     KARTEN,
     '<a href="/content/werkzeuge/index.html#wz-prognose" style="display:block;background:#fff;border:2px solid #14532d;border-radius:12px;padding:14px 16px;margin:18px 0;text-decoration:none;color:#1f2933;"><strong style="color:#14532d;font-size:1.05rem;">📒 Die laufende Mitschrift →</strong><br><span style="font-size:.92rem;">Seit Dezember 2026 wird jede Stunde aufgezeichnet, was die Wettermodelle vorhersagen und was gemessen wird: Schnee, Temperatur, Niederschlag an der Alm, Inversion und Lawinenstufen. So sieht man, wie gut die Prognose für die Alm wirklich ist.</span></a>',
     '<p style="margin-top:22px;">Das Wetter von heute – gemessen und vorhergesagt – steht auf <a href="/wetter-webcams.html">Wetter &amp; Webcams</a>. Wie gemessen und gerechnet wird und wo du die Daten laden kannst: <a href="/content/methodik/index.html">Methodenseite</a>. Alle Quellen im Überblick: <a href="/content/daten/index.html">Daten-Kompendium</a>.</p>',
     '</article></main>']
s = open(SRC, encoding='utf-8').read()
a = s.find('<main'); z = s.find('</main>') + 7
head, tail = s[:a], s[z:]
DESC = 'Klima am Spitzingsee aus echten Messreihen: Schnee seit 1961, Niederschlag seit 1951, Schliersee-Temperatur, Wendelstein-Gipfel und Nebelmeer – mit Quellen.'
head = re.sub(r'<title>.*?</title>', '<title>Klima am Spitzing – Schnee, Niederschlag &amp; Temperatur gemessen | alpenexperte.de</title>', head, count=1, flags=re.S)
for prop in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
    head = re.sub(r'(<meta ' + prop + r'\s+content=")[^"]*(")', lambda m: m.group(1) + html.escape(DESC) + m.group(2), head)
for p in (r'(<link rel="canonical" href=")[^"]*(")', r'(<meta property="og:url" content=")[^"]*(")'):
    head = re.sub(p, r'\1https://alpenexperte.de/content/klima/index.html\2', head)
head = re.sub(r'<script type="application/ld\+json">.*?</script>', '', head, flags=re.S)
# Vorlage liegt im Wurzelverzeichnis: relative Pfade auf absolute umstellen
fix = lambda t: re.sub(r'((?:href|src)=")(?![a-z]+:|/|#|data:)', r'\1/', t)
head, tail = fix(head), fix(tail)
os.makedirs('content/klima', exist_ok=True)
open(F, 'w', encoding='utf-8').write(head + '\n'.join(b) + tail)
print('ok', F, len(TOC), 'Karten')
