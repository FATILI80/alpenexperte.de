#!/usr/bin/env python3
"""Unterrichtsmaterial -> data/schule/*.docx, *.pdf, daten-*.csv und unterrichtspaket.zip. Alle Lösungen werden aus den Daten gerechnet.
Braucht python-docx, matplotlib und LibreOffice (soffice). Aufruf: python3 routing/schule_material_build.py"""
import csv, os, subprocess, zipfile, io, sys, glob, shutil
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
Z = 'data/schule'; os.makedirs(Z, exist_ok=True); STAND = '27. Dezember 2026'; GR = RGBColor(0x17, 0x35, 0x2a)
F = lambda x: float(x.replace(',', '.')); z = lambda x, d=1: f'{x:.{d}f}'.replace('.', ',').replace('-', '−'); M = lambda a: sum(a) / len(a)
lies = lambda n: list(csv.DictReader(open(f'data/schule-{n}.csv', encoding='utf-8-sig'), delimiter=';'))
DWD = 'Datenbasis: Deutscher Wetterdienst (DWD), Climate Data Center, CC BY 4.0'; LFU = 'Datenquelle: Bayerisches Landesamt für Umwelt, www.lfu.bayern.de, CC BY 4.0'
# ---------- Daten
S = [r for r in lies('schnee') if r['mittlere_schneehoehe_dez_maerz_cm']]; SW = lambda r: F(r['mittlere_schneehoehe_dez_maerz_cm']); A, B = S[:10], S[-10:]; ma, mb = M([SW(r) for r in A]), M([SW(r) for r in B]); sh, st = max(S, key=SW), min(S, key=SW)
med = lambda a: (sorted(a)[len(a) // 2 - 1] + sorted(a)[len(a) // 2]) / 2
V = lies('vorhersage'); D = [F(r['vorhersage_c']) - F(r['gemessen_c']) for r in V]
H = lies('hoehe'); see = [F(r['see_1100m_c']) for r in H]; gip = [F(r['gipfel_1625m_c']) for r in H]; df = [a - b for a, b in zip(see, gip)]; je = [x / 5.25 for x in df]; inv = [i for i, x in enumerate(df) if x < 0]; assert len(inv) == 1
nn = [x for i, x in enumerate(je) if i not in inv]
PF = {int(r['jahr']): float(r['tag_im_jahr']) for r in csv.DictReader(open('data/reihen/pflanzen-jahreswerte.csv', encoding='utf-8')) if r['ereignis'] == 'Löwenzahn blüht'}
JJ = sorted(PF); p1 = M([PF[j] for j in JJ if 1961 <= j <= 1990]); p2 = M([PF[j] for j in JJ if 1997 <= j <= 2026]); assert len([j for j in JJ if 1961 <= j <= 1990]) == len([j for j in JJ if 1997 <= j <= 2026]) == 30
xm, ym = M(JJ), M([PF[j] for j in JJ]); m = sum((j - xm) * (PF[j] - ym) for j in JJ) / sum((j - xm) ** 2 for j in JJ); t0 = ym - m * xm
open('data/schule-bluete.csv', 'w', encoding='utf-8-sig').write('jahr;tag_im_jahr\n' + ''.join(f'{j};{z(PF[j])}\n' for j in JJ))
import datetime as DT
dat = lambda n: (DT.date(2025, 1, 1) + DT.timedelta(round(n) - 1)).strftime('%-d. ') + ['', 'Januar', 'Februar', 'März', 'April', 'Mai', 'Juni'][(DT.date(2025, 1, 1) + DT.timedelta(round(n) - 1)).month]
# ---------- Bilder
plt.rcParams.update({'font.family': 'Liberation Sans', 'font.size': 11, 'axes.spines.top': False, 'axes.spines.right': False})
def bild(f, h=6.2):
    fig, ax = plt.subplots(figsize=(17 / 2.54, h / 2.54)); f(ax); fig.tight_layout(pad=.4); b = io.BytesIO(); fig.savefig(b, dpi=200); plt.close(fig); b.seek(0); return b
def b1(ax):
    ax.bar([int(r['winter'][:4]) for r in S], [SW(r) for r in S], color='#4a7f8c', width=.8); ax.set_ylabel('Schneehöhe (cm)'); ax.set_xlabel('Winter (Beginn)'); ax.set_xticks(range(1961, 2006, 5)); ax.yaxis.grid(True, color='#d5dbd2'); ax.set_axisbelow(True)
def b4(linie):
    def f(ax):
        ax.plot(JJ, [PF[j] for j in JJ], 'o', ms=4, color='#2f6b4f')
        if linie: ax.plot([JJ[0], JJ[-1]], [m * JJ[0] + t0, m * JJ[-1] + t0], color='#b4532a', lw=1.8)
        ax.set_ylabel('Tag im Jahr'); ax.set_xlabel('Jahr'); ax.yaxis.grid(True, color='#d5dbd2'); ax.set_axisbelow(True); ax.set_xticks(range(1950, 2031, 10))
    return f
# ---------- Word-Bausteine
def feld(p, code):
    for typ, txt in (('begin', None), (None, code), ('end', None)):
        r = p.add_run(); r.font.size = Pt(8.5)
        if typ: e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), typ)
        else: e = OxmlElement('w:instrText'); e.set(qn('xml:space'), 'preserve'); e.text = txt
        r._r.append(e)
