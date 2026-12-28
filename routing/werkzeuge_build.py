#!/usr/bin/env python3
"""Werkzeugkasten: Rechner und Live-Daten rund um die Obere Firstalm. Jedes Werkzeug lädt sein Skript erst nach Klick (js/wz/*.js).
Baut content/werkzeuge/index.html."""
import sys
sys.path.insert(0, 'routing')
from kern import seite, H2, P

V = '20261226w'
GRUPPEN = [
    ('winter', '❄️ Winter am Spitzing', [
        ('lawine', '🏔️ Lawinenlage heute', 'Gefahrenstufe und Lawinenprobleme für die Region – direkt vom Lawinenwarndienst Bayern, verständlich aufbereitet.', 'Lagebericht laden'),
        ('regenschnee', '🌨️ Regen oder Schnee an der Alm?', 'Schneefallgrenze der nächsten 48 Stunden – abgeglichen mit der gemessenen Temperatur an der Brecherspitz.', 'Prüfen'),
        ('mond', '🌕 Mondschein-Planer fürs Rodeln', 'An welchen Abenden steht der Mond wirklich über den Bergen der Oberen Firstalm? Gerechnet mit dem echten Horizont der Alm.', 'Abende berechnen')]),
    ('wetter', '🌦️ Wetter & Messung', [
        ('niederschlag', '🌧️ Fällt gerade was an der Alm?', 'Gemessener Niederschlag der Wetterdienst-Station direkt an der Oberen Firstalm – alle 10 Minuten.', 'Messwerte laden'),
        ('prognose', '📊 Wie gut war die Prognose?', 'Stündliche Mitschrift: Wettermodell gegen Messung am Spitzingsee – ehrlich, mit allen Abweichungen.', 'Auswertung zeigen'),
        ('hoehenmesser', '🧭 Höhenmesser einstellen', 'Aktueller Luftdruck vom Deutschen Wetterdienst – und warum dein Höhenmesser bei Wetterumschwung danebenliegt.', 'Luftdruck laden'),
        ('fernsicht', '🔭 Fernsicht heute', 'Gemessene Sichtweite – und welche Gipfel aus dem Panorama damit in Reichweite liegen.', 'Sicht laden')]),
    ('unterwegs', '🥾 Unterwegs', [
        ('gewitter', '⚡ Wie weit ist das Gewitter?', 'Sekunden zwischen Blitz und Donner zählen – Entfernung und was jetzt zu tun ist.', 'Öffnen'),
        ('uv', '😎 Sonnenbrand-Gefahr', 'UV-Index der nächsten Tage an der Alm, eingeordnet nach den Stufen der Weltgesundheitsorganisation.', 'UV-Index laden'),
        ('proviant', '🥤 Trinken & Essen für die Tour', 'Wie viel Flüssigkeit und Energie eine Tour braucht – nach Gewicht, Gehzeit und Temperatur.', 'Öffnen'),
        ('kompass', '🧲 Kompass-Abweichung', 'Wie weit die Kompassnadel am Spitzing von geografisch Nord abweicht – nach dem aktuellen Weltmagnetfeld-Modell.', 'Öffnen'),
        ('gpx', '📈 Eigene GPX vergleichen', 'Deine Aufzeichnung neben eine Tour von hier legen: Länge, Höhenmeter, Profil. Die Datei bleibt auf deinem Gerät.', 'Öffnen')]),
    ('see-himmel', '🌊 See & Himmel', [
        ('seetemp', '🏊 Wassertemperatur Schliersee', 'Gemessene Wassertemperatur des Schliersees, alle 15 Minuten aktualisiert.', 'Temperatur laden'),
        ('iss', '🛰️ ISS über der Alm', 'Wann die Internationale Raumstation in den nächsten Tagen sichtbar über die Obere Firstalm zieht.', 'Überflüge berechnen'),
        ('satelliten', '✨ Helle Satelliten und Starlink-Ketten', 'Welche Satelliten heute Nacht über die Alm ziehen, und ob in den nächsten drei Nächten eine frische Starlink-Kette zu sehen ist.', 'Heute Nacht berechnen')]),
]
CSS = ('<style>.wz-g{display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:14px}.wz-g>div{min-width:0}'
       '.wz-k{background:#fff;border:1px solid #cbd5e1;border-radius:14px;padding:16px;box-shadow:0 2px 8px rgba(15,23,42,.06)}'
       '.wz-k h3{margin:0 0 6px;color:#14532d;font-size:1.1rem}.wz-k>p{margin:0 0 10px;color:#334155;font-size:.94rem}'
       '.wz-k button.wz-b{border:0;background:#14532d;color:#fff;border-radius:10px;padding:10px 16px;font:700 .95rem system-ui,sans-serif;min-height:44px;cursor:pointer}'
       '.wz-o:empty{display:none}.wz-o{margin-top:4px}.wz-k input[type=range]{accent-color:#14532d}</style>')
