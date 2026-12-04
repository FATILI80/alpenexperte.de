#!/usr/bin/env python3
"""Seite „Gravel-Tour einreichen“ -> content/gravel/tour-einreichen.html (Einreichung per E-Mail, Prüfung vor Veröffentlichung)."""
import sys
from urllib.parse import quote
sys.path.insert(0, 'routing')
from kern import seite, H2, P, BOX, UL, FIG

MAIL = 'oezhanfatih@gmail.com'
VORLAGE = """Hallo Fatih,

ich möchte folgende Gravel-Tour für alpenexperte.de einreichen:

Name der Tour:
Start: Obere Firstalm
Ziel:
Länge (km) / Höhenmeter:
Anteil Schotter ca. (%):
Selbst gefahren am (Monat/Jahr):
Empfohlene Reifenbreite:
Einkehr unterwegs:
Kurze Beschreibung (was macht die Tour aus? schwierige Stellen?):

Link (optional, Komoot/Strava/andere):
GPX-Datei: hängt an

Fotos: [ ] keine  [ ] hängen an – alle von mir selbst aufgenommen
Nennung auf der Seite als (Vorname, Spitzname oder „anonym“):
Optional – ein, zwei Sätze über dich für deine Profilseite:

[ ] Ich bin die Tour selbst gefahren.
[ ] Die Tour beginnt an der Oberen Firstalm.
[ ] Die Tour führt nur über Wege, die fürs Rad erlaubt sind (Bayern: geeignete Wege; Tirol: freigegebene MTB-Routen).
[ ] Ich habe die Hinweise unter https://alpenexperte.de/content/gravel/tour-einreichen.html gelesen und bin einverstanden, dass alpenexperte.de Tour, Fotos und die oben genannte Nennung veröffentlicht und dafür kürzt oder anpasst.

Viele Grüße
"""
HREF = f'mailto:{MAIL}?subject={quote("Gravel-Tour einreichen – alpenexperte.de")}&amp;body={quote(VORLAGE)}'
BTN = (f'<p style="margin:16px 0;"><a href="{HREF}" style="display:inline-block;background:#ef6c00;color:#fff;font-weight:800;padding:13px 20px;border-radius:10px;text-decoration:none;font-size:1.05rem;">✉️ Tour per E-Mail einreichen</a></p>'
       f'<p style="font-size:.9rem;color:#4b5563;">Der Knopf öffnet dein E-Mail-Programm mit einer fertigen Vorlage. Klappt das nicht, schreib direkt an <a href="mailto:{MAIL}">{MAIL}</a> und kopiere die Punkte unten in deine Mail. GPX-Datei bitte als Anhang.</p>')