class Blatt:
    def __init__(s, titel, kopf, quelle, schueler=False, ort='content/schule'):
        s.d = d = Document(); sec = d.sections[0]; sec.page_width, sec.page_height = Cm(21), Cm(29.7); sec.left_margin = sec.right_margin = Cm(2); sec.top_margin, sec.bottom_margin = Cm(1.8), Cm(1.7)
        n = d.styles['Normal']; n.font.name = 'Arial'; n.element.rPr.rFonts.set(qn('w:eastAsia'), 'Arial'); n.font.size = Pt(11); n.paragraph_format.space_after = Pt(5); n.paragraph_format.line_spacing = 1.12
        for i, g in ((1, 18), (2, 13)):
            h = d.styles[f'Heading {i}']; h.font.name = 'Arial'; h.element.rPr.rFonts.set(qn('w:asciiTheme'), 'Arial') if False else None; h.font.size = Pt(g); h.font.bold = True; h.font.color.rgb = GR; h.paragraph_format.space_before = Pt(0 if i == 1 else 11); h.paragraph_format.space_after = Pt(4); h.paragraph_format.keep_with_next = True
            rf = h.element.rPr.rFonts
            for a in list(rf.attrib): del rf.attrib[a]
            for a in ('ascii', 'hAnsi', 'cs', 'eastAsia'): rf.set(qn('w:' + a), 'Arial')
        d.core_properties.title = titel; d.core_properties.author = 'alpenexperte.de'; d.core_properties.language = 'de-DE'; d.core_properties.comments = 'CC BY 4.0'
        lang = OxmlElement('w:lang'); lang.set(qn('w:val'), 'de-DE'); n.element.get_or_add_rPr().append(lang)
        k = sec.header.paragraphs[0]; r = k.add_run(kopf); r.font.size = Pt(9); r.font.color.rgb = RGBColor(0x46, 0x58, 0x4c)
        f = sec.footer.paragraphs[0]; r = f.add_run(f'{quelle}; bearbeitet von alpenexperte.de. Material: alpenexperte.de/{ort}, CC BY 4.0, Stand {STAND}. Seite '); r.font.size = Pt(8.5); feld(f, 'PAGE')
        if schueler: s.p('Name: ______________________________     Klasse: __________     Datum: ______________')
        d.add_heading(titel, 1)
    def h(s, t): s.d.add_heading(t, 2)
    def p(s, t, stil=None, nach=None):
        p = s.d.add_paragraph(style=stil)
        for i, x in enumerate(t.split('**')): p.add_run(x).bold = bool(i % 2)
        if nach is not None: p.paragraph_format.space_after = Pt(nach)
        return p
    def liste(s, L, zahl=False):
        for i, x in enumerate(L, 1):
            p = s.p(f'{i}.\t{x}' if zahl else f'•\t{x}', nach=3); p.paragraph_format.left_indent = Cm(.8); p.paragraph_format.first_line_indent = Cm(-.8); p.paragraph_format.tab_stops.add_tab_stop(Cm(.8))
    def aufgabe(s, i, t, zeilen):
        p = s.p(f'**{i}.**\t{t}', nach=2); p.paragraph_format.left_indent = Cm(.8); p.paragraph_format.first_line_indent = Cm(-.8); p.paragraph_format.tab_stops.add_tab_stop(Cm(.8)); p.paragraph_format.keep_with_next = True
        for k in range(zeilen):
            q = s.d.add_paragraph(); q.paragraph_format.left_indent = Cm(.8); q.paragraph_format.space_after = Pt(0); q.paragraph_format.line_spacing = Pt(23); q.paragraph_format.keep_with_next = k < zeilen - 1
            b = OxmlElement('w:pBdr'); u = OxmlElement('w:bottom')
            for a, w in (('val', 'single'), ('sz', '4'), ('space', '1'), ('color', '9AA79C')): u.set(qn('w:' + a), w)
            bt = OxmlElement('w:between'); [bt.set(qn('w:' + a), w) for a, w in (('val', 'single'), ('sz', '4'), ('space', '1'), ('color', '9AA79C'))]
            b.append(u); b.append(bt); q._p.get_or_add_pPr().append(b)
        s.d.add_paragraph().paragraph_format.space_after = Pt(0) if zeilen else Pt(0)
    def tab(s, kopf, zeilen, breite=None, links=(0,)):
        t = s.d.add_table(rows=1, cols=len(kopf)); t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER
        def zelle(c, x, fett, i):
            c.text = ''; p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(1); p.paragraph_format.space_before = Pt(1)
            for k, y in enumerate(str(x).split('**')): r = p.add_run(y); r.bold = fett or bool(k % 2); r.font.size = Pt(10)
            if i not in links: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for i, x in enumerate(kopf):
            zelle(t.rows[0].cells[i], x, True, i); sh_ = OxmlElement('w:shd'); [sh_.set(qn('w:' + a), w) for a, w in (('val', 'clear'), ('color', 'auto'), ('fill', 'E1E9DE'))]; t.rows[0].cells[i]._tc.get_or_add_tcPr().append(sh_)
        e = OxmlElement('w:tblHeader'); e.set(qn('w:val'), 'true'); t.rows[0]._tr.get_or_add_trPr().append(e)
        for r in zeilen:
            row = t.add_row(); c_ = OxmlElement('w:cantSplit'); row._tr.get_or_add_trPr().append(c_)
            for i, x in enumerate(r): zelle(row.cells[i], x, False, i)
        if breite:
            t.autofit = False
            for i, w in enumerate(breite): t.columns[i].width = Cm(w)
            for r in t.rows:
                for i, w in enumerate(breite): r.cells[i].width = Cm(w)
        s.d.add_paragraph().paragraph_format.space_after = Pt(2)
    def img(s, b, alt):
        s.d.add_picture(b, width=Cm(17)); s.d.paragraphs[-1].paragraph_format.space_after = Pt(4); s.d.inline_shapes[-1]._inline.docPr.set('descr', alt)
    def ab(s, name): s.d.save(f'{Z}/{name}.docx')
