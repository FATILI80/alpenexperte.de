#!/usr/bin/env python3
"""Bergwerk Hausham – Pechkohle zwischen Miesbach und Schliersee -> content/kultur_geschichte/bergbau-hausham.html"""
import sys
sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, BOX, UL, TAB

q = Q('Stand: 1. Dezember 2026.')
WIKI = ('Wikipedia (Spiegel dewiki.de) – Bergwerk Hausham', 'https://dewiki.de/Lexikon/Bergwerk_Hausham')
GEO = ('Geologica Bavarica 73 – Die oberbayerische Pechkohle (Bayer. Geologisches Landesamt 1975, PDF)', 'https://www.stmwi.bayern.de/fileadmin/user_upload/stmwi/Energie/Bodensch%C3%A4tze/1975-Die_oberbayerische_Peckkohle_Geologica_Bavarica_Nr_73.pdf')
BHW1884 = ('Heyrowski: Kohlenvorkommen und Kohlenbergbau in Oberbayern, Österr. Zeitschrift für Berg- und Hüttenwesen 1884 (PDF)', 'https://opac.geologie.ac.at/ais312/dokumente/BHW_1884_431.pdf')
AG1919 = ('Handbuch der deutschen Aktiengesellschaften 1919, Oberkohle (Uni Mannheim, PDF)', 'https://digi.bib.uni-mannheim.de/~jkamlah/Handbuch_dt_AG/Auflage_15-24/1006345701_191900231/pdf/1006345701_1203.pdf')
AG1933 = ('Handbuch der deutschen Aktiengesellschaften 1933, Oberkohle (Uni Mannheim, PDF)', 'https://digi.bib.uni-mannheim.de/~jkamlah/Handbuch_dt_AG_old/Auflage_25-45/1006345701_193300382/pdf/1006345701_0399.pdf')
AMMON = ('Ludwig von Ammon: Die oberbayerische Pechkohle (1909, PDF)', 'https://opac.geologie.ac.at/ais312/dokumente/Ammon_1909_Oberbayerische%20Pechkohle.pdf')

b = []
b.append(H2('kurz', '⛏️ Auf einen Blick'))
b.append(TAB(['', ''], [
    ('Betrieben von', 'Oberbayerische AG für Kohlenbergbau (Oberkohle AG)' + q(*WIKI)),
    ('Rohstoff', 'Pechkohle – die alttertiäre Molassekohle des Voralpenlands' + q(*AMMON)),
    ('Anfänge', '1860, im Südflügel der Lagerstätte' + q(*WIKI)),
    ('Letzte Förderung', '31. März 1966' + q(*WIKI)),
    ('Gesamtförderung', 'rund 25 Millionen Tonnen' + q(*WIKI)),
    ('Belegschaft 1953', '1.600 Menschen' + q(*WIKI)),
]))

b.append(H2('geschichte', '📜 Geschichte'))
b.append(P('Was heute „Bergwerk Hausham“ heißt, begann eigentlich in Miesbach: Dort lag das erste Werk, und auch die Direktion saß zunächst dort. Weil das Vorkommen in Miesbach gering war, wurde sie später nach Hausham verlegt.' + q(*WIKI)))
b.append(UL([
    '<b>1860</b> – erste Arbeiten im Südflügel der Haushamer Kohlelagerstätte.' + q(*WIKI),
    '<b>1869</b> – die Bahnlinie Miesbach–Hausham–Schliersee geht in Betrieb; damit kann die Kohle effektiv abtransportiert werden.' + q(*WIKI),
    '<b>1871</b> – Abteufen des ersten Schachts, zunächst bis zur Leitzach-Sohle; <b>1877/78</b> geht es auf 256 Meter hinunter.' + q(*WIKI),
    '<b>1884</b> – ein zeitgenössischer Bericht zählt in Hausham zwei abbauwürdige Flöze (Miesbach drei, Penzberg fünf).' + q(*BHW1884),
    '<b>1919</b> – drei Förderschächte mit 250, 514 und 715 m Tiefe, dazu eine Kohlenwäsche und ein eigenes Elektrizitätswerk.' + q(*AG1919),
    '<b>8./9. Januar 1921</b> – in rund 500 m Tiefe bricht in der Bremskammer 6 Ost der sechsten Tiefbausohle ein Schwelbrand aus; das gesamte Bergwerk wird evakuiert.' + q(*WIKI),
    '<b>1934–1935</b> – das Fördergerüst des nach Max von Klenze benannten Klenze-Schachts entsteht, geplant von den Architekten Fritz Schupp und Martin Kremmer.' + q(*WIKI),
    '<b>1953</b> – 1.600 Menschen arbeiten im Bergwerk.' + q(*WIKI),
    '<b>31. März 1966</b> – die letzte Kohle wird gefördert.' + q(*WIKI),
]))

