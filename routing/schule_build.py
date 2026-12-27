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
q = Q('Stand: 27. Dezember 2026.')
DWD = ('Deutscher Wetterdienst – Climate Data Center, Tageswerte Station 04617 (CC BY 4.0)', 'https://opendata.dwd.de/climate_environment/CDC/')
MOS = ('Deutscher Wetterdienst – Open Data, Vorhersage MOSMIX (CC BY 4.0)', 'https://opendata.dwd.de/')
LFU = ('Bayerisches Landesamt für Umwelt – Gewässerkundlicher Dienst (CC BY 4.0)', 'https://www.gkd.bayern.de/')
def TAFEL(kopf, zeilen):
    th = ''.join(f'<th style="text-align:{"left" if i == 0 else "right"};padding:7px 8px;background:#e8f5e9;color:#14532d;border-bottom:2px solid #2e7d32;">{k}</th>' for i, k in enumerate(kopf))
    tr = ''.join('<tr>' + ''.join(f'<td style="text-align:{"left" if i == 0 else "right"};padding:6px 8px;border-bottom:1px solid #e5e7eb;">{c}</td>' for i, c in enumerate(r)) + '</tr>' for r in zeilen)
    return f'<div style="overflow-x:auto;margin:8px 0 10px;"><table data-keine-karten style="width:100%;border-collapse:collapse;font-size:.95rem;color:#1f2933;font-variant-numeric:tabular-nums;"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'