def lehrer(nr, name, titel, quelle, blick, ziele, lehrplan, ablauf, diff, fehler, loesung, grenzen, zusatz=None):
    b = Blatt(titel, f'Lehrkräfte-Blatt {nr} · mit Lösungen', quelle); b.h('Auf einen Blick'); b.tab(['Punkt', 'Angabe'], blick, (4, 13), (0, 1)); b.h('Lernziele'); b.liste(ziele)
    b.h('Passt zum LehrplanPLUS'); b.tab(['Schulart, Klasse, Fach', 'Lernbereich'], lehrplan, (6, 11), (0, 1)); b.p('Eigene Zuordnung nach den Fachlehrplänen auf lehrplanplus.bayern.de, Stand Oktober 2026. Nicht vom ISB geprüft.', nach=2)
    b.h('Vorschlag für 45 Minuten'); b.tab(['Zeit', 'Phase', 'Was passiert'], ablauf, (2, 3.4, 11.6), (0, 1, 2)); b.h('Leichter und schwerer'); b.liste(diff); b.h('Typische Fehler'); b.liste(fehler); b.h('Lösungen'); b.liste(loesung, True)
    if zusatz: zusatz(b)
    b.h('Was die Daten nicht hergeben'); b.liste(grenzen); b.h('Rechte und Stand'); b.p(f'Kopieren, ändern und weitergeben ist erlaubt (CC BY 4.0). Bitte „alpenexperte.de“ und die Datenquelle in der Fußzeile stehen lassen und Änderungen kenntlich machen. Das Material ist mit Hilfe von KI entstanden, die Zahlen sind aus den Daten gerechnet. Es wurde noch nicht im Unterricht erprobt und nicht von Fachleuten geprüft.')
    b.ab(name)
