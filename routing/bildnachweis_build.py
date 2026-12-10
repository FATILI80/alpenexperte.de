#!/usr/bin/env python3
"""Öffentliche Bildnachweis-Seite aus BILDNACHWEIS.md -> bildnachweis.html
Nennt Urheber und Lizenz mit Link auf den Lizenztext, wie es CC BY / CC BY-SA verlangen."""
import html, re, sys
sys.path.insert(0, 'routing')
from kern import seite, H2, P, TAB

LIZ = {
    'CC0': 'https://creativecommons.org/publicdomain/zero/1.0/deed.de',
    'CC BY 3.0': 'https://creativecommons.org/licenses/by/3.0/deed.de',
    'CC BY 4.0': 'https://creativecommons.org/licenses/by/4.0/deed.de',
    'CC BY-SA 3.0': 'https://creativecommons.org/licenses/by-sa/3.0/deed.de',
    'CC BY-SA 4.0': 'https://creativecommons.org/licenses/by-sa/4.0/deed.de',
    'GFDL 1.2': 'https://www.gnu.org/licenses/old-licenses/fdl-1.2.html',
}
E_ = lambda t: html.escape(t, quote=False)
zeilen = []
for z in open('BILDNACHWEIS.md', encoding='utf-8'):
    if not z.startswith('| ') or z.startswith('| Bild') or z.startswith('|---'):
        continue
    bild, quelle, liz = [x.strip() for x in z.strip().strip('|').split('|')]
    lz = liz
    for k in LIZ:
        if k in quelle and liz == 'siehe Commons':
            lz = k
    lt = f'<a href="{LIZ[lz]}" target="_blank" rel="noopener">{E_(lz)}</a>' if lz in LIZ else E_(lz)
    if 'Wikimedia' in quelle or ' – ' in quelle and 'Eigen' not in liz:
        q = E_(quelle)
        if 'Wikimedia' not in quelle:
            q += ' (Wikimedia Commons)'
    else:
        q = E_(quelle)
    zeilen.append([E_(bild), q, lt])

body = (P('Viele Fotos auf alpenexperte.de habe ich selbst aufgenommen. Die Nachthimmel-Fotos auf der Sternenseite stammen von Aysel Özhan. '
          'Einige Bilder stammen von Wikimedia Commons und stehen unter freien Lizenzen; hier stehen Urheber und Lizenz. '
          'Einige Symbolbilder (vor allem Tiere, Klettern und Panoramen) sind frei lizenzierte Stockfotos nach der <a href="https://unsplash.com/de/lizenz" target="_blank" rel="noopener">Unsplash-Lizenz</a>. '
          'Grafiken wie Logo und Icons sind teils mit KI erstellt.')
        + H2('fremdbilder', '📷 Alle Bilder dieser Website', 'Dateiname, Quelle bzw. Urheber und Lizenz.')
        + TAB(['Datei', 'Quelle / Urheber', 'Lizenz'], zeilen)
        + P('<small>Bilder mit CC-BY-SA-Lizenz wurden für diese Website zugeschnitten, verkleinert und ins WebP-Format umgewandelt. Diese bearbeiteten Fassungen stehen unter derselben Lizenz wie das Original. '
            'Alle Bilder werden von unserem eigenen Server ausgeliefert; beim Ansehen werden keine Daten an Wikimedia oder Unsplash übertragen. '
            'Du hast ein Bild entdeckt, das hier fehlt oder falsch zugeordnet ist? Schreib mir an <a href="mailto:oezhanfatih@gmail.com">oezhanfatih@gmail.com</a>.</small>'))

seite('bildnachweis.html', 'Bildnachweis – Fotos, Urheber und Lizenzen', '📷 Bildnachweis',
      'Woher die Fotos auf alpenexperte.de stammen: eigene Aufnahmen, Bilder von Wikimedia Commons mit Urheber und Lizenz sowie Unsplash.',
      '', [('fremdbilder', '📷 Liste')], body,
      'Bildnachweis von alpenexperte.de: eigene Fotos, Wikimedia-Commons-Bilder mit Urheber und Lizenz, Unsplash.',
      'Bildnachweis', 'Weiter: <a href="/impressum.html">Impressum</a> · <a href="/datenschutz.html">Datenschutz</a>')
import seo_inject; seo_inject.main()
