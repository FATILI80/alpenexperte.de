#!/usr/bin/env python3
"""Infoblatt Sternenhimmel (PDF, A4) -> downloads/sternenhimmel-infoblatt.pdf
Inhalte stammen von der Seite /content/sternenhimmel/; Neumonde mit PyEphem berechnet (UTC, Datum in Ortszeit)."""
import io, ephem, segno
from datetime import timedelta
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

URL = 'https://alpenexperte.de/content/sternenhimmel/index.html#sternkarte'
def ortszeit(d):
    dt = ephem.Date(d).datetime(); off = 2 if 3 < dt.month < 10 or (dt.month == 3 and dt.day >= 28) or (dt.month == 10 and dt.day < 25) else 1
    return dt + timedelta(hours=off)
nm, d = [], ephem.Date('2026/12/01')
while True:
    d = ephem.next_new_moon(d)
    if d > ephem.Date('2027/12/31'): break
    nm.append(ortszeit(d).strftime('%d.%m.%Y')); d = ephem.Date(d + 1)

W, H = A4; GRUEN = HexColor('#14532d'); TEXT = HexColor('#1f2933'); GRAU = HexColor('#4b5563')
c = canvas.Canvas('downloads/sternenhimmel-infoblatt.pdf', pagesize=A4)
c.setTitle('Sternenhimmel an der Oberen Firstalm – Infoblatt'); c.setAuthor('alpenexperte.de')
# Kopfbild
bw, bh = W - 30 * mm, (W - 30 * mm) * 521 / 1200
c.drawImage(ImageReader('images/sternenhimmel-titel-1210.jpg'), 15 * mm, H - 15 * mm - bh, bw, bh)
c.setFont('Helvetica', 7.5); c.setFillColor(GRAU); c.drawRightString(W - 15 * mm, H - 15 * mm - bh - 9, 'Foto: Aysel Özhan')
y = H - 15 * mm - bh - 26
c.setFillColor(GRUEN); c.setFont('Helvetica-Bold', 22); c.drawString(15 * mm, y, 'Sternenhimmel an der Oberen Firstalm'); y -= 17
c.setFont('Helvetica', 11); c.setFillColor(GRAU); c.drawString(15 * mm, y, 'Infoblatt: wann, wohin, was anziehen, Rücksicht auf die Tiere'); y -= 24

def block(titel, zeilen):
    global y
    c.setFillColor(GRUEN); c.setFont('Helvetica-Bold', 13); c.drawString(15 * mm, y, titel); y -= 15
    c.setFillColor(TEXT); c.setFont('Helvetica', 10.5)
    for z in zeilen:
        c.drawString(19 * mm, y, z.strip() if z.startswith('   ') else '•  ' + z) if not z.startswith('   ') else c.drawString(23 * mm, y, z.strip()); y -= 14
    y -= 8
block('Wann?', ['Am besten um Neumond: Dann stört der Mond nicht. Neumonde bis Ende 2027:',
                '   ' + ', '.join(nm[:7]) + ',', '   ' + ', '.join(nm[7:]) + '.',
                'Sonnenuntergang reicht nicht: Richtig dunkel wird es erst deutlich später (Zeiten auf der Seite).'])
block('Wohin schauen?', ['Nach Süden über die Berge ist der Himmel am dunkelsten.',
                         'Nach Norden (Richtung Schliersee, Miesbach, München) hellt der Horizont auf.'])
block('Was anziehen?', ['Auf 1.375 m wird es nachts kalt: Schichten, Mütze, Handschuhe, warme Schuhe.',
                        'Eine Sitzunterlage oder Decke hilft, wenn man länger in den Himmel schaut.'])
block('Licht und Augen', ['Die Augen brauchen mindestens 15 Minuten, bis sie den Himmel richtig sehen.',
                          'Stirnlampe mit Rotlicht benutzen oder das Handy-Display ganz dunkel stellen.',
                          'Nie jemandem ins Gesicht leuchten.'])
block('Rücksicht auf Wildtiere', ['Auf den Wegen bleiben und leise sein.',
                                  'Nicht in den Wald oder auf die Wiesen leuchten. Hunde an der Leine führen.'])
block('Sicher zurück', ['Den Rückweg vorher bedenken und eine Stirnlampe dabeihaben.',
                        'Bei schlechtem Wetter oder Nebel lieber im Haus bleiben.'])
# QR
qr = segno.make(URL, error='m'); buf = io.BytesIO(); qr.save(buf, kind='png', scale=8, border=1); buf.seek(0)
q = 38 * mm
c.drawImage(ImageReader(buf), W - 15 * mm - q, 18 * mm, q, q)
c.setFillColor(TEXT); c.setFont('Helvetica-Bold', 11); c.drawString(15 * mm, 38 * mm, 'Aysels Sternkarte, heute Nacht und Planeten:')
c.setFont('Helvetica', 10.5); c.drawString(15 * mm, 31 * mm, 'QR-Code scannen oder alpenexperte.de/content/sternenhimmel/ öffnen.')
c.setFont('Helvetica', 8.5); c.setFillColor(GRAU); c.drawString(15 * mm, 9 * mm, 'Infoblatt von alpenexperte.de. Die Karte rechnet im Browser; Mond- und Planetenzeiten sind berechnet, freier Horizont angenommen.')
c.showPage(); c.save()
print('PDF ok', len(nm), 'Neumonde')