# ================= 1 Schnee
b = Blatt('Wird der Schnee weniger?', 'Arbeitsblatt 1 · Mittelwert und Diagramm', DWD, True)
b.p('An der Schwarzenkopfhütte (1.336 m) am Spitzingsee wurde von 1961 bis 2006 jeden Tag die Schneehöhe abgelesen. Jeder Balken zeigt einen Winter: die mittlere Schneehöhe von Dezember bis März. Der Winter 1999/2000 fehlt.')
b.img(bild(b1), 'Säulendiagramm: mittlere Schneehöhe von Dezember bis März für die Winter 1961/62 bis 2005/06')
b.tab(['Erste zehn Winter', 'cm', 'Letzte zehn Winter', 'cm'], [[a['winter'], z(SW(a), 0), c['winter'], z(SW(c), 0)] for a, c in zip(A, B)], (4.5, 2.5, 4.5, 2.5), (0, 2))
b.aufgabe(1, 'Berechne den Mittelwert der ersten zehn und der letzten zehn Winter. Wie groß ist der Unterschied?', 3)
b.aufgabe(2, 'Suche im Diagramm den schneereichsten und den schneeärmsten Winter. Was fällt dir auf?', 2)
b.aufgabe(3, 'Jemand sagt: „Im Winter 1971/72 lag fast kein Schnee, also gab es damals schon den Klimawandel.“ Was antwortest du?', 3)
b.aufgabe(4, 'Die Reihe endet 2006, weil die Messstation auf einen anderen Berg umgezogen ist. Warum darf man die neuen Werte nicht einfach anhängen?', 3)
b.p('**Für Schnelle:** Bestimme zu beiden Gruppen auch den Median. Kommt das gleiche Ergebnis heraus?'); b.ab('1-schnee-arbeitsblatt')
lehrer(1, '1-schnee-lehrkraefte', 'Wird der Schnee weniger?', DWD, [['Klasse', 'ab 6, mit Median ab 7; in Geographie Klasse 10'], ['Dauer', '45 Minuten'], ['Vorwissen', 'Mittelwert berechnen, Säulendiagramm lesen'], ['Material', 'Arbeitsblatt, Taschenrechner; für die Tabellenkalkulation daten-1-schnee.csv'], ['Sozialform', 'Einzelarbeit, dann zu zweit vergleichen']],
 ['einen Mittelwert aus echten Messdaten berechnen und deuten', 'Wetter (ein Winter) und Klima (Jahrzehnte) unterscheiden', 'begründen, warum ein Umzug der Messstation eine Reihe unterbricht'],
 [['Gymnasium 6, Mathematik', 'M6 3 Prozentrechnung, Daten und Diagramme'], ['Gymnasium 7, Mathematik', 'M7 4 Kenngrößen von Daten (für den Median)'], ['Mittelschule 7, Mathematik', 'M7 6 Diagramme und statistische Kennwerte'], ['Gymnasium 10, Geographie', 'Geo10 1 Geographische Arbeitstechniken, Geo10 4 Klima im Wandel']],
 [['5 min', 'Einstieg', 'Frage an die Klasse: „Lag früher mehr Schnee?“ Vermutungen sammeln, noch nichts auflösen.'], ['5 min', 'Diagramm', 'Achsen gemeinsam lesen: Was zeigt ein Balken? Warum fehlt einer?'], ['20 min', 'Arbeit', 'Aufgaben 1 bis 4 allein, danach zu zweit vergleichen.'], ['10 min', 'Sicherung', 'Mittelwerte an die Tafel. Aufgabe 3 besprechen: Ein Winter ist Wetter.'], ['5 min', 'Rückblick', 'Vermutungen vom Anfang prüfen. Was zeigt die Reihe, was nicht?']],
 ['Leichter: nur je fünf Winter rechnen lassen oder die Summen vorgeben (' + z(sum(SW(r) for r in A), 0) + ' cm und ' + z(sum(SW(r) for r in B), 0) + ' cm).', 'Schwerer: Median dazu, oder alle Winter mit der CSV-Datei in der Tabellenkalkulation auswerten.'],
 ['Durch elf statt durch zehn geteilt, weil der fehlende Winter mitgezählt wird.', 'Aus dem Unterschied der Mittelwerte wird „jedes Jahr weniger“. Die Winter schwanken stark.'],
 [f'Erste zehn Winter: {z(ma)} cm. Letzte zehn: {z(mb)} cm. Unterschied: {z(ma - mb)} cm.', f'Am meisten lag {sh["winter"]} mit {z(SW(sh), 0)} cm, am wenigsten {st["winter"]} mit {z(SW(st), 0)} cm. Die Winter schwanken stark, auch direkt nebeneinander.', 'Ein einzelner Winter ist Wetter, kein Klima. Für Aussagen über das Klima nimmt man üblicherweise mindestens 30 Jahre.', 'Anderer Ort, andere Höhe, anderer Wind: Ein Sprung in der Reihe käme dann vom Umzug und nicht vom Klima.', f'Für Schnelle: Median {z(med([SW(r) for r in A]))} cm und {z(med([SW(r) for r in B]))} cm. Auch der Median ist in der zweiten Gruppe kleiner.'],
 ['Es ist eine einzige Station, sie steht nicht für die ganzen Alpen.', 'Die Reihe beginnt in den schneereichen 1960er-Jahren. Das macht den Rückgang größer.', 'Für die Zeit nach 2006 sagt sie nichts.'])
