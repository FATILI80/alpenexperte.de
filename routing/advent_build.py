#!/usr/bin/env python3
"""Weihnachtsmärkte 2026 rund um Schliersee, Spitzingsee und Tegernsee (content/advent/). Nur belegte Termine."""
import sys
sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, BOX, UL, FIG

q = Q('Stand: 3. Dezember 2026. Termine können sich kurzfristig ändern – bitte vor dem Besuch beim Veranstalter prüfen.')
MVV = ('MVV – Christkindlmarkttour 2026', 'https://mvv-muenchen.de/christkindlmarkttour')
TT = ('Tegernseer Tal Tourismus – The Markets', 'https://www.tegernsee.com/en/the-markets')
MV = ('Mit Vergnügen München – Weihnachtsmärkte im Umland 2026', 'https://muenchen.mitvergnuegen.com/2026/weihnachtsmaerkte-muenchner-umland/')
PT = ('phototravellers – Weihnachtsmärkte Oberbayern', 'https://phototravellers.de/schonste-weihnachtsmarkte-oberbayern/')
ADAC = ('ADAC Maps – Weihnachtsmarkt Tegernsee', 'https://maps.adac.de/poi/weihnachtsmarkt-tegernsee-bad-wiessee')


def KARTE(titel, ort, termin, text):
    return ('<div style="background:#fff;border:1px solid #d1e7d6;border-left:5px solid #b91c1c;border-radius:10px;padding:12px 14px;line-height:1.55;">'
            f'<b style="font-size:1.03rem;color:#14532d;">{titel}</b>'
            f'<div style="font-size:.82rem;color:#4b5563;margin:3px 0 6px;">📍 {ort}</div>'
            f'<div style="background:#fef2f2;color:#7f1d1d;font-weight:700;font-size:.88rem;padding:5px 9px;border-radius:8px;margin-bottom:6px;">📅 {termin}</div>'
            f'<div style="font-size:.93rem;color:#1f2933;">{text}</div></div>')


def GRID(*k):
    return '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));gap:12px;margin:8px 0 16px;">' + ''.join(k) + '</div>'


b = []
b.append(BOX('<b>Kurz gesagt:</b> Am Tegernsee haben drei Märkte an allen vier Adventswochenenden geöffnet, jeweils Samstag und Sonntag – 2026 ist das der 28./29. November und der 5./6., 12./13. und 19./20. Dezember' + q(*MVV)
             + '. Am Schliersee ist das Weihnachtsmarktl im Wasmeier-Freilichtmuseum nur an zwei Wochenenden: 5./6. und 12./13. Dezember' + q(*MVV) + '.'))

b.append(H2('tegernsee', '🎄 Tegernsee: drei Märkte am Wasser'))
b.append(GRID(
    KARTE('Rottacher Advent', 'Kurpark an der Seestraße, Rottach-Egern', 'alle vier Adventswochenenden, Sa &amp; So 14–19 Uhr' + q(*TT),
          'Beleuchtete Hütten und Wege im Kurpark am Südufer' + q(*TT) + '.'),
    KARTE('Weihnachtlicher Schlossmarkt', 'Schlossplatz vor dem Bräustüberl, Tegernsee', 'alle vier Adventswochenenden, Sa &amp; So' + q(*MVV),
          'Die Märkte am See laufen gemeinsam als „Tegernseer Adventszauber“: 28. November bis 20. Dezember 2026, Sa und So 14–19 Uhr, Eintritt frei' + q(*MV) + '.'),
    KARTE('Seeadvent Bad Wiessee', 'Seepromenade, Bad Wiessee', 'alle vier Adventswochenenden, Sa &amp; So' + q(*MVV),
          'Der dritte der Märkte am See – mit Rottach-Egern und Tegernsee an denselben Wochenenden geöffnet' + q(*ADAC) + '.'),
))
b.append(P('Zwischen den drei Märkten fuhren zuletzt die Schiffe der Tegernsee-Schifffahrt im Pendelbetrieb von 14 bis 19 Uhr alle 20 bis 30 Minuten; das Ticket galt auch für den Pendelbus' + q(*PT)
           + '. Den aktuellen Fahrplan findest du bei der <a href="https://www.seenschifffahrt.de/" rel="noopener" target="_blank">Bayerischen Seenschifffahrt</a>.'))

