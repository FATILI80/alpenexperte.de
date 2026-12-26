#!/usr/bin/env python3
"""Baut content/vorschau/heute.html: neue Startseite "Heute am Spitzingsee" als Vorschau (nicht verlinkt, noindex, nicht in Suche und Sitemap).
Umstellung erst nach der Skisaison und nur mit Fatihs OK. Bilder: images/neu/, Zeichen: images/zeichen/, Skript: js/start-heute.js."""
import json
F = 'content/vorschau/heute.html'
H = json.load(open('routing/panorama_firstalm.json'))['horizont']
def grat(a0, a1, farbe, h, css=''):
    n = 260; p = [(i / n * 1000, max(H[(int((a0 + (a1 - a0) * i / n) * 10) + k) % 3600] for k in (-1, 0, 1))) for i in range(n + 1)]
    lo, hi = min(w for _, w in p), max(w for _, w in p)
    return (f'<svg aria-hidden="true" viewBox="0 0 1000 100" preserveAspectRatio="none" style="display:block;width:100%;height:{h}px;{css}"><path d="M0 101' + ''.join(f'L{x:.0f} {96 - (w - lo) / (hi - lo) * 90:.1f}' for x, w in p) + f'L1000 101z" fill="{farbe}"/></svg>')
Z = lambda k, s: f'<img src="/images/zeichen/{k}.svg" alt="" width="{s}" height="{s}">'
LAGE = [('warnung', 'lawine', '/wetter-webcams.html#jetzt', 'Warnungen', 'Wird geladen …', True), ('wetter', 'wetter', '/wetter-webcams.html', 'Wetter an der Alm', 'Wird geladen …', False), ('inversion', 'inversion', '/content/klima/index.html', 'Inversion', '', True),
        ('lawine', 'lawine', '/content/werkzeuge/index.html#wz-lawine', 'Lawinenbericht', 'Wird geladen …', False), ('rodeln', 'rodeln', '/content/winter/firstalm-rodelbahn.html', 'Rodelbahn', 'Wird geladen …', True), ('bus', 'bus', '/content/heimweg/index.html', 'Heimweg', 'Bus und Taxi ab Spitzingsattel', False)]
lage = ''.join(f'<a id="l-{k}" href="{u}"{" hidden" if v else ""}>{Z(i, 42)}<span><b>{a}</b><small>{b}</small></span></a>' for k, i, u, a, b, v in LAGE)
def bild(u, src, alt, a, b, pos='50% 50%', eager=False):
    return f'<a href="{u}"><img src="{src}" alt="{alt}" loading="{"eager" if eager else "lazy"}" style="object-position:{pos}"><span><b>{a}</b><small>{b}</small></span></a>'
hoch = (bild('/content/panorama/index.html#blick', '/images/neu/sonnwend.webp', 'Blick von der Alm zum Hinteren Sonnwendjoch', 'Welcher Berg ist das?', 'Handy auf den Gipfel halten', '42% 30%', True)
        + bild('/content/sternenhimmel/index.html#ausblick', '/images/sternenhimmel-eigen-2026-12-13-2.webp', 'Orion über der Oberen Firstalm', 'Welcher Stern ist das?', 'Handy zum Himmel halten', '50% 12%', True))
raus = (bild('/content/wandern/index.html', '/images/neu/see.webp', '', 'Wandern', '36 Touren') + bild('/gravel.html', '/images/neu/bank.webp', '', 'Gravel', '71 Touren', '45% 50%')
        + bild('/content/winter/index.html', '/images/neu/rodel.webp', '', 'Winter', 'Rodeln, Ski, Loipen') + bild('/content/sternenhimmel/index.html', '/images/neu/sterne.webp', '', 'Sterne', 'Der Himmel heute'))