OL = lambda a: '<ol style="line-height:1.7;color:#1f2933;padding-left:22px;">' + ''.join(f'<li>{i}</li>' for i in a) + '</ol>'
DL = lambda n, t: f'<p style="margin:4px 0 12px;"><a href="/data/schule-{n}.csv" download style="display:inline-block;background:#14532d;color:#fff;padding:10px 14px;border-radius:8px;text-decoration:none;font-weight:700;">{t}</a></p>'
import os.path
from kern import E
SM = '/data/schule/'; KB = lambda f: f'{max(1, round(os.path.getsize("data/schule/" + f) / 1024))} KB'
LP = [('1-schnee', 'Wird der Schnee weniger?', 'ab Klasse 6 · Mathematik, Geographie', 'Mittelwert, Diagramm, Wetter und Klima', 'daten-1-schnee.csv'), ('2-vorhersage', 'Wie gut war die Wettervorhersage?', 'Klasse 6 und 7 · Mathematik', 'negative Zahlen, Betrag, Mittelwert', 'daten-2-vorhersage.csv'), ('3-hoehe', 'Wie viel kälter ist es oben?', 'Klasse 6 bis 8 · Mathematik', 'Proportionalität, Ausreißer, Inversion', 'daten-3-hoehe.csv'), ('4-bluete', 'Kommt der Frühling früher?', 'ab Klasse 10 · Geographie, Mathematik', 'Trend mit der Tabellenkalkulation', 'daten-4-bluete.csv')]
d_ = lambda f, t: f'<a href="{SM}{f}" download style="padding:6px 0;font-weight:700">{t}</a>'
karte = lambda n, t, k, i, c: f'<div style="background:#f7f9f4;border:1px solid #b9c6b8;border-radius:6px;padding:16px 18px;color:#17352a;line-height:1.55"><h3 style="margin:0 0 4px;font-size:1.15rem;color:#17352a">{n[0]}. {t}</h3><p style="margin:0">{k}</p><p style="margin:0 0 6px">{i}</p><p style="display:flex;flex-wrap:wrap;gap:6px 18px;margin:0">{d_(n + "-arbeitsblatt.pdf", "Arbeitsblatt PDF")}{d_(n + "-arbeitsblatt.docx", "Arbeitsblatt Word")}{d_(n + "-lehrkraefte.pdf", "Lehrkräfte-Blatt PDF")}{d_(n + "-lehrkraefte.docx", "Lehrkräfte-Blatt Word")}{d_(c, "Daten CSV")}</p></div>'
LPT = [('Gymnasium 6, Mathematik', 'M6 1.3 und M6 3', '1, 2, 3', 'gymnasium/6/mathematik'), ('Gymnasium 7, Mathematik', 'M7 4 Kenngrößen von Daten', '1', 'gymnasium/7/mathematik'), ('Gymnasium 8, Mathematik', 'M8 2 Lineare Funktionen', '3, 4', 'gymnasium/8/mathematik'), ('Gymnasium 10, Geographie', 'Geo10 1 und Geo10 4 Klima im Wandel', '1, 4', 'gymnasium/10/geographie'), ('Realschule 6, Mathematik', 'M6 1 Rationale Zahlen, M6 6 Direkte Proportionalität', '2, 3', 'realschule/6/mathematik'), ('Mittelschule 7, Mathematik', 'M7 2 Rationale Zahlen, M7 6 Statistische Kennwerte', '1, 2, 3', 'mittelschule/7/mathematik/regelklasse')]
MAT = [BOX(f'<b>Vier fertige Stunden:</b> Arbeitsblätter, Lehrkräfte-Blätter mit Ablauf und Lösungen und die Daten dazu.<br><a href="{SM}unterrichtspaket.zip" download style="display:inline-block;background:#17352a;color:#fff;border-radius:6px;padding:13px 18px;font-weight:700;text-decoration:none;margin:8px 0">Alles laden (ZIP, {KB("unterrichtspaket.zip")})</a>'),
     H2('stunden', '🗂️ Die vier Stunden', 'Jede passt in 45 Minuten. PDF zum Drucken, Word zum Ändern.'), '<div style="display:grid;gap:12px;margin:14px 0">' + ''.join(karte(*x) for x in LP) + '</div>',
     H2('lehrplan', '📘 Passt zum LehrplanPLUS'), '<div style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:.95rem;color:#17352a"><thead><tr>' + ''.join(f'<th style="text-align:left;padding:9px 10px;border-bottom:2px solid #7f9384">{x}</th>' for x in ('Klasse', 'Lernbereich', 'Stunde')) + '</tr></thead><tbody>' + ''.join(f'<tr><td style="padding:9px 10px;border-bottom:1px solid #cfd8cc"><a href="https://www.lehrplanplus.bayern.de/fachlehrplan/{u}" target="_blank" rel="noopener">{k}</a></td><td style="padding:9px 10px;border-bottom:1px solid #cfd8cc">{l}</td><td style="padding:9px 10px;border-bottom:1px solid #cfd8cc">{n}</td></tr>' for k, l, n, u in LPT) + '</tbody></table></div>', P('<small>Eigene Zuordnung, Stand Oktober 2026, nicht vom ISB geprüft.</small>'),
     H2('duerfen', '✅ Was ist erlaubt?'), UL(['Kopieren, ändern und an Klassen, Kolleginnen und Kollegen weitergeben, auch über die Lernplattform der Schule (CC BY 4.0).', 'Dafür „alpenexperte.de“ und die Datenquelle in der Fußzeile stehen lassen und Änderungen kenntlich machen.', 'Eine Anmeldung ist nicht nötig, Namen oder Eingaben der Klasse werden nicht abgefragt.', 'Einzelheiten: <a href="/rechtliches/datennutzung.html">Nutzung der Daten und Materialien</a>']),
     BOX('<b>Bitte wissen:</b> Das Material ist mit Hilfe von KI entstanden, die Zahlen sind aus den Daten gerechnet. Es wurde noch nicht im Unterricht erprobt und nicht von Fachleuten geprüft. Rückmeldungen aus dem Unterricht sind willkommen.', '#fff7e0', '#a16207')]
b = []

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
          f'Am {H[inv[0]]["datum"]}: Oben war es {z(-df[inv[0]])} °C wärmer als unten. Das heißt Inversion. An den meisten Tagen ist es oben kälter. Kalte Luft ist schwer und sammelt sich im Tal.',
          f'275 m über dem See: {z(s[-1])} − 2,75 · {z(je[-1], 2)} = rund {z(alm)} °C.',
          f'Ungefähr. Ohne die Inversion sind es im Schnitt {z(M(norm), 2)} °C je 100 m. Die Faustregel ist ein Durchschnitt; jeder Tag ist etwas anders.']))]
