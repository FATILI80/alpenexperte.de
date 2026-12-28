"""QR-Codes für Schulseite und alle Werkzeuge: kurze Adressen /q/<name> (Weiterleitungen in vercel.json, damit gedruckte Codes nie sterben) und ein Druckblatt.
Aufruf: python3 routing/qr_build.py [Ausgabe-Ordner]   Braucht: segno, reportlab"""
import json, re, sys, os, unicodedata, segno
sys.path.insert(0, 'routing'); from werkzeug_liste import LISTE
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
AUS = sys.argv[1] if len(sys.argv) > 1 else '/tmp/qr'; os.makedirs(AUS, exist_ok=True)
def ohne(t): return re.sub(r'^[^0-9A-Za-zÄÖÜäöü]+', '', t).strip()
def kurz(t):
    t = ohne(t).lower()
    for a, b in (('ä', 'ae'), ('ö', 'oe'), ('ü', 'ue'), ('ß', 'ss')): t = t.replace(a, b)
    w = [x for x in re.sub(r'[^a-z0-9]+', ' ', t).split() if x not in ('der', 'die', 'das', 'an', 'auf', 'in', 'fuer', 'fuers', 'am', 'was', 'wie', 'wann', 'ist', 'hat', 'und', 'oder', 'eine', 'einer', 'heute', 'alle')]
    return '-'.join(w[:3])
Z = [('schule', 'Für Schulen', 'Vier Schätzfragen, vier fertige Stunden mit Lösungen', '/content/schule/index.html', ''), ('werkzeuge', 'Alle Werkzeuge', 'Wetter, Winter, Touren, Himmel auf einen Blick', '/content/werkzeuge/index.html', '')]
for g, n, s, u in LISTE: Z.append((kurz(n), ohne(n), ohne(s), u.replace('/content/winter/index.html#rechner', '/content/winter/index.html#huetten-heute') if 'Hütte hat' in n else u, ohne(g)))
assert len({z[0] for z in Z}) == len(Z), [z[0] for z in Z]
v = json.load(open('vercel.json', encoding='utf-8')); R = [r for r in v['redirects'] if not r['source'].startswith('/q/') and r['source'] not in ('/schule', '/werkzeuge', '/content/schule/:p*', '/content/eingang/schulen.html')]
v['redirects'] = [{'source': '/content/eingang/schulen.html', 'destination': '/content/schule/index.html', 'permanent': False}, {'source': '/schule', 'destination': '/content/schule/index.html', 'permanent': False}, {'source': '/werkzeuge', 'destination': '/content/werkzeuge/index.html', 'permanent': False}] + R + [{'source': '/q/' + k, 'destination': u, 'permanent': False} for k, n, s, u, g in Z]
open('vercel.json', 'w', encoding='utf-8').write(json.dumps(v, ensure_ascii=False, indent=2) + '\n')
def adr(k): return 'https://alpenexperte.de/' + (k if k in ('schule', 'werkzeuge') else 'q/' + k)
FO = '/usr/share/fonts/truetype/dejavu/'; pdfmetrics.registerFont(TTFont('N', FO + 'DejaVuSans.ttf')); pdfmetrics.registerFont(TTFont('F', FO + 'DejaVuSans-Bold.ttf'))
GR = (.09, .21, .165); W, H = A4
def qr(c, k, x, y, g):
    m = [list(r) for r in segno.make(adr(k), error='q', micro=False).matrix]; e = g / len(m); c.setFillColorRGB(0, 0, 0)
    for j, r in enumerate(m):
        i = 0
        while i < len(r):
            if r[i]:
                a = i
                while i < len(r) and r[i]: i += 1
                c.rect(x + a * e, y + g - (j + 1) * e, (i - a) * e + .01, e + .01, stroke=0, fill=1)
            else: i += 1