# ================= 2 Vorhersage
b = Blatt('Wie gut war die Wettervorhersage?', 'Arbeitsblatt 2 · Rechnen mit negativen Zahlen', 'Datenbasis: Deutscher Wetterdienst (Vorhersage MOSMIX) und Bayerisches Landesamt für Umwelt, www.lfu.bayern.de (Messung), beide CC BY 4.0', True)
b.p('Am 23. Dezember 2026 wurde die Temperatur für Heiligabend an der Brecherspitz (1.625 m) vorhergesagt, jeweils 24 Stunden vorher. Daneben steht, was die Messstation dann gemessen hat.')
b.tab(['Uhrzeit', 'Vorhersage (°C)', 'Gemessen (°C)', 'Fehler (°C)', 'Betrag (°C)'], [[r['uhrzeit'], z(F(r['vorhersage_c'])), z(F(r['gemessen_c'])), '', ''] for r in V], (3, 3.6, 3.6, 3.2, 3.2), (0,))
b.aufgabe(1, 'Berechne für jede Uhrzeit den Fehler: Vorhersage minus Messung. Trage ihn mit Vorzeichen in die Tabelle ein.', 0)
b.aufgabe(2, 'Trage den Betrag ein, also den Fehler ohne Minuszeichen. Berechne den Mittelwert der Beträge.', 2)
b.aufgabe(3, 'Berechne den Mittelwert der Fehler **mit** Vorzeichen. Was sagt er aus?', 3)
b.aufgabe(4, 'Um wie viel Uhr lag die Vorhersage am weitesten daneben?', 1)
b.aufgabe(5, 'Reicht dieser eine Tag, um zu sagen, ob die Vorhersage gut ist? Begründe.', 3)
b.p('**Für Schnelle:** Denk dir acht Fehler aus, bei denen der Mittelwert mit Vorzeichen 0 ist, der Mittelwert der Beträge aber 2.'); b.ab('2-vorhersage-arbeitsblatt'); gr = max(range(8), key=lambda i: abs(D[i]))
lehrer(2, '2-vorhersage-lehrkraefte', 'Wie gut war die Wettervorhersage?', 'Datenbasis: DWD (MOSMIX) und Bayerisches Landesamt für Umwelt, www.lfu.bayern.de, beide CC BY 4.0', [['Klasse', '6 und 7'], ['Dauer', '45 Minuten'], ['Vorwissen', 'Dezimalzahlen und negative Zahlen subtrahieren, Mittelwert'], ['Material', 'Arbeitsblatt; daten-2-vorhersage.csv'], ['Sozialform', 'Einzelarbeit, Partnerkontrolle der Tabelle']],
 ['Differenzen mit negativen Dezimalzahlen sicher berechnen', 'erklären, warum man für „wie weit daneben“ den Betrag braucht', 'erkennen, dass ein einzelner Tag für ein Urteil nicht reicht'],
 [['Gymnasium 6, Mathematik', 'M6 1.3 Addition und Subtraktion rationaler Zahlen; M6 3 Prozentrechnung, Daten und Diagramme'], ['Realschule 6, Mathematik', 'M6 1 Rationale Zahlen'], ['Mittelschule 7, Mathematik', 'M7 2 Rationale Zahlen – Rechenregeln; M7 6 Diagramme und statistische Kennwerte']],
 [['5 min', 'Einstieg', '„Wie oft stimmt der Wetterbericht?“ Schätzen lassen: Um wie viel Grad liegt er daneben?'], ['5 min', 'Beispiel', 'Eine Zeile gemeinsam: −1,7 − (−2,1) = 0,4. Auf dem Zahlenstrahl zeigen.'], ['20 min', 'Arbeit', 'Aufgaben 1 bis 4, Tabelle zu zweit kontrollieren.'], ['10 min', 'Sicherung', 'Warum sind beide Mittelwerte verschieden? Fehler nach oben und unten heben sich auf.'], ['5 min', 'Rückblick', 'Aufgabe 5: Wie viele Tage würdet ihr sammeln?']],
 ['Leichter: nur die vier Uhrzeiten 00, 06, 12 und 18 Uhr rechnen.', 'Schwerer: eine Woche lang selbst Vorhersage und Messwert am Schulort notieren und gleich auswerten.'],
 ['Messung minus Vorhersage gerechnet: Dann drehen sich alle Vorzeichen um.', 'Beim Abziehen einer negativen Zahl das Vorzeichen vergessen.'],
 ['Der Reihe nach: ' + ' · '.join(('+' if x > .04 else '') + z(x) for x in D) + ' °C.', f'{z(sum(map(abs, D)))} : 8 = rund {z(M(list(map(abs, D))))} °C.', f'{z(sum(D))} : 8 = rund +{z(M(D))} °C. Die Vorhersage war an diesem Tag im Schnitt zu warm.', f'Um {V[gr]["uhrzeit"]} mit {z(abs(D[gr]))} °C.', 'Nein. Ein Tag kann Zufall sein. Man braucht viele Tage mit verschiedenem Wetter.', 'Für Schnelle zum Beispiel: viermal +2 und viermal −2.'],
 ['Der Rechenpunkt der Vorhersage liegt auf 1.600 m, die Station auf 1.625 m. Das erklärt etwa 0,2 °C.', 'Die Messwerte sind ungeprüfte Rohdaten. Sonne auf dem Fühler kann einzelne Werte erhöhen.'])
