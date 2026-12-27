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
            f'<li class="wl-i"><a href="{u}"><strong>{_h.escape(n, quote=False)}</strong> <span>– {_h.escape(t, quote=False)}</span></a></li>' for n, t, u in it) + '</ul></div>' for g, it in _gr) + '</div>'
        '<script>(function(){var f=document.getElementById("wl-such"),l=document.getElementById("wl-leer");if(!f)return;'
        'f.addEventListener("input",function(){var q=f.value.toLowerCase().trim(),n=0;'
        'document.querySelectorAll(".wl-gr").forEach(function(g){var k=0;g.querySelectorAll(".wl-i").forEach(function(i){var ok=!q||i.textContent.toLowerCase().indexOf(q)>=0;i.style.display=ok?"":"none";if(ok)k++;});g.style.display=k?"":"none";n+=k;});'
        'l.style.display=n?"none":"block";});'
        'window.addEventListener("hashchange",function(){var k=document.querySelector(location.hash+" .wz-b");if(k&&!k.disabled)k.click();});})();</script>')
_i = body.find('</p>') + 4
body = (body[:_i] + H2('alle', '🔎 Alle Werkzeuge der Seite') + P('Alle ' + str(len(WL.LISTE)) + ' Werkzeuge von alpenexperte.de auf einen Blick – ein Tipp springt direkt hin. Weiter unten liegen die Werkzeuge, die direkt hier im Werkzeugkasten laufen.') + VERZ + body[_i:]) + JS
seite('content/werkzeuge/index.html', 'Alle Werkzeuge: Lawinenlage, Rodelwetter, Gehzeit, Sternkarte und mehr', '🧰 Alle Werkzeuge',
      'Lawinenlage, Mondschein-Planer, Höhenmesser, Gewitter-Abstand, ISS und mehr – Rechner und Live-Daten rund um die Obere Firstalm.', '',
      [('alle', '🔎 Alle Werkzeuge')] + [(g[0], g[1]) for g in GRUPPEN], body,
      'Werkzeugkasten von alpenexperte.de: Lawinenlage, Regen oder Schnee, Mondschein-Planer, Prognose-Check, Höhenmesser, Fernsicht, Gewitter-Abstand, UV-Index, ISS-Überflüge – rund um die Obere Firstalm.',
      'Werkzeugkasten', 'Mehr: <a href="/content/panorama/index.html">Welcher Berg ist das?</a> · <a href="/wetter-webcams.html">Wetter &amp; Webcams</a>')
