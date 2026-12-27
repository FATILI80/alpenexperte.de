#!/usr/bin/env python3
"""Kleine Werkzeuge in einzelne Kategorieseiten einsetzen (nach dem Seitenkopf), idempotent über Marker.
Wird am Ende von seo_inject.main() aufgerufen, damit die Blöcke jeden Neubau überstehen."""
import glob, re

S = 'padding:7px;border-radius:8px;border:1px solid #94a3b8;background:#fff;color:#1f2933;font-size:.9rem;width:100%;'
L = 'font-size:.82rem;color:#334155;'
BOX = 'background:#f1f5f9;border:1px solid #cbd5e1;border-radius:12px;padding:12px 14px;margin:14px 0 20px;color:#1f2933;line-height:1.55;'

GEWITTER = f'''<section id="gewitter-check" style="{BOX}"><h2 style="color:#14532d;margin:0 0 6px;font-size:1.25rem;">⛈️ Gewitter-Check für heute und morgen</h2>
<p style="margin:0 0 8px;">Nach Klick lädt die Seite Modellwerte des Deutschen Wetterdienstes (<a href="/datenschutz.html#wetter">Datenschutz</a>). Angezeigt werden Stunden, in denen das Modell Gewitter erwartet, und die Labilität der Luft (CAPE).</p>
<div style="display:flex;gap:8px;flex-wrap:wrap;align-items:end;"><label style="{L}flex:1 1 220px;">Ort<br><select id="gc-ort" style="{S}"><option value="47.6497|11.9283|1884">Rotwand (Gipfelbereich, 1.884 m)</option><option value="47.6701|11.854|1375">Obere Firstalm (1.375 m)</option></select></label>
<button type="button" id="gc-laden" style="padding:9px 16px;border-radius:8px;border:0;background:#14532d;color:#fff;font-weight:700;">Prüfen</button></div>
<div id="gc-out" style="margin-top:10px;"></div>
<small style="display:block;color:#4b5563;margin-top:6px;">Modellwerte, keine Warnung. Gewitter entstehen oft kleinräumig und schneller als vorhergesagt: Wolkentürme am Himmel gehen vor jedem Modell. Offizielle Warnungen: <a href="https://www.dwd.de/DE/wetter/warnungen/warnWetter_node.html" target="_blank" rel="noopener">Deutscher Wetterdienst</a>.</small></section>
<script src="/js/kategorie-werkzeuge.js?v=5" defer></script>'''

KLEIDUNG = f'''<section id="temperatur-rechner" style="{BOX}"><h2 style="color:#14532d;margin:0 0 6px;font-size:1.25rem;">🌡️ Wie kalt ist es oben? Temperatur- und Windchill-Rechner</h2>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:8px;">
<label style="{L}">Temperatur im Tal (°C)<br><input id="tr-t" type="number" step="1" value="5" style="{S}"></label>
<label style="{L}">Höhe Tal (m)<br><input id="tr-h0" type="number" step="50" value="780" style="{S}"></label>
<label style="{L}">Höhe Ziel (m)<br><input id="tr-h1" type="number" step="50" value="1884" style="{S}"></label>
<label style="{L}">Wind oben (km/h)<br><input id="tr-v" type="number" min="0" step="5" value="30" style="{S}"></label></div>
<div id="tr-out" style="margin-top:10px;font-size:1rem;"></div>
<small style="display:block;color:#4b5563;margin-top:6px;">Temperatur: Durchschnittswert der Standardatmosphäre, 0,65 °C kälter je 100 m (<a href="https://de.wikipedia.org/wiki/Atmosph%C3%A4rischer_Temperaturgradient" target="_blank" rel="noopener">Temperaturgradient</a>). Im Winter gibt es oft Inversionen: Dann ist es oben wärmer als im Nebel im Tal. Windchill nach der international üblichen Formel W = 13,12 + 0,6215·T − 11,37·v<sup>0,16</sup> + 0,3965·T·v<sup>0,16</sup> (<a href="https://climate.weather.gc.ca/glossary_e.html" target="_blank" rel="noopener">kanadischer Wetterdienst</a>), gültig bis 10 °C und ab knapp 5 km/h Wind (<a href="https://www.weather.gov/safety/cold-faqs" target="_blank" rel="noopener">US-Wetterdienst</a>).</small></section>
<script src="/js/kategorie-werkzeuge.js?v=5" defer></script>'''