b.append(H2('schliersee', '🕯️ Schliersee &amp; Leitzachtal'))
b.append(GRID(
    KARTE('Wasmeiers Weihnachtsmarktl', 'Markus Wasmeier Freilichtmuseum, Fischhausen-Neuhaus', '5./6. und 12./13. Dezember 2026' + q(*MVV),
          'Historischer Markt zwischen den alten Bauernhöfen. Sonst ist das Museum im Winter zu – mehr auf <a href="/content/schlechtwetter/index.html">Schlechtwetter-Tipps</a>.'),
    KARTE('Fischbachauer Christkindlmarkt', 'Rathaus-Innenhof, Fischbachau', '5./6. Dezember 2026' + q(*MVV),
          'Danach lohnt die <a href="/content/freizeit/index.html#kultur">Klosterkirche St. Martin</a> nebenan – und das <a href="/restaurants.html">Klosterstüberl</a>.'),
))

b.append('<figure style="margin:12px 0 16px;max-width:420px;"><img src="/images/schliersee-rathaus-christbaum.jpg" alt="Geschmückter Christbaum mit Strohsternen und roten Kugeln in der gewölbten Halle des Rathauses Schliersee" width="1450" height="1670" loading="lazy" style="width:100%;height:auto;border-radius:12px;display:block;"><figcaption style="font-size:.84rem;color:#4b5563;margin-top:5px;">Christbaum in der Halle des Rathauses Schliersee, Dezember 2026. Foto: Fatih Özhan. Die Gemälde an der Wand haben wir unkenntlich gemacht, weil die Rechte der Maler nicht bei uns liegen. Mehr zum Haus: <a href="/content/kultur_geschichte/index.html#rathaus">das alte Richterhaus</a>.</figcaption></figure>')

b.append(H2('tipps', '🚆 Gut zu wissen'))
b.append(UL([
    'An den Adventswochenenden sind die Parkplätze am Tegernsee schnell voll. Bahn und Bus sind entspannter: <a href="/anreise.html">Anreise &amp; Parken</a>.',
    'Nach dem Markt noch auf die Alm? Rodeln und Einkehr an der Oberen Firstalm: <a href="/content/winter/firstalm-rodelbahn.html">Rodelbahn Obere Firstalm</a>.',
    'Brauchtum im Jahreslauf – Leonhardifahrten, Almabtrieb, Kirchtag: <a href="/content/almkultur/index.html">Almkultur &amp; Brauchtum</a>.',
    'Weitere Ausflugsziele für den Winter: <a href="/content/freizeit/index.html#winter">Freizeit &amp; Ausflüge</a>.',
]))
b.append(q.liste())

seite('content/advent/index.html', 'Weihnachtsmärkte 2026 am Tegernsee, Schliersee & Fischbachau – Termine',
      '🎄 Weihnachtsmärkte 2026 rund um Tegernsee &amp; Schliersee',
      'Alle Termine 2026 auf einen Blick: Rottacher Advent, Schlossmarkt Tegernsee, Seeadvent Bad Wiessee, Wasmeiers Weihnachtsmarktl und der Fischbachauer Christkindlmarkt – mit Quellen.',
      FIG('obere-firstalm-schnee-nov-2026.jpg', 'Obere Firstalm im Schnee, November 2026', 'Advent am Spitzing: die Obere Firstalm im ersten Schnee.'),
      [('tegernsee', '🎄 Tegernsee'), ('schliersee', '🕯️ Schliersee'), ('tipps', '🚆 Tipps'), ('quellen', '📚 Quellen')],
      ''.join(b),
      'Weihnachtsmärkte 2026: Rottacher Advent, Schlossmarkt Tegernsee und Seeadvent Bad Wiessee an allen Adventswochenenden; Wasmeiers Weihnachtsmarktl 5./6. und 12./13.12.; Fischbachau 5./6.12.',
      'Weihnachtsmärkte 2026',
      '→ <a href="/content/freizeit/index.html">Freizeit &amp; Ausflüge</a> · <a href="/content/almkultur/index.html">Almkultur &amp; Brauchtum</a>')
import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