gut = ''.join(f'<a href="{u}">{Z(i, 32)}{t}</a>' for i, t, u in [('huette', 'Hütten', '/huetten.html'), ('einkehr', 'Einkehren', '/restaurants.html'), ('tiere', 'Tiere', '/content/fauna/index.html'), ('familie', 'Mit Kindern', '/content/familie/index.html'), ('bett', 'Übernachten', '/content/uebernachten/index.html'), ('rucksack', 'Ausrüstung', '/content/ausruestung/index.html'), ('anreise', 'Anreise', '/anreise.html'), ('lawine', 'Sicherheit', '/content/sicherheit/index.html')])
MENUE = [('Unterwegs', [('Wandern', '/content/wandern/index.html'), ('Gravel', '/gravel.html'), ('Mountainbike', '/content/mtb/index.html'), ('Klettern', '/content/klettern/index.html'), ('Nordic Walking', '/content/nordic-walking/index.html'), ('Was machen wir heute?', '/content/heute/index.html')]),
         ('Winter', [('Winter-Guide', '/content/winter/index.html'), ('Rodeln', '/content/winter/rodeln-familie.html'), ('Skitouren', '/content/winter/skitouren/index.html'), ('Schneeschuh', '/content/winter/schneeschuh/index.html'), ('Langlauf', '/content/winter/langlauf/index.html'), ('Skigebiete', '/content/skigebiete/index.html'), ('Schneekarte', '/content/winter/schneekarte.html')]),
         ('Himmel und Wetter', [('Wetter und Webcams', '/wetter-webcams.html'), ('Sternenhimmel', '/content/sternenhimmel/index.html'), ('Satellit live', '/content/satellit/index.html'), ('Klima', '/content/klima/index.html'), ('Daten', '/content/daten/index.html'), ('Werkzeuge', '/content/werkzeuge/index.html')]),
         ('Natur und Kultur', [('Tiere', '/content/fauna/index.html'), ('Pflanzen', '/content/botanik/index.html'), ('Wald und Gestein', '/content/natur/index.html'), ('Seen und Baden', '/content/limnologie/index.html'), ('Geschichte', '/content/kultur_geschichte/index.html'), ('Almkultur', '/content/almkultur/index.html'), ('Almwirtschaft', '/content/almwirtschaft/index.html'), ('Region', '/content/regional/index.html')]),
         ('Vor Ort', [('Obere Firstalm', '/content/obere-firstalm/index.html'), ('Hütten', '/huetten.html'), ('Restaurants', '/restaurants.html'), ('Übernachten', '/content/uebernachten/index.html'), ('Anreise und Parken', '/anreise.html'), ('Heimweg', '/content/heimweg/index.html'), ('Mit Kindern', '/content/familie/index.html'), ('Schlechtwetter', '/content/schlechtwetter/index.html'), ('Freizeit', '/content/freizeit/index.html')]),
         ('Praktisch', [('Fragen und Antworten', '/content/faq/index.html'), ('Ausrüstung', '/content/ausruestung/index.html'), ('Packlisten', '/packlisten.html'), ('Sicherheit', '/content/sicherheit/index.html'), ('Postkarte', '/content/postkarte/index.html'), ('Neu auf der Seite', '/neuigkeiten.html'), ('Angebote', '/shopping.html'), ('English', '/content/en/index.html')])]
