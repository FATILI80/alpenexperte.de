#!/usr/bin/env python3
"""Sternenjagd für Kinder (druckbar) -> content/sternenhimmel/sternenjagd.html"""
import sys
sys.path.insert(0, 'routing')
from kern import seite, H2, P, BOX, UL, FIG

K = '<span style="display:inline-block;width:20px;height:20px;border:2px solid #14532d;border-radius:4px;vertical-align:middle;margin-right:8px;"></span>'
def aufgabe(nr, titel, text, extra=''):
    return (f'<div style="border:2px solid #14532d;border-radius:12px;padding:12px 16px;margin:12px 0;page-break-inside:avoid;background:#fff;">'
            f'<div style="font-weight:700;color:#14532d;font-size:1.05rem;">{K}{nr}. {titel}</div><div style="color:#1f2933;line-height:1.6;margin-top:4px;">{text}</div>{extra}</div>')
mond = ''.join('<span style="display:inline-block;width:46px;height:46px;border:2px solid #14532d;border-radius:50%;margin:6px 8px 0 0;"></span>' for _ in range(4))
strich = ''.join('<span style="display:inline-block;width:26px;height:26px;border:2px solid #14532d;border-radius:4px;margin:6px 6px 0 0;"></span>' for _ in range(10))
b = []
b.append('<style>@media print{header,nav,footer,button,.noprint,#sprache,.sprache-knopf{display:none!important}body{background:#fff!important}}</style>')
b.append(BOX('<strong>Für Kinder mit Erwachsenen.</strong> Warm anziehen, beim Erwachsenen bleiben und auf dem Weg bleiben. Nicht in den Wald leuchten und leise sein: Dort schlafen und fressen Tiere. Die Augen brauchen mindestens 15 Minuten, bis sie den Himmel richtig sehen.', '#fef9c3', '#a16207'))
b.append(H2('aufgaben', '🔭 Deine Aufgaben', 'Hake ab, was du gefunden hast. Nicht jede Nacht klappt alles.'))
b.append(aufgabe(1, 'Warte, bis die Augen sich gewöhnt haben', 'Schau mindestens 10 Minuten in den Himmel, ohne ein Handy-Display anzuschauen. Wie viele Sterne siehst du am Anfang? Und nach 10 Minuten?'))
b.append(aufgabe(2, 'Finde einen Stern, der nicht funkelt', 'Sterne funkeln, Planeten leuchten ruhig. Ein heller, ruhiger Punkt kann ein Planet sein. Auf der Sternenseite steht, welche Planeten heute zu sehen sind.'))
b.append(aufgabe(3, 'Finde den Großen Wagen und den Polarstern', 'Der Wagen hat sieben helle Sterne. Verlängere die hintere Kante des Kastens etwa fünfmal: Dort steht der Polarstern, immer im Norden.'))
b.append(aufgabe(4, 'Finde das große „W“', 'Die Kassiopeia ist ein „W“ aus fünf hellen Sternen, auf der anderen Seite des Polarsterns vom Großen Wagen aus gesehen.'))
b.append(aufgabe(5, 'Winter: Orion. Sommer: Sommerdreieck', 'Im Winter: Drei Sterne in einer Reihe, der Gürtel des Orion. Im Sommer: Wega, Deneb und Atair bilden ein großes Dreieck.'))
b.append(aufgabe(6, 'Zähle Sternschnuppen', 'Zähle 10 Minuten lang. Mach für jede Sternschnuppe ein Kreuz. Unter dunklem Himmel ist meistens mindestens eine in 10 Minuten zu sehen.', f'<div>{strich}</div>'))
b.append(aufgabe(7, 'Ein Licht, das wandert', 'Siehst du einen Punkt, der gleichmäßig über den Himmel zieht und nicht blinkt? Das ist ein Satellit oder die Raumstation ISS. Flugzeuge haben blinkende Lichter.'))
b.append(aufgabe(8, 'Finde das helle Band', 'In einer Nacht ohne Mond zieht die Milchstraße als schwach leuchtendes Band über den Himmel. Sie sieht aus wie ein feiner Nebel.'))
b.append(aufgabe(9, 'Zeichne den Mond', 'Wenn der Mond zu sehen ist: Male in den Kreis, welcher Teil hell ist.', f'<div>{mond}</div>'))
b.append(P('Datum: ______________________ &nbsp;&nbsp; Ich habe ______ von 9 Aufgaben geschafft.'))
b.append(P('<small class="noprint">Zum Ausdrucken: im Browser „Drucken“ wählen. <a href="/content/sternenhimmel/index.html">Zurück zur Sternenseite</a> · <a href="/downloads/sternenhimmel-infoblatt.pdf">Infoblatt für Erwachsene (PDF)</a></small>'))

seite('content/sternenhimmel/sternenjagd.html',
      'Sternenjagd für Kinder – Suchaufgaben zum Ausdrucken',
      '⭐ Sternenjagd für Kinder',
      'Neun Suchaufgaben für eine klare Nacht an der Oberen Firstalm: Sterne, Planeten, Sternschnuppen und der Mond. Zum Ausdrucken.',
      FIG('sternenhimmel-titel-1210.jpg', 'Sterne über einem verschneiten Hang auf der Oberen Firstalm', 'Foto: Aysel Özhan, Obere Firstalm, 8. Dezember 2026.'),
      [('aufgaben', '🔭 Aufgaben')],
      ''.join(b),
      'Sternenjagd für Kinder an der Oberen Firstalm: neun Suchaufgaben zum Ausdrucken, vom Großen Wagen bis zur Sternschnuppe.',
      'Sternenjagd', 'Weiter: <a href="/content/sternenhimmel/index.html">Sternenhimmel</a> · <a href="/content/sternenhimmel/sonne-licht.html">Sonne &amp; Licht</a>')

import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