# ================= 3 Höhe
b = Blatt('Wie viel kälter ist es oben?', 'Arbeitsblatt 3 · Temperatur und Höhe', LFU, True)
b.p('Der Spitzingsee liegt auf 1.100 m, die Messstation an der Brecherspitz auf 1.625 m. Das sind die Temperaturen an fünf Tagen im Dezember 2026, immer um 12 Uhr.')
b.tab(['Tag', 'See, 1.100 m (°C)', 'Berg, 1.625 m (°C)', 'Unterschied (°C)', 'je 100 m (°C)'], [[r['datum'], z(see[i]), z(gip[i]), '', ''] for i, r in enumerate(H)], (2.6, 3.7, 3.7, 3.5, 3.1), (0,))
b.aufgabe(1, 'Wie viele Meter liegt die Station am Berg höher als der See?', 1)
b.aufgabe(2, 'Berechne für jeden Tag den Unterschied (See minus Berg) und um wie viel Grad es je 100 Meter kälter wird. Runde auf zwei Stellen.', 0)
b.aufgabe(3, 'An einem Tag stimmt etwas nicht. An welchem? Was könnte die Ursache sein?', 3)
b.aufgabe(4, f'Die Obere Firstalm liegt auf 1.375 m. Schätze die Temperatur dort am {H[-1]["datum"]} um 12 Uhr.', 3)
b.aufgabe(5, 'Als Faustregel gelten 0,65 °C je 100 Meter. Passt das zu deinen Werten?', 2)
b.p(f'**Für Schnelle:** Wo läge am {H[-1]["datum"]} die Höhe, in der es genau 0 °C hat?'); b.ab('3-hoehe-arbeitsblatt'); alm = see[-1] - 2.75 * je[-1]; nul = 1100 + see[-1] / je[-1] * 100
lehrer(3, '3-hoehe-lehrkraefte', 'Wie viel kälter ist es oben?', LFU, [['Klasse', '6 bis 8'], ['Dauer', '45 Minuten'], ['Vorwissen', 'negative Zahlen, Dreisatz oder Proportionalität'], ['Material', 'Arbeitsblatt, Taschenrechner; daten-3-hoehe.csv'], ['Sozialform', 'Einzelarbeit, Aufgabe 3 zu zweit']],
 ['einen Zusammenhang „je 100 Meter“ berechnen und anwenden', 'einen Ausreißer finden und erklären (Inversion)', 'eine Faustregel an echten Werten prüfen'],
 [['Realschule 6, Mathematik', 'M6 1 Rationale Zahlen; M6 6 Direkte Proportionalität'], ['Gymnasium 6, Mathematik', 'M6 1.3 Addition und Subtraktion rationaler Zahlen'], ['Gymnasium 8, Mathematik', 'M8 2 Lineare Funktionen (mit Aufgabe für Schnelle)'], ['Mittelschule 7, Mathematik', 'M7 2 Rationale Zahlen – Rechenregeln']],
 [['5 min', 'Einstieg', '„Warum liegt oben noch Schnee, wenn es im Tal regnet?“ Ideen sammeln.'], ['5 min', 'Beispiel', 'Den ersten Tag gemeinsam rechnen: 2,2 − (−0,9) = 3,1; geteilt durch 5,25.'], ['20 min', 'Arbeit', 'Aufgaben 2 bis 5. Aufgabe 3 zu zweit besprechen.'], ['10 min', 'Sicherung', 'Skizze an die Tafel: kalte Luft im Tal, warme Luft darüber. Begriff Inversion.'], ['5 min', 'Rückblick', 'Was heißt das für die Kleidung beim Wandern?']],
 ['Leichter: den Teiler 5,25 vorgeben und eine Zeile vorrechnen.', 'Schwerer: die Nullgradgrenze berechnen oder den Zusammenhang als Geradengleichung schreiben.'],
 ['Durch 525 statt durch 5,25 geteilt: Das Ergebnis gilt dann je Meter.', 'Das negative Ergebnis am 22.12. für einen Rechenfehler halten und verbessern.'],
 ['1.625 − 1.100 = 525 m.', 'Unterschied: ' + ' · '.join(z(x) for x in df) + ' °C. Geteilt durch 5,25: ' + ' · '.join(z(x, 2) for x in je) + ' °C je 100 m.', f'Am {H[inv[0]]["datum"]} war es oben {z(-df[inv[0]])} °C wärmer als unten. Das heißt Inversion: Kalte Luft ist schwer und sammelt sich im Tal.', f'275 m über dem See: {z(see[-1])} − 2,75 · {z(je[-1], 2)} = rund {z(alm)} °C.', f'Ungefähr. Ohne den Tag mit Inversion sind es im Schnitt {z(M(nn), 2)} °C je 100 m. Die Faustregel ist ein Durchschnitt.', f'Für Schnelle: {z(see[-1])} : {z(je[-1], 2)} = rund {z(see[-1] / je[-1])}, also rund {round(nul / 10) * 10:,} m.'.replace(',0 m', ',0 m').replace(f'{round(nul / 10) * 10:,}', f'{round(nul / 10) * 10:,}'.replace(',', '.'))],
 ['Fünf Tage reichen nicht für eine allgemeine Regel.', 'Die Messwerte sind ungeprüfte Rohdaten. Sonne auf dem Fühler kann die Temperatur erhöhen.'])
