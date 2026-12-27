#!/usr/bin/env python3
"""Schulseite -> content/schule/index.html und data/schule-*.csv. Drei Aufgaben mit echten Messdaten; alle Lösungen werden hier gerechnet.
Eingaben: data/schule-schnee.csv (einmal aus den DWD-Tageswerten 04617 gerechnet), data/schule-vorhersage.csv, data/schule-hoehe.csv."""
import sys, os, csv
sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, BOX, UL
from methodik_daten import KLAPP
F = lambda x: float(x.replace(',', '.'))
z = lambda x, d=1: f'{x:.{d}f}'.replace('.', ',').replace('-', '−')
def lies(n): return list(csv.DictReader(open(f'data/schule-{n}.csv', encoding='utf-8-sig'), delimiter=';'))
M = lambda a: sum(a) / len(a)
q = Q('Stand: 25. Dezember 2026.')
DWD = ('Deutscher Wetterdienst – Climate Data Center, Tageswerte Station 04617 (CC BY 4.0)', 'https://opendata.dwd.de/climate_environment/CDC/')
MOS = ('Deutscher Wetterdienst – Open Data, Vorhersage MOSMIX (CC BY 4.0)', 'https://opendata.dwd.de/')
LFU = ('Bayerisches Landesamt für Umwelt – Gewässerkundlicher Dienst (CC BY 4.0)', 'https://www.gkd.bayern.de/')
def TAFEL(kopf, zeilen):
    th = ''.join(f'<th style="text-align:{"left" if i == 0 else "right"};padding:7px 8px;background:#e8f5e9;color:#14532d;border-bottom:2px solid #2e7d32;">{k}</th>' for i, k in enumerate(kopf))
    tr = ''.join('<tr>' + ''.join(f'<td style="text-align:{"left" if i == 0 else "right"};padding:6px 8px;border-bottom:1px solid #e5e7eb;">{c}</td>' for i, c in enumerate(r)) + '</tr>' for r in zeilen)
    return f'<div style="overflow-x:auto;margin:8px 0 10px;"><table data-keine-karten style="width:100%;border-collapse:collapse;font-size:.95rem;color:#1f2933;font-variant-numeric:tabular-nums;"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'
OL = lambda a: '<ol style="line-height:1.7;color:#1f2933;padding-left:22px;">' + ''.join(f'<li>{i}</li>' for i in a) + '</ol>'
DL = lambda n, t: f'<p style="margin:4px 0 12px;"><a href="/data/schule-{n}.csv" download style="display:inline-block;background:#14532d;color:#fff;padding:10px 14px;border-radius:8px;text-decoration:none;font-weight:700;">{t}</a></p>'
b = [BOX('<b>Für Lehrkräfte:</b> Drei Aufgaben mit echten Messwerten vom Spitzingsee, jede mit Lösung. Die Zahlen darfst du frei verwenden (CC BY 4.0, Quelle nennen). Die Aufgaben sind nicht mit dem Lehrplan abgeglichen und nicht von Fachleuten geprüft.', '#fef9c3', '#a16207')]