MEHR = [H2('mehr', '🔍 Selbst weiterforschen'),
      UL(['Ist der Bergwald krank? <a href="/content/natur/index.html#waldkrank">Damals und heute verglichen</a>', 'Wann friert der Spitzingsee zu? <a href="/content/limnologie/index.html#eis">Aus Satellitenbildern abgelesen</a>', 'Wie dunkel ist die Nacht hier? <a href="/content/sternenhimmel/index.html#wie-dunkel">Und wie man das misst</a>', 'Eigenen Zeitraum aus einer Messreihe ausschneiden: <a href="/content/forschung/index.html#auszug">Datenauszug</a>']),
      UL(['Lange Reihen zum Rechnen, zum Beispiel Schneetage gegen Temperatur oder Blühtermine seit 1951: <a href="/content/klima/region.html#dateien">Langzeitdaten</a>', 'Alle Messreihen zum Herunterladen, mit Erklärung jeder Spalte: <a href="/content/methodik/index.html#spalten">Methodenseite</a>', 'Wo die Stationen stehen und was sich geändert hat: <a href="/content/methodik/index.html#stationen">Stationsblätter</a>', 'Fertige Grafiken über Jahrzehnte: <a href="/content/klima/index.html">Klima am Spitzing</a>']),
      P('Fehler gefunden oder eine Idee für eine Aufgabe? Schreib an <a href="mailto:oezhanfatih@gmail.com">oezhanfatih@gmail.com</a>.')]
from blick import CSS as BC, JS as BJ, KL, FRAGE, SVG, T
PF = {int(r['jahr']): float(r['tag_im_jahr']) for r in __import__('csv').DictReader(open('data/reihen/pflanzen-jahreswerte.csv', encoding='utf-8')) if r['ereignis'] == 'Löwenzahn blüht'}
alt_, neu_ = M([PF[j] for j in range(1961, 1991)]), M([PF[j] for j in range(1997, 2027)]); mA, mB = M([W(r) for r in A]), M([W(r) for r in B]); mf = M(list(map(abs, D)))
assert round(mA) == 122 or round(mA) == 121; assert round(alt_ - neu_) == 12 and 1 < mf < 1.5 and H[inv[0]]['datum'] == '22.12.'
def v_svg():
    y = lambda t: 100 - t * 28; x = lambda i: 44 + i * 43; o = ''.join(f'<line x1="40" x2="352" y1="{y(k)}" y2="{y(k)}" stroke="{"#8a9a90" if k == 0 else "#dfe6dd"}"/>' + T(34, y(k) + 4, str(k).replace('-', '−') + '°', 'end', 12) for k in (-2, -1, 0, 1, 2))
    for k, f in (('vorhersage_c', '#b4532a'), ('gemessen_c', '#1d5aa6')): o += '<path fill="none" stroke-width="3" stroke="' + f + '" d="M' + 'L'.join(f'{x(i)} {y(F(r[k])):.1f}' for i, r in enumerate(R)) + '"/>'
    return SVG(196, 'Vorhergesagte und gemessene Temperatur an Heiligabend', o + ''.join(T(x(i), 186, R[i]['uhrzeit'], 'middle', 12) for i in (0, 4)) + T(44, 16, 'Vorhersage', 'start', 13, 700, '#b4532a') + T(130, 16, 'gemessen', 'start', 13, 700, '#1d5aa6'))
berg = SVG(170, 'Am 22. Dezember mittags: See minus 1,3 Grad, Berg minus 0,5 Grad', '<path d="M0 170V148H120L250 40L290 78L320 58L360 100V170Z" fill="#c9d6c6"/><ellipse cx="62" cy="150" rx="46" ry="7" fill="#1d5aa6"/>' + T(62, 120, z(s[inv[0]]) + ' °C', 'middle', 20, 700) + T(62, 136, 'Spitzingsee, 1.100 m', 'middle', 12) + T(225, 20, z(g[inv[0]]) + ' °C', 'middle', 20, 700) + T(225, 36, 'Brecherspitz, 1.625 m', 'middle', 12))
def p_svg():
    x = lambda j: 44 + (j - 1951) * 4.1; y = lambda t: 180 - (t - 85) * 3.2; o = ''.join(f'<line x1="40" x2="354" y1="{y(k):.1f}" y2="{y(k):.1f}" stroke="#dfe6dd"/>' + T(36, y(k) + 4, n, 'end', 11) for k, n in ((91, '1.4.'), (105, '15.4.'), (121, '1.5.')))
    o += ''.join(f'<circle cx="{x(j):.1f}" cy="{y(t):.1f}" r="3" fill="#6f8f7d"/>' for j, t in PF.items()) + ''.join(f'<line x1="{x(a)}" x2="{x(c)}" y1="{y(m):.1f}" y2="{y(m):.1f}" stroke="#b4532a" stroke-width="3"/>' for a, c, m in ((1961, 1990, alt_), (1997, 2026, neu_)))
    return SVG(204, 'Beginn der Löwenzahnblüte 1951 bis 2026 mit zwei Mittelwerten', o + ''.join(T(x(j), 199, j, 'middle', 12) for j in (1960, 1980, 2000, 2020)))