body = (
 H2('so', '🧭 So läuft es ab') +
 '<ol style="line-height:1.8;color:#1f2933;">'
 '<li><b>Du schickst</b> uns deine Tour per E-Mail: GPX-Datei, ein paar Eckdaten, gern eigene Fotos.</li>'
 '<li><b>Wir prüfen</b> sie: Ist der Verlauf plausibel, sind die Wege fürs Rad erlaubt, beginnt sie an der Oberen Firstalm?</li>'
 '<li><b>Wir veröffentlichen</b> sie auf der <a href="/gravel.html">Gravel-Seite</a> – mit Karte, GPX-Download und dem Vermerk „Eingereicht von …“.</li>'
 '<li>Passt etwas nicht, melden wir uns bei dir. Ein Anspruch auf Veröffentlichung besteht nicht.</li></ol>' +
 BTN +
 H2('voraussetzungen', '✅ Voraussetzungen') +
 UL(['<b>Selbst gefahren</b> – keine am Schreibtisch geplanten Routen. Bitte Monat und Jahr angeben.',
     '<b>GPX-Datei</b> der gefahrenen Strecke (Export aus Komoot, Strava, Garmin, Wahoo o. Ä.). Ein Link allein reicht nicht.',
     f'<b>Nur erlaubte Wege.</b> In Bayern dürfen Radfahrer nur auf dafür geeigneten Wegen fahren; in Tirol nur auf freigegebenen Mountainbike-Routen. Details auf unserer Seite zur <a href="/content/gravel/rechtslage-bayern-tirol.html">Rechtslage</a>.',
     f'<b>Keine Schutzgebiete in der Sperrzeit</b> – z. B. die <a href="/content/winter/wildschutzgebiete.html">Wildschutzgebiete</a> im Rotwandgebiet.',
     '<b>Start an der Oberen Firstalm:</b> Jede eingereichte Tour muss an der <a href="https://www.firstalm.de" target="_blank" rel="noopener">Oberen Firstalm</a> (1.375 m, oberhalb des Spitzingsattels) beginnen.',
     '<b>Ehrliche Angaben</b> zu Länge, Höhenmetern, Schotteranteil und schwierigen Stellen (Schiebepassagen, Steilstücke, Furten).']) +
 H2('profil', '🚴 Deine Profilseite') +
 P('Jede veröffentlichte Tour steht auf der Gravel-Seite im Block „Von euch gefahren“ und hat eine eigene Seite mit Karte, Höhenprofil und GPX. Mit deinem Namen bekommst du eine Profilseite mit allen deinen Touren. Besucher können dir „folgen“: Ihr Browser merkt sich das und markiert deine neuen Touren beim nächsten Besuch, außerdem gibt es einen RSS-Feed. Für Touren gibt es einen ❤️-Zähler. Dabei speichern wir keine Daten über die Besucher.') +
 H2('fotos', '📷 Fotos') +
 P('Gern – aber nur Bilder, die du selbst aufgenommen hast. Mit dem Einreichen erlaubst du uns, sie zusammen mit der Tour auf alpenexperte.de zu zeigen; wir nennen dich als Fotograf. Bitte keine Fotos, auf denen fremde Personen erkennbar sind, und keine Kennzeichen.') +
 H2('komoot', '🔗 Komoot & Strava') +
 P('Einen Link zu deiner Tour auf Komoot oder Strava kannst du gern mitschicken; wir setzen ihn als normalen Link unter die Tour. Die Karte auf unserer Seite erstellen wir selbst aus deiner GPX-Datei – so werden beim Aufruf keine Daten an Komoot oder Strava übertragen.') +
 H2('daten', '🔒 Deine Daten') +
 P('Wir verwenden deine E-Mail nur, um die Tour zu prüfen und dich bei Rückfragen zu erreichen. Veröffentlicht wird nur, was du dafür freigibst: Tour, Fotos und die Nennung, die du wählst – nie deine E-Mail-Adresse. Du kannst die Löschung jederzeit per E-Mail verlangen; dann nehmen wir die Tour von der Seite. Mehr in der <a href="/datenschutz.html">Datenschutzerklärung</a>.') +
 BOX('Kurz gesagt: Start an der Oberen Firstalm · selbst gefahren · GPX dabei · nur erlaubte Wege · eigene Fotos. Dann freuen wir uns auf deine Tour!') + BTN
)
seite('content/gravel/tour-einreichen.html', 'Gravel-Tour einreichen', '✉️ Deine Gravel-Tour einreichen',
      'Du bist selbst eine Gravel-Tour ab der Oberen Firstalm gefahren? Schick sie uns – nach Prüfung zeigen wir sie auf der Gravel-Seite mit Karte, GPX-Download und deinem Namen.',
      FIG('Gravel Pause.jpg', 'Gravelbike bei einer Pause am Wegrand in den Bayerischen Voralpen', 'Pause auf Schotter – Foto: Fatih, alpenexperte.de'),
      [('so', 'Ablauf'), ('voraussetzungen', 'Voraussetzungen'), ('fotos', 'Fotos'), ('komoot', 'Komoot & Strava'), ('daten', 'Datenschutz')],
      body,
      'Gravel-Tour einreichen: Selbst gefahrene Touren mit Start an der Oberen Firstalm per E-Mail schicken – nach Prüfung mit Karte und GPX auf alpenexperte.de.',
      '<a href="/gravel.html">Gravel</a> › Tour einreichen',
      '← <a href="/gravel.html">Zurück zur Gravel-Seite</a> · <a href="/content/gravel/rechtslage-bayern-tirol.html">Rechtslage Bayern & Tirol</a>')

import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