b.append(H2('ende', '📉 Warum Schluss war'))
b.append(P('Nach dem Krieg investierten die oberbayerischen Gruben noch kräftig in moderne Technik. Gegen billigere Steinkohle und Heizöl kam die Pechkohle trotzdem nicht an. '
           'Auch eigene Wärmekraftwerke direkt neben den Zechen in Hausham, Penzberg und Peißenberg, die den Absatz sichern sollten, konnten die Entwicklung nicht aufhalten: '
           'Ab 1966 wurden die Bergwerke stillgelegt, die letzte Tonne oberbayerischer Pechkohle kam am 31. März 1971 in Peißenberg ans Tageslicht.' + q(*GEO)))

b.append(H2('heute', '👀 Was heute noch zu sehen ist'))
b.append(UL([
    '<b>Fördergerüst des Klenze-Schachts</b> – ist als Denkmal erhalten.' + q(*WIKI),
    '<b>Hunt an der B 307</b> – ein museal aufgestellter Förderwagen am Straßenrand.' + q(*WIKI),
    '<b>Bergehalde und Direktionsgebäude</b> – beide sind noch vorhanden; im Direktionsgebäude ist heute die Landfrauenschule.' + q(*WIKI),
]))
b.append(BOX('Mit dem Rad hin: Unsere Gravel-Tour <a href="/content/gravel/touren/f18.html">Miesbach &amp; Hausham</a> führt von der Oberen Firstalm nach Hausham.'))

b.append(H2('weiter', '🔗 Weiterlesen'))
b.append(UL(['Ausführliche Ortsgeschichte: Chronik Hausham, Band 1 – Ortsgeschichte und Bergwerksgeschichte (Gemeinde Hausham 2002, S. 181–373).' + q(*WIKI),
             'Wie die Bahn wegen der Kohle kam: <a href="/content/kultur_geschichte/index.html#verkehr">Bahn &amp; Wege</a>.',
             'Wie die Kohle entstand: <a href="/content/natur/index.html#zonen">Geologie des Mangfallgebirges</a>.']))
b.append(q.liste())

seite('content/kultur_geschichte/bergbau-hausham.html', 'Bergwerk Hausham: Pechkohle 1860–1966 – Geschichte & Fördergerüst',
      '⛏️ Bergwerk Hausham – Pechkohle zwischen Miesbach und Schliersee',
      'Über hundert Jahre förderten Bergleute in Hausham Pechkohle – bis zur letzten Schicht am 31. März 1966. Geschichte, Schächte, der Grubenbrand von 1921 und was heute noch zu sehen ist, mit Quellen.',
      '', [('kurz', 'Überblick'), ('geschichte', 'Geschichte'), ('ende', 'Das Ende'), ('heute', 'Heute'), ('quellen', 'Quellen')],
      ''.join(b),
      'Bergwerk Hausham: Pechkohle von 1860 bis 1966, Schächte bis 715 m, Grubenbrand 1921, 1.600 Bergleute, Klenze-Schacht und was heute zu sehen ist – mit Quellen.',
      '<a href="/content/kultur_geschichte/index.html">Kultur &amp; Geschichte</a> › Bergwerk Hausham',
      '← <a href="/content/kultur_geschichte/index.html">Kultur &amp; Geschichte</a> · <a href="/content/kultur_geschichte/spitzing-chronik.html">Chronik Spitzingsee</a>')
import affiliate_inject; affiliate_inject.main()
import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