menue = ''.join(f'<h2>{t}</h2><div>' + ''.join(f'<a href="{u}">{n}</a>' for n, u in L) + '</div>' for t, L in MENUE)
CSS = '''@font-face{font-family:'Schibsted Grotesk';src:url(/fonts/schibsted-grotesk-latin-wght-normal.woff2) format('woff2');font-weight:400 900;font-display:swap}
*{box-sizing:border-box}[hidden]{display:none!important}body{margin:0;background:#e7ece5;color:#17352a;font:18px/1.45 'Schibsted Grotesk',system-ui,sans-serif}a{color:inherit}a:focus-visible,button:focus-visible{outline:3px solid #b8741a;outline-offset:3px}
.innen{max-width:980px;margin:0 auto;padding:0 20px}.kopf{position:relative;height:400px;overflow:hidden;background:#22302b;color:#fff}.kopf>picture img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 30%}
.kopf .dunkel{position:absolute;inset:0;background:linear-gradient(to bottom,rgba(16,28,24,.5),rgba(16,28,24,.05) 30%,rgba(16,28,24,.72) 74%)}.kopf .innen{position:relative;height:100%;padding-top:16px;padding-bottom:80px;display:flex;flex-direction:column;justify-content:space-between}
.kopf header{display:flex;justify-content:space-between;align-items:center}.kopf header a{font-weight:700;font-size:20px;text-decoration:none}button{font:600 17px 'Schibsted Grotesk',system-ui,sans-serif;min-height:44px;padding:0 16px;background:#17352a;color:#fff;border:0;border-radius:6px;cursor:pointer}
h1{margin:0;font-weight:700;font-size:clamp(38px,7vw,60px);line-height:1.04;letter-spacing:-.03em}.kopf p{margin:8px 0 0}main h2{margin:36px 0 14px;font-weight:700;font-size:27px;line-height:1.2;letter-spacing:-.02em}
.bilder{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.bilder a{position:relative;display:block;height:190px;overflow:hidden;border-radius:6px;background:#17352a;color:#fff;text-decoration:none}.bilder img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.bilder span{position:absolute;left:0;right:0;bottom:0;padding:44px 14px 12px;background:linear-gradient(to bottom,rgba(16,32,26,0),rgba(16,32,26,.82) 52%)}.hoch a{height:240px}.bilder b{display:block;font-size:21px;line-height:1.15}.bilder small{display:block;margin-top:3px;font-size:16px;line-height:1.3}
.lage{margin-top:14px}.lage a{display:flex;align-items:center;gap:16px;padding:15px 0;border-bottom:1px solid #b9c6b8;text-decoration:none}.lage img,.gut img{flex:none}.lage b{display:block;font-size:21px;line-height:1.2}.lage small{display:block;margin-top:3px;color:#46584c;font-size:17px;line-height:1.35}#l-warnung b{color:#8a2f10}
.gut{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:16px}.gut a{display:flex;align-items:center;gap:12px;min-height:58px;font-weight:600;text-decoration:none}
@media(min-width:760px){.kopf{height:520px}.raus,.gut{grid-template-columns:repeat(4,minmax(0,1fr))}.hoch a{height:270px}.lage{display:grid;grid-template-columns:1fr 1fr;column-gap:36px}}
footer{background:#17352a;color:#c3d0c4;font-size:16px}footer .innen{padding-top:8px;padding-bottom:40px}footer p{margin:0 0 12px;color:#fff;font-size:18px}footer nav{display:flex;flex-wrap:wrap;gap:4px 18px}footer nav a{padding:8px 0}
dialog{width:100%;max-width:none;height:100%;max-height:none;margin:0;padding:0;border:0;background:#17352a;color:#fff}dialog::backdrop{background:rgba(16,28,24,.6)}dialog .innen{padding-top:16px;padding-bottom:40px}dialog .oben{display:flex;justify-content:space-between;align-items:center;font-size:20px;font-weight:700}dialog button{background:#e7ece5;color:#17352a}
dialog h2{margin:24px 0 4px;font-size:17px;color:#e0b27a}dialog .innen>div:not(.oben){display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));column-gap:16px}dialog .innen>div:not(.oben) a,dialog .suche{display:flex;align-items:center;min-height:44px;text-decoration:none;font-size:18px}dialog .suche{margin-top:16px;padding:0 14px;border:1px solid #8fa58a;border-radius:6px}'''
html = f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Heute am Spitzingsee | alpenexperte.de</title><meta name="description" content="Vorschau der neuen Startseite: Lage, Touren und Wissen rund um den Spitzingsee."><meta name="robots" content="noindex, nofollow"><meta name="theme-color" content="#17352a">
<style>{CSS}</style></head><body>
<div class="kopf"><picture><source media="(min-width:760px)" srcset="/images/neu/wald-nebel-2026-12-26.webp"><img src="/images/neu/wald-nebel-2026-12-26-800.webp" alt="Bergwald an der Oberen Firstalm, dahinter Nebel im Tal" fetchpriority="high"></picture><div class="dunkel"></div>
<div class="innen"><header><a href="/content/vorschau/heute.html">alpenexperte.de</a><button type="button" id="menue-auf" aria-haspopup="dialog">Menü</button></header><div><h1>Heute am Spitzingsee</h1><p id="jetzt">&nbsp;</p></div></div>{grat(95, 215, '#e7ece5', 56, 'position:absolute;left:0;bottom:-1px')}</div>
<main class="innen"><nav class="bilder hoch" aria-label="Handy hochhalten">{hoch}</nav>
<section class="lage" aria-label="Lage heute">{lage}</section>
<h2>Raus gehen</h2><nav class="bilder raus" aria-label="Touren">{raus}</nav>
<h2>Gut zu wissen</h2><nav class="gut" aria-label="Weitere Themen">{gut}</nav></main>
<div style="padding-top:26px">{grat(215, 335, '#17352a', 70)}</div>
<footer><div class="innen"><p>Der Extra-Service für draußen. Aus erster Hand von der Oberen Firstalm, 1.375 m.</p><nav aria-label="Rechtliches"><a href="/about.html">Über diese Seite</a><a href="/kontakt.html">Fehler melden</a><a href="/bildnachweis.html">Fotos</a><a href="/content/methodik/index.html">Woher die Daten kommen</a><a href="/impressum.html">Impressum</a><a href="/datenschutz.html">Datenschutz</a><a href="/" id="alte-ansicht">Zurück zur jetzigen Ansicht</a></nav></div></footer>
<dialog id="menue" aria-label="Menü"><div class="innen"><div class="oben"><span>Menü</span><button type="button" id="menue-zu">Schließen</button></div><a class="suche" href="/suche.html">Suchen</a>{menue}</div></dialog>
<script src="/js/blick.js?v=20261226b" defer></script><script src="/js/start-heute.js?v=20261226b" defer></script></body></html>
'''
V = '20261226a'
js = open('routing/neu_vorlage.js', encoding='utf-8').read().replace('__V__', V).replace('__MENUE__', menue.replace("'", "\\'")).replace('__GRAT__', grat(215, 335, '#17352a', 70))
open('js/neu.js', 'w', encoding='utf-8').write(js)
open(F, 'w', encoding='utf-8').write(html); print('ok', F, len(html))