# ================= 4 Blüte
b = Blatt('Kommt der Frühling früher?', 'Arbeitsblatt 4 · Trend mit der Tabellenkalkulation', DWD + ', phänologische Beobachtungen', True)
b.p('Seit 1951 notieren Beobachterinnen und Beobachter, wann der Löwenzahn blüht. Der Deutsche Wetterdienst sammelt die Meldungen. Das Bild zeigt den mittleren Tag im Jahr für die Täler im Umkreis von 30 km um die Obere Firstalm. Tag 1 ist der 1. Januar, Tag 100 ist der 10. April. Die Zahlen stehen in der Datei daten-4-bluete.csv.')
b.img(bild(b4(False), 6.6), 'Punktdiagramm: Beginn der Löwenzahnblüte als Tag im Jahr, 1951 bis 2026')
b.aufgabe(1, 'Beschreibe das Diagramm in zwei Sätzen: Was ist zu sehen, wie stark schwanken die Jahre?', 3)
b.aufgabe(2, 'Berechne mit der Tabellenkalkulation den Mittelwert für 1961 bis 1990 und für 1997 bis 2026. Rechne beide in ein Datum um (kein Schaltjahr).', 3)
b.aufgabe(3, 'Füge im Diagramm eine lineare Trendlinie mit Gleichung ein. Um wie viele Tage verschiebt sich die Blüte in zehn Jahren?', 3)
b.aufgabe(4, 'Was würde die Trendlinie für das Jahr 2100 vorhersagen? Warum ist diese Rechnung problematisch?', 4)
b.aufgabe(5, 'Nenne eine mögliche Ursache und einen Grund, warum die Daten allein sie nicht beweisen.', 4); b.ab('4-bluete-arbeitsblatt'); p21 = m * 2100 + t0
def zus(b): b.img(bild(b4(True), 5.6), 'Punktdiagramm der Löwenzahnblüte mit linearer Trendlinie')
lehrer(4, '4-bluete-lehrkraefte', 'Kommt der Frühling früher?', DWD + ', phänologische Beobachtungen', [['Klasse', 'ab 10; mit Vorgabe der Gleichung ab 8'], ['Dauer', '45 Minuten, mit Computerraum oder Tablets'], ['Vorwissen', 'Tabellenkalkulation, lineare Funktion'], ['Material', 'Arbeitsblatt, daten-4-bluete.csv (öffnet direkt in Excel oder LibreOffice)'], ['Sozialform', 'zu zweit am Gerät']],
 ['eine lange Messreihe mit der Tabellenkalkulation auswerten', 'die Steigung einer Trendlinie im Sachzusammenhang deuten', 'Trend, Vorhersage und Ursache auseinanderhalten'],
 [['Gymnasium 10, Geographie', 'Geo10 1 Geographische Arbeitstechniken; Geo10 4 Klima im Wandel'], ['Gymnasium 8, Mathematik', 'M8 2 Lineare Funktionen (Trendlinie vorgeben)']],
 [['5 min', 'Einstieg', 'Frage: „Wann blüht hier der Löwenzahn, und war das immer so?“'], ['5 min', 'Technik', 'CSV öffnen, Punktdiagramm einfügen, Achse „Tag im Jahr“ klären.'], ['20 min', 'Arbeit', 'Aufgaben 1 bis 4 zu zweit.'], ['10 min', 'Sicherung', 'Steigung deuten; Grenzen einer Verlängerung bis 2100 besprechen.'], ['5 min', 'Rückblick', 'Aufgabe 5: Zusammenhang und Ursache.']],
 ['Leichter: Gleichung vorgeben: y = ' + z(m, 3) + ' · x + ' + z(t0, 1) + '.', 'Schwerer: eine zweite Pflanze aus den Langzeitdaten auswerten. Dort sind zwölf Ereignisse enthalten.', 'Praktisch: den ersten Löwenzahn auf dem Schulgelände notieren und mit der Reihe vergleichen.'],
 ['Ein kleinerer Tag im Jahr heißt früher, nicht weniger.', 'Die Steigung gilt je Jahr. Für zehn Jahre mal zehn nehmen.', 'Datei öffnet in einer Spalte: Trennzeichen Semikolon wählen.'],
 ['Die Punkte liegen im Lauf der Zeit tiefer, die Blüte beginnt also früher. Zwischen einzelnen Jahren liegen oft zwei Wochen und mehr.', f'1961 bis 1990: Tag {z(p1)}, das ist etwa der {dat(p1)}. 1997 bis 2026: Tag {z(p2)}, etwa der {dat(p2)}. Unterschied: rund {z(p1 - p2, 0)} Tage.', f'Steigung {z(m, 3)} Tage je Jahr, also rund {z(-10 * m)} Tage früher in zehn Jahren.', f'Rechnung: Tag {z(p21, 0)}, etwa der {dat(p21)}. Problematisch, weil ein Trend nicht einfach geradeaus weiterläuft und 74 Jahre außerhalb der Daten liegen.', 'Mögliche Ursache: wärmere Spätwinter und Frühjahre. Die Reihe enthält aber nur Blühdaten. Für die Ursache braucht man auch Temperaturen und einen Vergleich mit anderen Einflüssen.'],
 ['Die Beobachtungsstellen liegen in den Tälern zwischen 480 und 790 m, nicht auf der Alm.', 'In den letzten Jahren stützt sich der Wert auf wenige Beobachter.', 'Zahl und Ort der Stellen haben sich geändert. Das ist rechnerisch ausgeglichen, aber nicht ganz zu beheben.'], zus)