NOTFALL = f'''<section id="notfall-karte" style="{BOX}border:2px solid #b91c1c;background:#fef2f2;"><h2 style="color:#991b1b;margin:0 0 6px;font-size:1.25rem;">🆘 Notfall-Kärtchen</h2>
<ul style="margin:0;padding-left:20px;">
<li><strong>Notruf 112</strong> – gilt europaweit, auch für die Bergwacht. Österreich: Alpin-Notruf 140.</li>
<li><strong>Kein Netz?</strong> Handy aus- und wieder einschalten und statt der PIN gleich 112 wählen; dann nimmt es das stärkste Netz.</li>
<li><strong>Die fünf W:</strong> Wer meldet (Rückrufnummer)? Was ist passiert? Wo genau? Wie viele Verletzte? Welche Verletzungen?</li>
<li><strong>Alle Fragen beantworten</strong> und erst auflegen, wenn sich die Leitstelle verabschiedet. Danach erreichbar am Standort bleiben.</li>
<li><strong>Alpines Notsignal:</strong> sechsmal pro Minute ein Ruf- oder Lichtzeichen (alle 10 Sekunden), dann eine Minute Pause, wiederholen. Antwort der Retter: dreimal pro Minute.</li></ul>
<p style="margin:8px 0 0;"><a href="/downloads/notfall-kaertchen.pdf" style="font-weight:700;color:#991b1b;">🖨️ Kärtchen zum Ausdrucken (PDF, Scheckkartengröße)</a></p>
<small style="display:block;color:#4b5563;margin-top:6px;">Quellen: <a href="https://www.alpenverein.de/artikel/notruf-und-rettung-in-den-alpen_3802c636-0bd1-4f83-a33a-e9b266bd51d8" target="_blank" rel="noopener">DAV: Notruf und Rettung in den Alpen</a> · <a href="https://www.alpenverein.de/artikel/wie-funktioniert-das-notruf_29889ad0-4363-4b8f-b52e-a5d0fecd7168" target="_blank" rel="noopener">DAV: Wie funktioniert das? Notruf</a> · <a href="https://www.alpenverein.de/files/BBS_tippinfos_10240.pdf" target="_blank" rel="noopener">DAV/Bergwacht: Tipps &amp; Infos (fünf W)</a></small></section>'''

PACK = f'''<div id="pack-werkzeug" style="{BOX}display:flex;gap:8px;flex-wrap:wrap;align-items:center;"><span>✅ Deine Häkchen werden nur in diesem Browser gespeichert.</span>
<button type="button" id="pk-drucken" style="padding:7px 12px;border-radius:8px;border:1px solid #14532d;background:#fff;color:#14532d;font-weight:700;">🖨️ Drucken</button>
<button type="button" id="pk-reset" style="padding:7px 12px;border-radius:8px;border:1px solid #94a3b8;background:#fff;color:#334155;">Alle Häkchen löschen</button><span id="pk-stand" style="font-size:.88rem;color:#334155;"></span></div>
<script src="/js/kategorie-werkzeuge.js?v=5" defer></script>'''

JETZT = f'''<section id="natur-jetzt" style="{BOX}border-left:5px solid #2e7d32;"><h2 style="color:#14532d;margin:0 0 6px;font-size:1.2rem;">🗓️ Gerade jetzt in der Natur</h2><div id="nj-out">…</div>
<small style="display:block;color:#4b5563;margin-top:6px;">Aus dem Naturkalender weiter unten auf dieser Seite, passend zum heutigen Datum. Quellen stehen dort bei jedem Eintrag.</small></section>
<script src="/js/kategorie-werkzeuge.js?v=5" defer></script>'''

BERGWETTER = f'''<section id="bergwetter-check" style="{BOX}"><h2 style="color:#14532d;margin:0 0 6px;font-size:1.2rem;">🌫️ Über dem Nebel? Wind am Gipfel?</h2>
<p style="margin:0 0 8px;">Vergleicht die Modellwerte für Schliersee (784 m), Obere Firstalm (1.375 m) und Rotwand (1.884 m) für die nächsten 24 Stunden. Lädt erst nach Klick (<a href="/datenschutz.html#wetter">Datenschutz</a>).</p>
<button type="button" id="bw-laden" style="padding:9px 16px;border-radius:8px;border:0;background:#14532d;color:#fff;font-weight:700;">Vergleichen</button><div id="bw-out" style="margin-top:10px;"></div>
<small style="display:block;color:#4b5563;margin-top:6px;">„Inversion“ heißt: oben wärmer als im Tal, oft mit Nebel im Tal und Sonne auf der Höhe. Das Modell erkennt das nicht immer; die Webcams zeigen es sicher.</small></section>
<script src="/js/kategorie-werkzeuge.js?v=5" defer></script>'''

ZIELE = {'content/wandern/index.html': GEWITTER.replace('?v=1', '?v=3'), 'content/fauna/index.html': JETZT, 'content/klettern/index.html': GEWITTER, 'content/layering/index.html': KLEIDUNG,
         'content/sicherheit/index.html': NOTFALL, 'packlisten.html': PACK}