def karte(id_, titel, text, knopf):
    return (f'<div class="wz-k" id="wz-{id_}"><h3>{titel}</h3><p>{text}</p>'
            f'<button type="button" class="wz-b" data-wz="{id_}">▶ {knopf}</button><div class="wz-o" aria-live="polite"></div></div>')
JS = ('<script src="/js/wz/_basis.js?v=' + V + '"></script><script>document.querySelectorAll(".wz-b").forEach(function(b){b.addEventListener("click",function(){'
      'var n=b.getAttribute("data-wz"),o=b.parentNode.querySelector(".wz-o");b.disabled=true;b.textContent="lädt …";'
      'WZ.skript("/js/wz/"+n+".js?v=' + V + '").then(function(){b.style.display="none";WZ[n](o);}).catch(function(){b.disabled=false;b.textContent="Nochmal versuchen";});});});'
      'if(location.hash){var k=document.querySelector(location.hash+" .wz-b");if(k)k.click();}</script>')
body = CSS + P('Rechner und Live-Daten rund um die Obere Firstalm. Messwerte haben Vorrang vor Modellen – und unter jedem Werkzeug steht, woher die Zahlen kommen und wie gerechnet wird. '
               'Jedes Werkzeug lädt erst, wenn du es öffnest.')
for gid, gname, tools in GRUPPEN:
    body += H2(gid, gname) + '<div class="wz-g">' + ''.join(karte(*t) for t in tools) + '</div>'
import html as _h, werkzeug_liste as WL
_gr = []
def QRK(a, n):  # kleiner QR-Code neben dem Eintrag, antippen macht ihn groß
    n = _h.escape(n); return f'<button type="button" class="wl-q" data-a="{a}" data-n="{n}" aria-label="QR-Code groß zeigen: {n}"><img src="/images/qr/{a.split("/")[-1]}.svg" alt="" width="64" height="64" loading="lazy"></button>'
QRX = '''<style>.wl-g li,.wl-oben{display:flex;align-items:center;gap:10px}.wl-g li{padding-right:8px}.wl-g li a{flex:1 1 0;min-width:0;text-decoration:none!important}html .wl-g li a strong{display:block;font-size:1.05rem!important;line-height:1.25}html .wl-g li a span{font-size:.92rem!important;line-height:1.35}html .wl-q{flex:none;padding:0!important;border:1px solid #b9c6b8!important;border-radius:4px;background:#fff!important;width:66px;height:66px;min-height:0;cursor:pointer;overflow:hidden}.wl-q img{display:block;width:64px;height:64px}
#wl-gross{margin:auto;border:0;border-radius:10px;padding:18px;background:#fff;color:#17352a;width:min(92vw,420px);box-sizing:border-box;text-align:center}#wl-gross::backdrop{background:rgba(16,28,24,.8)}#wl-gross img{display:block;width:100%;max-width:min(100%,58vh);margin:8px auto;height:auto}#wl-gross b{display:block;font-size:1.15rem;line-height:1.25}#wl-gross small{display:block;overflow-wrap:anywhere;font-size:14px!important;margin:0 0 12px}#wl-gross button{width:100%;min-height:48px;background:#17352a!important;color:#fff!important;border:0;border-radius:6px;font-weight:700;font-size:1rem;cursor:pointer}</style>'''
QRD = '''<dialog id="wl-gross" data-farbe="aus" aria-labelledby="wl-gn"><b id="wl-gn"></b><img id="wl-gi" alt=""><small id="wl-ga"></small><button type="button" id="wl-gz">Schließen</button></dialog><script>(function(){var d=document.getElementById("wl-gross"),z=function(i){return document.getElementById(i)};document.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest(".wl-q");if(b){var a=b.getAttribute("data-a"),n=b.getAttribute("data-n");z("wl-gn").textContent=n;z("wl-gi").src=b.querySelector("img").src;z("wl-gi").alt="QR-Code: "+n;z("wl-ga").textContent="alpenexperte.de/"+a;d.showModal()}else if(e.target===d||e.target.id==="wl-gz")d.close()})})()</script>'''
for g, n, t, u in WL.LISTE:
    if not _gr or _gr[-1][0] != g: _gr.append((g, []))
    _gr[-1][1].append((n, t, u))
