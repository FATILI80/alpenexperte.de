#!/usr/bin/env python3
"""Aushänge (PDF, A4) für Wandern und Rodeln, gleiche Gestaltung wie der Gravel-Aushang. Inhalte nur von der Website."""
import io, json, segno
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
W, H = A4; GR = HexColor('#14532d'); TX = HexColor('#1f2933'); GRAU = HexColor('#4b5563'); OR = HexColor('#c2410c')

def aushang(datei, titel, zeile1, zeile2, bloecke, url, kurzurl, fuss):
    c = canvas.Canvas(datei, pagesize=A4); c.setTitle(titel + ' – Aushang'); c.setAuthor('alpenexperte.de')
    c.setFillColor(GR); c.rect(0, H - 62 * mm, W, 62 * mm, fill=1, stroke=0)
    c.setFillColor(HexColor('#ffffff')); c.setFont('Helvetica-Bold', 30); c.drawString(15 * mm, H - 28 * mm, titel)
    c.setFont('Helvetica', 14); c.drawString(15 * mm, H - 40 * mm, zeile1); c.setFont('Helvetica', 11.5); c.drawString(15 * mm, H - 50 * mm, zeile2)
    y = H - 80 * mm
    for t, zl in bloecke:
        c.setFillColor(GR); c.setFont('Helvetica-Bold', 14); c.drawString(15 * mm, y, t); y -= 17
        c.setFillColor(TX); c.setFont('Helvetica', 11)
        for z in zl: c.drawString(19 * mm, y, '•  ' + z); y -= 15
        y -= 9
    qr = segno.make(url, error='m'); b = io.BytesIO(); qr.save(b, kind='png', scale=8, border=1); b.seek(0)
    c.drawImage(ImageReader(b), W - 63 * mm, 22 * mm, 48 * mm, 48 * mm)
    c.setFillColor(OR); c.setFont('Helvetica-Bold', 16); c.drawString(15 * mm, 52 * mm, 'Scannen und loslegen')
    c.setFillColor(TX); c.setFont('Helvetica', 11); c.drawString(15 * mm, 44 * mm, kurzurl)
    c.setFont('Helvetica', 8.5); c.setFillColor(GRAU); c.drawString(15 * mm, 12 * mm, fuss)
    c.showPage(); c.save()

W_T = json.loads(open('js/wandern-touren-daten.js', encoding='utf-8').read().split('=', 1)[1].rstrip().rstrip(';'))
aushang('downloads/wandern-aushang.pdf', 'Wandern ab der Oberen Firstalm',
        f'{len(W_T)} Touren mit Karte, Höhenprofil und GPX – Start vor der Tür (1.375 m)',
        'Vom kurzen Gipfel bis zur langen Runde · Gehzeit-Rechner · Gewitter-Check',
        [('Auf der Seite findest du', ['Tour-Finder nach Schwierigkeit, Höhenmetern und Länge', 'Gehzeit-Rechner nach Alpenvereins-Formel, mit Sonnenuntergang',
                                        'Gewitter-Check für Rotwand und Alm', 'Jede Tour mit Karte, Höhenprofil und GPX-Download']),
         ('Rücksicht', ['Auf den Wegen bleiben, die Tiere im Winter nicht aufschrecken.', 'Im Rotwandgebiet gelten Wildschutzgebiete (Zeiten auf der Seite „Tiere“).']),
         ('Bevor du losgehst', ['Im Winter wird es früh dunkel: Stirnlampe mitnehmen.', 'Bei Schnee und Eis: Grödel, und den Lawinenlagebericht beachten.', 'Notruf: 112'])],
        'https://alpenexperte.de/content/wandern/index.html#werkzeuge', 'alpenexperte.de/content/wandern/',
        'Gehzeit nach DIN 33466; Längen und Höhenmeter aus BRouter. Details und Quellen auf alpenexperte.de.')
aushang('downloads/rodeln-aushang.pdf', 'Rodelbahn Obere Firstalm', 'Rund 2,5 km bis zum Spitzingsattel – abends beleuchtet',
        'Mondscheinrodeln Dezember bis Mitte März, täglich bis 22:30 Uhr',
        [('Gut zu wissen', ['Schlitten-Verleih an der Oberen Firstalm, 7 €', 'Bergauf am Rand gehen – die Bahn ist auch Aufstiegsweg.', 'Außerhalb der Öffnungszeiten wird die Bahn präpariert: dann nicht rodeln.']),
         ('Vor dem Losfahren', ['Bahnzustand auf mondscheinrodeln.de prüfen.', 'Rodelwetter und Mond für heute Abend: QR-Code scannen.', 'Bei harter, vereister Bahn langsam fahren. Notruf: 112'])],
        'https://alpenexperte.de/content/winter/firstalm-rodelbahn.html#rodelwetter', 'alpenexperte.de/content/winter/firstalm-rodelbahn.html',
        'Angaben der Oberen Firstalm (Stand 1.12.2026). Rodeln auf eigene Gefahr.')
print('Aushänge ok')