def tourblock(art, rid):
    daten = '/js/gravel-touren-daten.js?v=70' if art == 'gravel' else '/js/wandern-touren-daten.js?v=37'
    titel = '⏱️ Fahrzeit für diese Tour' if art == 'gravel' else '⏱️ Gehzeit für diese Tour'
    return (f'<section id="tour-rechner" data-art="{art}" data-id="{rid}" style="{BOX}"><h2 style="color:#14532d;margin:0 0 6px;font-size:1.2rem;">{titel}</h2>'
            f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:8px;">'
            f'<label style="{L}">Datum<br><input id="tr2-datum" type="date" style="{S}"></label>'
            f'<label style="{L}">Start<br><select id="tr2-start" style="{S}"><option>05:00</option><option>05:15</option><option>05:30</option><option>05:45</option><option>06:00</option><option>06:15</option><option>06:30</option><option>06:45</option><option>07:00</option><option>07:15</option><option>07:30</option><option>07:45</option><option>08:00</option><option>08:15</option><option>08:30</option><option>08:45</option><option selected>09:00</option><option>09:15</option><option>09:30</option><option>09:45</option><option>10:00</option><option>10:15</option><option>10:30</option><option>10:45</option><option>11:00</option><option>11:15</option><option>11:30</option><option>11:45</option><option>12:00</option><option>12:15</option><option>12:30</option><option>12:45</option><option>13:00</option><option>13:15</option><option>13:30</option><option>13:45</option><option>14:00</option><option>14:15</option><option>14:30</option><option>14:45</option><option>15:00</option><option>15:15</option><option>15:30</option><option>15:45</option><option>16:00</option><option>16:15</option><option>16:30</option><option>16:45</option><option>17:00</option><option>17:15</option><option>17:30</option><option>17:45</option><option>18:00</option><option>18:15</option><option>18:30</option><option>18:45</option><option>19:00</option><option>19:15</option><option>19:30</option><option>19:45</option><option>20:00</option></select></label>'
            f'<label style="{L}">Pausen (Minuten)<br><input id="tr2-pause" type="number" min="0" step="15" value="45" style="{S}"></label>'
            f'<label style="{L}">Tempo<br><select id="tr2-tempo" style="{S}"><option value="1.3">gemütlich</option><option value="1" selected>normal</option><option value="0.8">sportlich</option></select></label></div>'
            f'<div id="tr2-out" style="margin-top:8px;"></div>'
            f'<button type="button" id="tr2-teilen" style="margin-top:8px;padding:7px 12px;border-radius:8px;border:1px solid #14532d;background:#fff;color:#14532d;font-weight:700;">📤 Plan teilen („Ich bin zurück bis …“)</button>'
            f'<small style="display:block;color:#4b5563;margin-top:6px;">'
            + ('Fahrzeit aus dem BRouter-Modell (ohne Pausen).' if art == 'gravel' else 'Gehzeit nach DIN 33466 (300 Hm/h bergauf, 500 Hm/h bergab, 4 km/h; kleinerer Wert halbiert und addiert).')
            + ' Sonnenuntergang für die Obere Firstalm. Beim Teilen wird nichts gespeichert; der Text geht nur an die App, die du auswählst.</small></section>'
            f'<script src="{daten}" defer></script><script src="/js/vendor/astronomy-2.1.19.min.js" defer></script><script src="/js/tour-rechner.js?v=20261225" defer></script>')

def touren():
    for art, muster in (('gravel', 'content/gravel/touren/*.html'), ('wandern', 'content/wandern/touren/*.html')):
        for f in glob.glob(muster):
            rid = f.split('/')[-1][:-5]
            s = open(f, encoding='utf-8').read(); alt = s
            s = re.sub(r'<!--TR-START-->.*?<!--TR-ENDE-->\s*', '', s, flags=re.S)
            m = re.search(r'<h2[^>]*>[^<]*Gut zu wissen', s)
            if not m: continue
            a = s.rfind('<', 0, m.start()) if False else m.start()
            s = s[:a] + '<!--TR-START-->' + tourblock(art, rid.upper() if art == 'gravel' else rid) + '<!--TR-ENDE-->\n' + s[a:]
            if s != alt: open(f, 'w', encoding='utf-8').write(s)

def main():
    touren()
    for f, block in ZIELE.items():
        try:
            s = open(f, encoding='utf-8').read()
        except FileNotFoundError:
            continue
        alt = s
        s = re.sub(r'<!--WZ-START-->.*?<!--WZ-ENDE-->\s*', '', s, flags=re.S)
        h1 = s.find('<h1'); kopf = s.find('</header>', h1)
        if h1 < 0 or kopf < 0: continue
        kopf += len('</header>')
        s = s[:kopf] + '\n<!--WZ-START-->' + block + '<!--WZ-ENDE-->\n' + s[kopf:]
        if s != alt:
            open(f, 'w', encoding='utf-8').write(s)

if __name__ == '__main__':
    main(); print('werkzeuge ok')