# ---------- 1 Schnee ----------
S = [r for r in lies('schnee')]
V = [r for r in S if r['mittlere_schneehoehe_dez_maerz_cm']]
W = lambda r: F(r['mittlere_schneehoehe_dez_maerz_cm'])
A, B = V[:10], V[-10:]
hoch, tief = max(V, key=W), min(V, key=W)
n = len(V); jahre = [int(r['winter'][:4]) for r in V]; st = sorted((W(V[j]) - W(V[i])) / (jahre[j] - jahre[i]) for i in range(n) for j in range(i + 1, n)); ts = st[len(st) // 2] * 10
Hm = max(W(r) for r in V); bw = 400 / len(S)
svg = '<svg viewBox="0 0 440 190" role="img" aria-label="Mittlere Schneehöhe Dezember bis März je Winter" style="width:100%;height:auto;display:block;background:#fff;border:1px solid #cbd5e1;border-radius:10px;">'
for v in (0, 50, 100, 150):
    y = 160 - v / 190 * 145; svg += f'<line x1="34" x2="434" y1="{y:.1f}" y2="{y:.1f}" stroke="#e5e7eb"/><text x="30" y="{y+4:.1f}" text-anchor="end" font-size="12" fill="#374151">{v}</text>'
for i, r in enumerate(S):
    if r['mittlere_schneehoehe_dez_maerz_cm']: h = W(r) / 190 * 145; svg += f'<rect x="{34 + i * bw + 1:.1f}" y="{160 - h:.1f}" width="{bw - 2:.1f}" height="{h:.1f}" rx="1.5" fill="#0369a1"><title>{r["winter"]}: {z(W(r), 0)} cm</title></rect>'
    if r['winter'][:4] in ('1961', '1971', '1981', '1991', '2001'): svg += f'<text x="{34 + i * bw + bw / 2:.1f}" y="178" text-anchor="middle" font-size="12" fill="#374151">{r["winter"][:4]}</text>'
svg += '</svg>'
b += [H2('schnee', '❄️ Aufgabe 1: Wird der Schnee weniger?', 'Mittelwert, Streuung und die Frage, was eine Messreihe wirklich beweist.'),
      P(f'An der Schwarzenkopfhütte (1.336 m) wurde von 1961 bis 2006 jeden Tag die Schneehöhe abgelesen, nur der Winter 1999/2000 fehlt.{q(*DWD)} Jeder Balken ist ein Winter: die mittlere Schneehöhe von Dezember bis März in Zentimetern.'), svg, '<div style="height:10px"></div>', DL('schnee', 'Alle Winter als Tabelle laden'),
      TAFEL(['Winter', 'Mittel (cm)', 'Winter', 'Mittel (cm)'], [[a['winter'], z(W(a), 0), c['winter'], z(W(c), 0)] for a, c in zip(A, B)]),
      P('<small>Links die ersten zehn Winter, rechts die letzten zehn mit Messwerten.</small>'),
      OL(['Berechne den Mittelwert der ersten zehn und der letzten zehn Winter. Wie groß ist der Unterschied?', 'Suche im Bild den schneereichsten und den schneeärmsten Winter. Was fällt auf?', 'Jemand sagt: „Im Winter 1971/72 lag fast kein Schnee, also gab es damals schon den Klimawandel.“ Was antwortest du?', 'Die Reihe endet 2006, weil die Station auf einen anderen Berg umgezogen ist. Warum darf man die neuen Werte nicht einfach anhängen?']),
      KLAPP('Lösung zu Aufgabe 1', OL([f'Erste zehn Winter: {z(M([W(r) for r in A]))} cm. Letzte zehn: {z(M([W(r) for r in B]))} cm. Unterschied: {z(M([W(r) for r in A]) - M([W(r) for r in B]))} cm.',
          f'Am meisten lag {hoch["winter"]} mit {z(W(hoch), 0)} cm, am wenigsten {tief["winter"]} mit {z(W(tief), 0)} cm. Die Winter schwanken stark, auch direkt nebeneinander.',
          'Ein einzelner Winter ist Wetter, kein Klima. Für eine Aussage über das Klima braucht man mindestens 30 Jahre.',
          'Anderer Ort, andere Höhe, anderer Wind: Ein Sprung in der Reihe käme dann vom Umzug und nicht vom Klima.'])
          + P(f'<b>Für Schnelle:</b> Über alle Winter gerechnet nimmt die Schneehöhe um rund {z(-ts, 0)} cm je Jahrzehnt ab. Der Unsicherheitsbereich ist groß (5 bis 24 cm), und die Reihe beginnt in den schneereichen 1960er-Jahren. Mehr dazu auf der <a href="/content/methodik/index.html#schnee">Methodenseite</a>.'))]

# ---------- 2 Vorhersage ----------
R = lies('vorhersage'); D = [F(r['vorhersage_c']) - F(r['gemessen_c']) for r in R]
gr = max(range(len(D)), key=lambda i: abs(D[i]))
b += [H2('vorhersage', '🎯 Aufgabe 2: Wie gut war die Wettervorhersage?', 'Differenzen mit negativen Zahlen, Betrag und Mittelwert.'),
      P(f'Am 23. Dezember 2026 wurde die Temperatur für Heiligabend an der Brecherspitz (1.625 m) vorhergesagt{q(*MOS)}, jeweils 24 Stunden vorher. Daneben steht, was die Station dann gemessen hat.{q(*LFU)}'),
      TAFEL(['Uhrzeit', 'Vorhersage (°C)', 'Gemessen (°C)'], [[r['uhrzeit'], z(F(r['vorhersage_c'])), z(F(r['gemessen_c']))] for r in R]), DL('vorhersage', 'Tabelle laden'),
      OL(['Berechne für jede Uhrzeit den Fehler: Vorhersage minus Messung.', 'Berechne den mittleren Fehler. Lass dafür alle Minuszeichen weg (Betrag).', 'Berechne jetzt den Mittelwert <b>mit</b> Vorzeichen. Was sagt er aus?', 'Wann lag die Vorhersage am weitesten daneben?', 'Reicht ein Tag, um zu sagen, ob die Vorhersage gut ist?']),
      KLAPP('Lösung zu Aufgabe 2', OL(['Der Reihe nach: ' + ' · '.join(('+' if x > 0.04 else '') + z(x) for x in D) + ' °C.',
          f'{z(sum(map(abs, D)))} : {len(D)} = rund {z(M(list(map(abs, D))))} °C.',
          f'Rund {"+" if M(D) > 0 else ""}{z(M(D))} °C. Die Vorhersage war an diesem Tag im Schnitt zu {"warm" if M(D) > 0 else "kalt"}.',
          f'Um {R[gr]["uhrzeit"]} mit {z(abs(D[gr]))} °C.',
          'Nein. Ein Tag kann Zufall sein. Gesammelt wird deshalb einen ganzen Winter lang, den <a href="/content/methodik/index.html#guete">aktuellen Stand</a> siehst du auf der Methodenseite.'])
          + P('<small>Der Rechenpunkt der Vorhersage liegt auf 1.600 m, die Station auf 1.625 m. Das erklärt etwa 0,2 °C.</small>'))]

# ---------- 3 Höhe ----------
H = lies('hoehe'); s = [F(r['see_1100m_c']) for r in H]; g = [F(r['gipfel_1625m_c']) for r in H]; df = [a - c for a, c in zip(s, g)]; je = [x / 5.25 for x in df]
inv = [i for i, x in enumerate(df) if x < 0]; norm = [je[i] for i in range(len(je)) if i not in inv]; alm = s[-1] - 2.75 * je[-1]
assert len(inv) == 1
b += [H2('hoehe', '🏔️ Aufgabe 3: Wie viel kälter ist es oben?', 'Proportionalität und eine Ausnahme, die jeder Bergsteiger kennt.'),
      P(f'Der Spitzingsee liegt auf 1.100 m, die Messstation Brecherspitz auf 1.625 m.{q(*LFU)} Das sind die Temperaturen an fünf Tagen im Dezember 2026, immer um 12 Uhr.'),
      TAFEL(['Tag', 'See (°C)', 'Gipfel (°C)'], [[r['datum'], z(s[i]), z(g[i])] for i, r in enumerate(H)]), DL('hoehe', 'Tabelle laden'),
      OL(['Wie groß ist der Höhenunterschied?', 'Berechne für jeden Tag, um wie viel Grad es je 100 Meter kälter wird.', 'An einem Tag stimmt etwas nicht. An welchem, und wie heißt diese Wetterlage?', f'Die Obere Firstalm liegt auf 1.375 m. Schätze die Temperatur dort am {H[-1]["datum"]} um 12 Uhr.', 'Als Faustregel gelten 0,65 °C je 100 Meter. Passt das zu deinen Werten?']),
      KLAPP('Lösung zu Aufgabe 3', OL(['525 m.', 'Unterschied geteilt durch 5,25: ' + ' · '.join(z(x, 2) for x in je) + ' °C je 100 m. Ein Minus heißt: Oben war es wärmer.',
          f'Am {H[inv[0]]["datum"]}: Oben war es {z(-df[inv[0]])} °C wärmer als unten. Das heißt Inversion. Kalte Luft ist schwer und sammelt sich im Tal.',
          f'275 m über dem See: {z(s[-1])} − 2,75 · {z(je[-1], 2)} = rund {z(alm)} °C.',
          f'Ungefähr. Ohne die Inversion sind es im Schnitt {z(M(norm), 2)} °C je 100 m. Die Faustregel ist ein Durchschnitt; jeder Tag ist etwas anders.']))]
b += [H2('mehr', '🔍 Selbst weiterforschen'),
      UL(['Lange Reihen zum Rechnen, zum Beispiel Schneetage gegen Temperatur oder Blühtermine seit 1951: <a href="/content/klima/region.html#dateien">Langzeitdaten</a>', 'Alle Messreihen zum Herunterladen, mit Erklärung jeder Spalte: <a href="/content/methodik/index.html#spalten">Methodenseite</a>', 'Wo die Stationen stehen und was sich geändert hat: <a href="/content/methodik/index.html#stationen">Stationsblätter</a>', 'Fertige Grafiken über Jahrzehnte: <a href="/content/klima/index.html">Klima am Spitzing</a>']),
      P('Fehler gefunden oder eine Idee für eine Aufgabe? Schreib an <a href="mailto:oezhanfatih@gmail.com">oezhanfatih@gmail.com</a>.'), q.liste()]
if __name__ == '__main__':
    os.makedirs('content/schule', exist_ok=True)
    seite('content/schule/index.html', 'Rechnen mit echten Bergdaten: drei Aufgaben für die Schule', '🎒 Rechnen mit echten Bergdaten', 'Drei Aufgaben für die Schule mit Messwerten vom Spitzingsee: Schnee, Wettervorhersage und Temperatur am Berg. Mit Lösungen.', '',
          [('schnee', 'Schnee'), ('vorhersage', 'Vorhersage'), ('hoehe', 'Höhe'), ('mehr', 'Mehr Daten'), ('quellen', 'Quellen')], ''.join(b),
          'Drei Aufgaben für die Schule mit echten Messwerten vom Spitzingsee: Wird der Schnee weniger? Wie gut war die Vorhersage? Wie viel kälter ist es oben? Mit Lösungen und Tabellen.', 'Für Schulen', '← <a href="/content/methodik/index.html">Methoden und Daten</a> · <a href="/content/klima/index.html">Klima am Spitzing</a>')