def umbruch(t, f, s, b):
    L, z = [], ''
    for w in t.split():
        if pdfmetrics.stringWidth((z + ' ' + w).strip(), f, s) <= b: z = (z + ' ' + w).strip()
        else: L.append(z); z = w
    return [l for l in L + [z] if l]
def fuss(c): c.setFillColorRGB(.3, .3, .3); c.setFont('N', 8); c.drawCentredString(W / 2, 9 * mm, 'alpenexperte.de · kostenlos, ohne Anmeldung')
def gross(c, k, titel, zeilen):
    c.setFillColorRGB(*GR); c.rect(0, H - 52 * mm, W, 52 * mm, stroke=0, fill=1); c.setFillColorRGB(1, 1, 1); c.setFont('F', 34); c.drawCentredString(W / 2, H - 34 * mm, titel)
    qr(c, k, W / 2 - 55 * mm, 108 * mm, 110 * mm); c.setFillColorRGB(*GR); c.setFont('F', 20); c.drawCentredString(W / 2, 92 * mm, adr(k).replace('https://', '')); c.setFont('N', 15)
    for i, z in enumerate(zeilen): c.drawCentredString(W / 2, (74 - i * 9) * mm, z)
    fuss(c); c.showPage()
S = ['Vier Schätzfragen aus den Bergen am Spitzingsee', 'Vier fertige Stunden mit echten Messwerten', 'Arbeitsblätter und Lösungen, kostenlos']
WZ = [f'{len(LISTE)} Werkzeuge für Spitzingsee und Obere Firstalm', 'Wetter, Lawinenlage, Hütten, Touren, Sternenhimmel', 'Direkt im Browser, ohne App']
c = canvas.Canvas(AUS + '/qr-schule-aushang.pdf', pagesize=A4); c.setTitle('QR-Code für Schulen'); gross(c, 'schule', 'Für Schulen', S); c.save()
c = canvas.Canvas(AUS + '/qr-werkzeuge.pdf', pagesize=A4); c.setTitle('QR-Codes aller Werkzeuge'); gross(c, 'werkzeuge', 'Alle Werkzeuge', WZ)
RA, SP, BR, HO = 12 * mm, 3, 62 * mm, 62 * mm; y0 = H - 30 * mm; T = Z[2:]; seiten = [T[i:i + 12] for i in range(0, len(T), 12)]
for n, t in enumerate(seiten):
    c.setFillColorRGB(*GR); c.setFont('F', 15); gs = list(dict.fromkeys(z[4] for z in t)); c.drawString(RA, H - 17 * mm, ' · '.join(gs)); c.setFont('N', 9); c.drawRightString(W - RA, H - 17 * mm, f'{n + 1} von {len(seiten)}')
    for i, (k, na, s, u, g) in enumerate(t):
        x = RA + (i % SP) * BR; y = y0 - (i // SP) * HO; qr(c, k, x + (BR - 34 * mm) / 2, y - 32 * mm, 34 * mm); c.setFillColorRGB(*GR); yy = y - 38 * mm
        for z in umbruch(na, 'F', 9.5, BR - 5 * mm)[:2]: c.setFont('F', 9.5); c.drawCentredString(x + BR / 2, yy, z); yy -= 4.3 * mm
        for z in umbruch(s, 'N', 7.5, BR - 6 * mm)[:3]: c.setFont('N', 7.5); c.drawCentredString(x + BR / 2, yy, z); yy -= 3.5 * mm
    fuss(c); c.showPage()
c.save()
for k, n in (('schule', 'qr-schule.png'), ('werkzeuge', 'qr-alle-werkzeuge.png')): segno.make(adr(k), error='q', micro=False).save(AUS + '/' + n, scale=24, border=4)
json.dump([[adr(z[0]), z[3], z[1]] for z in Z], open(AUS + '/liste.json', 'w', encoding='utf-8'), ensure_ascii=False); print('ok', len(Z), 'Codes,', len(seiten) + 1, 'Seiten')