VERZ = ('<style>.wl-g h3{color:#14532d;margin:16px 0 4px;font-size:1.05rem}.wl-g ul{list-style:none;margin:0;padding:0;border-top:1px solid #e2e8f0}'
        '.wl-g li{border-bottom:1px solid #e2e8f0}.wl-g a{display:block;padding:9px 4px;text-decoration:none;color:#1f2933;min-height:44px;box-sizing:border-box}'
        '.wl-g a strong{color:#14532d}.wl-g a span{color:#475569;font-size:.92rem}.wl-g a:hover{background:#f0fdf4}</style>'
        '<label for="wl-such" style="display:block;font-weight:700;color:#14532d;margin:6px 0 4px;">Werkzeug suchen</label>'
        '<input id="wl-such" type="search" placeholder="z. B. Lawine, Rodeln, Sterne, Gehzeit" autocomplete="off" '
        'style="width:100%;box-sizing:border-box;padding:11px 12px;border:1px solid #94a3b8;border-radius:10px;font-size:1rem;min-height:44px;">'
        '<p id="wl-leer" style="display:none;color:#475569;margin:10px 0;">Nichts gefunden – versuch ein anderes Wort.</p>'
        '<div class="wl-g">' + ''.join('<div class="wl-gr"><h3>' + _h.escape(g, quote=False) + '</h3><ul>' + ''.join(
            f'<li class="wl-i"><a href="{u}"><strong>{_h.escape(n, quote=False)}</strong> <span>{_h.escape(t, quote=False)}</span></a>{QRK("q/" + WL.kurz(n), WL.ohne(n))}</li>' for n, t, u in it) + '</ul></div>' for g, it in _gr) + '</div>'
        '<script>(function(){var f=document.getElementById("wl-such"),l=document.getElementById("wl-leer");if(!f)return;'
        'f.addEventListener("input",function(){var q=f.value.toLowerCase().trim(),n=0;'
        'document.querySelectorAll(".wl-gr").forEach(function(g){var k=0;g.querySelectorAll(".wl-i").forEach(function(i){var ok=!q||i.textContent.toLowerCase().indexOf(q)>=0;i.style.display=ok?"":"none";if(ok)k++;});g.style.display=k?"":"none";n+=k;});'
        'l.style.display=n?"none":"block";});'
        'window.addEventListener("hashchange",function(){var k=document.querySelector(location.hash+" .wz-b");if(k&&!k.disabled)k.click();});})();</script>')
_i = body.find('</p>') + 4
body = (body[:_i] + H2('alle', '🔎 Alle Werkzeuge der Seite') + P('Alle ' + str(len(WL.LISTE)) + ' Werkzeuge von alpenexperte.de auf einen Blick. Ein Tipp auf den Namen springt direkt hin, ein Tipp auf den QR-Code macht ihn groß, zum Weitergeben oder Abscannen. Weiter unten liegen die Werkzeuge, die direkt hier im Werkzeugkasten laufen.') + QRX + '<div class="wl-oben" style="margin:0 0 12px"><span style="flex:1"><strong>Alle Werkzeuge in einem Code</strong></span>' + QRK('werkzeuge', 'Alle Werkzeuge') + '</div>' + VERZ + QRD + body[_i:]) + JS
seite('content/werkzeuge/index.html', 'Alle Werkzeuge: Lawinenlage, Rodelwetter, Gehzeit, Sternkarte und mehr', '🧰 Alle Werkzeuge',
      'Lawinenlage, Mondschein-Planer, Höhenmesser, Gewitter-Abstand, ISS und mehr – Rechner und Live-Daten rund um die Obere Firstalm.', '',
      [('alle', '🔎 Alle Werkzeuge')] + [(g[0], g[1]) for g in GRUPPEN], body,
      'Werkzeugkasten von alpenexperte.de: Lawinenlage, Regen oder Schnee, Mondschein-Planer, Prognose-Check, Höhenmesser, Fernsicht, Gewitter-Abstand, UV-Index, ISS-Überflüge – rund um die Obere Firstalm.',
      'Werkzeugkasten', 'Mehr: <a href="/content/panorama/index.html">Welcher Berg ist das?</a> · <a href="/wetter-webcams.html">Wetter &amp; Webcams</a>')