# ---------- PDF, Daten, ZIP
subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', Z, *sorted(glob.glob(Z + '/*.docx'))], check=True, capture_output=True, timeout=300)
for i, n_ in enumerate(('schnee', 'vorhersage', 'hoehe', 'bluete'), 1): shutil.copy(f'data/schule-{n_}.csv', f'{Z}/daten-{i}-{n_}.csv')
open(Z + '/LIESMICH.txt', 'w', encoding='utf-8-sig').write(f'''Unterrichtspaket alpenexperte.de, Stand {STAND}

Vier Stunden mit echten Messdaten aus den Bergen am Spitzingsee.
Je Stunde: Arbeitsblatt und Lehrkräfte-Blatt mit Lösungen (PDF zum Drucken, Word zum Ändern) und die Daten als CSV.
CSV: Trennzeichen Semikolon, Dezimalkomma, Zeichensatz UTF-8. Öffnet direkt in Excel und LibreOffice.

Lizenz: CC BY 4.0, https://creativecommons.org/licenses/by/4.0/deed.de
Kopieren, ändern und weitergeben ist erlaubt. Nennen: alpenexperte.de und die Datenquelle aus der Fußzeile. Änderungen kenntlich machen.

Datenquellen:
Stunde 1 und 4: Deutscher Wetterdienst, Climate Data Center, CC BY 4.0
Stunde 2: Deutscher Wetterdienst (Vorhersage MOSMIX) und Bayerisches Landesamt für Umwelt, www.lfu.bayern.de, CC BY 4.0
Stunde 3: Bayerisches Landesamt für Umwelt, www.lfu.bayern.de, CC BY 4.0
Alle Daten sind bearbeitet: ausgewählt, gemittelt und gerundet.

Das Material ist mit Hilfe von KI entstanden, wurde noch nicht im Unterricht erprobt und nicht von Fachleuten oder vom ISB geprüft.
Fehler bitte melden: oezhanfatih@gmail.com
''')
with zipfile.ZipFile(Z + '/unterrichtspaket.zip', 'w', zipfile.ZIP_DEFLATED) as o:
    for f in sorted(glob.glob(Z + '/*')):
        if not f.endswith('.zip'): o.write(f, 'unterrichtspaket/' + os.path.basename(f))
print('Schnee', z(ma), z(mb), '| Blüte', z(p1), z(p2), z(m, 4), z(p21), '| Null', nul, '| ok')
