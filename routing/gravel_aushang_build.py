#!/usr/bin/env python3
"""Aushang Gravel (PDF, A4) -> downloads/gravel-aushang.pdf
Inhalt nur aus der Website (Tour-Finder, Rechtslage-Seite); Zahlen aus js/gravel-touren-daten.js."""
import io, json, segno
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

T = json.loads(open('js/gravel-touren-daten.js', encoding='utf-8').read().split('=', 1)[1].rstrip().rstrip(';'))
anz = {k: sum(1 for t in T if t['typ'] == k) for k in ('Runde', 'Zieltour', 'Grenzgänger')}
selbst = sum(1 for t in T if t['selbst'])
URL = 'https://alpenexperte.de/gravel.html#werkzeuge'
W, H = A4; GRUEN = HexColor('#14532d'); TEXT = HexColor('#1f2933'); GRAU = HexColor('#4b5563'); OR = HexColor('#c2410c')
c = canvas.Canvas('downloads/gravel-aushang.pdf', pagesize=A4)
c.setTitle('Gravel ab der Oberen Firstalm – Aushang'); c.setAuthor('alpenexperte.de')
c.setFillColor(GRUEN); c.rect(0, H - 62 * mm, W, 62 * mm, fill=1, stroke=0)
c.setFillColor(HexColor('#ffffff')); c.setFont('Helvetica-Bold', 30); c.drawString(15 * mm, H - 28 * mm, 'Gravel ab der Oberen Firstalm')
c.setFont('Helvetica', 14); c.drawString(15 * mm, H - 40 * mm, f'{len(T)} Touren mit Karte und GPX – Start direkt vor der Tür (1.375 m)')
c.setFont('Helvetica', 11.5); c.drawString(15 * mm, H - 50 * mm, f'{anz["Runde"]} Runden · {anz["Zieltour"]} Zieltouren · {anz["Grenzgänger"]} Grenzgänger nach Tirol und Italien · {selbst} selbst gefahren')
y = H - 80 * mm
def block(titel, zeilen):
    global y
    c.setFillColor(GRUEN); c.setFont('Helvetica-Bold', 14); c.drawString(15 * mm, y, titel); y -= 17
    c.setFillColor(TEXT); c.setFont('Helvetica', 11)
    for z in zeilen:
        c.drawString(19 * mm, y, '•  ' + z); y -= 15
    y -= 9
block('Auf der Seite findest du', ['Tour-Finder: nach Länge, Höhenmetern und Schotteranteil filtern',
                                  'Fahrzeit-Rechner: Ankunftszeit und ob du vor Sonnenuntergang zurück bist',
                                  'Ampel: Schnee, Regen und Nullgradgrenze am höchsten Punkt der Tour',
                                  'Alle Touren auf einer Karte, jede mit GPX-Download'])
block('Fair unterwegs', ['Bayern: Radfahren auf geeigneten Wegen ist erlaubt, Fußgänger haben Vorrang.',
                         'Tirol: Auf Forststraßen nur auf freigegebenen, beschilderten Routen.',
                         'Rücksicht auf Fußgänger, Forstbetrieb und Weidevieh.',
                         'Details mit Gesetzesquellen: Seite „Rechtslage Bayern/Tirol“.'])
block('Bevor du losfährst', ['Licht dabei, wenn es knapp wird – im Winter ist es früh dunkel.',
                             'Bei Schnee und Eis auf der Höhe: lieber eine Talrunde wählen.',
                             'Notruf: 112'])
qr = segno.make(URL, error='m'); buf = io.BytesIO(); qr.save(buf, kind='png', scale=8, border=1); buf.seek(0)
q = 48 * mm
c.drawImage(ImageReader(buf), W - 15 * mm - q, 22 * mm, q, q)
c.setFillColor(OR); c.setFont('Helvetica-Bold', 16); c.drawString(15 * mm, 52 * mm, 'Scannen und Tour finden')
c.setFillColor(TEXT); c.setFont('Helvetica', 11); c.drawString(15 * mm, 44 * mm, 'alpenexperte.de/gravel.html')
c.setFont('Helvetica', 8.5); c.setFillColor(GRAU)
c.drawString(15 * mm, 12 * mm, 'Längen und Fahrzeiten: BRouter-Auswertung. Rechtslage mit Gesetzesquellen auf alpenexperte.de.')
c.showPage(); c.save(); print('Aushang ok', len(T))