FR = [FRAGE('Früher lagen hier im Winter rund 120 cm Schnee. Und um das Jahr 2000?', ['rund 75 cm', 'rund 100 cm', 'gleich viel'], 0, f'Im Schnitt waren es {z(mB, 0)} cm, verglichen mit den zehn Wintern ab 1961. Gemessen wurde an der Schwarzenkopfhütte (1.336 m). Die Winter schwanken aber stark, wie die Balken zeigen. 2006 endet die Reihe, weil die Station umgezogen ist.{q(*DWD)}', svg),
      FRAGE('Wie weit lag die Wettervorhersage für Heiligabend daneben?', ['weniger als ein halbes Grad', 'gut ein Grad', 'fünf Grad'], 1, f'Im Schnitt {z(mf)} °C, vorhergesagt am Tag davor für die Brecherspitz. Am Nachmittag waren es fast drei Grad.{q(*MOS)}{q(*LFU)}', v_svg()),
      FRAGE('Ein Wintertag, 12 Uhr mittags: Wo ist es wärmer?', ['unten am Spitzingsee', 'oben am Berg'], 1, f'So war es am 22. Dezember 2026. Kalte Luft ist schwer und sammelt sich im Tal. Darüber liegt dann die mildere Luft. Das heißt Inversion. An den meisten Tagen ist es oben kälter.{q(*LFU)}', berg),
      FRAGE('Der Löwenzahn blüht heute früher als vor 50 Jahren. Um wie viel?', ['3 Tage', '12 Tage', '30 Tage'], 1, f'Beobachtet wird das in den Tälern rundherum seit 1951. Die Striche zeigen den Durchschnitt für 1961 bis 1990 und für 1997 bis 2026.{q(*DWD)}', p_svg())]
b = [BC, '<style>.sm+.sm{margin-top:12px}</style>', *FR, '<h2 style="margin:34px 0 10px">Für den Unterricht</h2>',
     KL('Fertige Stunden zum Ausdrucken', 'Arbeitsblätter, Ablauf und Lösungen', ''.join(MAT), 'material'), KL('Drei Aufgaben zum Rechnen', 'direkt hier, mit Lösung', ''.join(b), 'aufgaben'), KL('Selbst weiterforschen', 'Bergwald, Eis, dunkle Nacht', ''.join(MEHR)), KL('Quellen', 'woher die Zahlen kommen', q.liste()), BJ]
if __name__ == '__main__':
    os.makedirs('routing/abgeschaltet', exist_ok=True)  # seit 28.12.2026 abgeschaltet
    seite('routing/abgeschaltet/schule.html', 'Unterrichtsmaterial Klima und Wetter: Arbeitsblätter mit Lösungen', 'Schätz mal', 'Vier Fragen aus den Bergen am Spitzingsee, auch für Schule und Unterricht. Erst schätzen, dann nachsehen.', '',
          [], ''.join(b),
          'Für Schulen: vier fertige Unterrichtsstunden mit echten Messdaten aus den Alpen: Arbeitsblätter als PDF und Word, Ablauf, Lösungen, Daten und Zuordnung zum LehrplanPLUS.', 'Schätz mal', '← <a href="/content/methodik/index.html">Methoden und Daten</a> · <a href="/content/klima/index.html">Klima am Spitzing</a>')
