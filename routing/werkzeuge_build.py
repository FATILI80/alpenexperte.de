#!/usr/bin/env python3
"""Werkzeugkasten: Rechner und Live-Daten rund um die Obere Firstalm. Jedes Werkzeug lädt sein Skript erst nach Klick (js/wz/*.js).
Baut content/werkzeuge/index.html."""
import sys
sys.path.insert(0, 'routing')
from kern import seite, H2, P

V = '20261220c'
GRUPPEN = [
    ('winter', '❄️ Winter am Spitzing', [
        ('lawine', '🏔️ Lawinenlage heute', 'Gefahrenstufe und Lawinenprobleme für unsere Region – direkt vom Lawinenwarndienst Bayern, verständlich aufbereitet.', 'Lagebericht laden'),
        ('regenschnee', '🌨️ Regen oder Schnee an der Alm?', 'Schneefallgrenze der nächsten 48 Stunden – abgeglichen mit der gemessenen Temperatur an der Brecherspitz.', 'Prüfen'),
        ('mond', '🌕 Mondschein-Planer fürs Rodeln', 'An welchen Abenden steht der Mond wirklich über den Bergen der Oberen Firstalm? Gerechnet mit unserem eigenen Horizont.', 'Abende berechnen')]),
    ('wetter', '🌦️ Wetter & Messung', [
        ('niederschlag', '🌧️ Fällt gerade was an der Alm?', 'Gemessener Niederschlag der Wetterdienst-Station direkt an der Oberen Firstalm – alle 10 Minuten.', 'Messwerte laden'),
        ('prognose', '📊 Wie gut war die Prognose?', 'Unsere stündliche Mitschrift: Wettermodell gegen Messung am Spitzingsee – ehrlich, mit allen Abweichungen.', 'Auswertung zeigen'),
        ('hoehenmesser', '🧭 Höhenmesser einstellen', 'Aktueller Luftdruck vom Deutschen Wetterdienst – und warum dein Höhenmesser bei Wetterumschwung danebenliegt.', 'Luftdruck laden'),
        ('fernsicht', '🔭 Fernsicht heute', 'Gemessene Sichtweite – und welche Gipfel aus unserem Panorama damit in Reichweite liegen.', 'Sicht laden')]),
    ('unterwegs', '🥾 Unterwegs', [
        ('gewitter', '⚡ Wie weit ist das Gewitter?', 'Sekunden zwischen Blitz und Donner zählen – Entfernung und was jetzt zu tun ist.', 'Öffnen'),
        ('uv', '😎 Sonnenbrand-Gefahr', 'UV-Index der nächsten Tage an der Alm, eingeordnet nach den Stufen der Weltgesundheitsorganisation.', 'UV-Index laden'),
        ('proviant', '🥤 Trinken & Essen für die Tour', 'Wie viel Flüssigkeit und Energie eine Tour braucht – nach Gewicht, Gehzeit und Temperatur.', 'Öffnen'),
        ('kompass', '🧲 Kompass-Abweichung', 'Wie weit die Kompassnadel am Spitzing von geografisch Nord abweicht – nach dem aktuellen Weltmagnetfeld-Modell.', 'Öffnen'),
        ('gpx', '📈 Eigene GPX vergleichen', 'Deine Aufzeichnung neben eine unserer Touren legen: Länge, Höhenmeter, Profil. Die Datei bleibt auf deinem Gerät.', 'Öffnen')]),
    ('see-himmel', '🌊 See & Himmel', [
        ('seetemp', '🏊 Wassertemperatur Schliersee', 'Gemessene Wassertemperatur des Schliersees, alle 15 Minuten aktualisiert.', 'Temperatur laden'),
        ('iss', '🛰️ ISS über der Alm', 'Wann die Internationale Raumstation in den nächsten Tagen sichtbar über die Obere Firstalm zieht.', 'Überflüge berechnen')]),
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
body = CSS + P('Rechner und Live-Daten rund um die Obere Firstalm. Messwerte haben bei uns Vorrang vor Modellen – und unter jedem Werkzeug steht, woher die Zahlen kommen und wie gerechnet wird. '
               'Jedes Werkzeug lädt erst, wenn du es öffnest.')
for gid, gname, tools in GRUPPEN:
    body += H2(gid, gname) + '<div class="wz-g">' + ''.join(karte(*t) for t in tools) + '</div>'
body += (H2('mehr', '🧰 Weitere Werkzeuge auf der Seite') + '<ul style="line-height:1.8;">'
         '<li><a href="/content/panorama/index.html">🏔️ Welcher Berg ist das?</a> – Rundumblick, Handy auf den Berg halten, Sonne und Mond</li>'
         '<li><a href="/content/sternenhimmel/index.html">🌌 Sternenhimmel</a> – Sternkarte zum Hochhalten</li>'
         '<li><a href="/content/heute/index.html">📍 Wohin heute?</a> – Tourenvorschläge passend zum Wetter</li>'
         '<li><a href="/wetter-webcams.html">🌦️ Wetter &amp; Webcams</a> – Messwerte und 20 Messwinter</li>'
         '<li><a href="/content/winter/index.html#labor">🔬 Winter-Labor</a> – Physik zum Ausprobieren</li>'
         '<li>🌅 Tageslicht-Rechner – auf jeder <a href="/content/wandern/index.html">Wandertour</a></li></ul>') + JS
seite('content/werkzeuge/index.html', 'Werkzeugkasten: Lawinenlage, Mondschein, Prognose-Check und mehr', '🧰 Werkzeugkasten',
      'Lawinenlage, Mondschein-Planer, Höhenmesser, Gewitter-Abstand, ISS und mehr – Rechner und Live-Daten rund um die Obere Firstalm.', '',
      [(g[0], g[1]) for g in GRUPPEN] + [('mehr', '🧰 Mehr')], body,
      'Werkzeugkasten von alpenexperte.de: Lawinenlage, Regen oder Schnee, Mondschein-Planer, Prognose-Check, Höhenmesser, Fernsicht, Gewitter-Abstand, UV-Index, ISS-Überflüge – rund um die Obere Firstalm.',
      'Werkzeugkasten', 'Mehr: <a href="/content/panorama/index.html">Welcher Berg ist das?</a> · <a href="/wetter-webcams.html">Wetter &amp; Webcams</a>')
