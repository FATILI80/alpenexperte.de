#!/usr/bin/env python3
"""Notfall-Kärtchen (A4 mit 8 Karten zum Ausschneiden, je 85,6 × 54 mm) -> downloads/notfall-kaertchen.pdf
Inhalt nach DAV/Bergwacht (Quellen auf /content/sicherheit/)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
W, H = A4; KW, KH = 85.6 * mm, 54 * mm; ROT = HexColor('#b91c1c'); TX = HexColor('#1f2933')
c = canvas.Canvas('downloads/notfall-kaertchen.pdf', pagesize=A4); c.setTitle('Notfall-Kärtchen – alpenexperte.de')
x0, y0 = (W - 2 * KW) / 2, (H - 4 * KH) / 2
for r in range(4):
    for s in range(2):
        x, y = x0 + s * KW, y0 + r * KH
        c.setStrokeColor(HexColor('#9ca3af')); c.setDash(2, 2); c.rect(x, y, KW, KH); c.setDash()
        c.setFillColor(ROT); c.rect(x, y + KH - 11 * mm, KW, 11 * mm, fill=1, stroke=0)
        c.setFillColor(HexColor('#ffffff')); c.setFont('Helvetica-Bold', 15); c.drawString(x + 4 * mm, y + KH - 8 * mm, 'NOTRUF 112')
        c.setFont('Helvetica', 7.5); c.drawRightString(x + KW - 4 * mm, y + KH - 7.5 * mm, 'Österreich Alpin: 140')
        c.setFillColor(TX); yy = y + KH - 16 * mm
        for t, b in [('Die fünf W:', True), ('Wer meldet (Rückrufnummer)? Was ist passiert?', False), ('Wo genau? Wie viele Verletzte? Welche Verletzungen?', False),
                     ('Kein Netz:', True), ('Handy aus/an, statt PIN gleich 112 wählen.', False),
                     ('Alpines Notsignal:', True), ('6× pro Minute Ruf/Licht, 1 Min. Pause, wiederholen.', False),
                     ('Antwort der Retter: 3× pro Minute.', False)]:
            c.setFont('Helvetica-Bold' if b else 'Helvetica', 7); c.drawString(x + 4 * mm, yy, t); yy -= 3.9 * mm
        c.setFont('Helvetica', 5.5); c.setFillColor(HexColor('#6b7280')); c.drawString(x + 4 * mm, y + 2.5 * mm, 'Quelle: DAV / Bergwacht · alpenexperte.de')
c.setFont('Helvetica', 8); c.setFillColor(TX); c.drawCentredString(W / 2, y0 - 8 * mm, 'Ohne Skalierung (100 %) drucken, entlang der Linien ausschneiden.')
c.showPage(); c.save(); print('Notfall-PDF ok')
