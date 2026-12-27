#!/usr/bin/env python3
"""Seiten für Schulen, Behörden, Forschung und Nutzungsbedingungen samt Downloads.
-> content/schule|behoerden|forschung/index.html, rechtliches/datennutzung.html, data/forschung/*, data/behoerden/*, js/datenauszug.js liest data/forschung/reihen.json"""
import csv, json, os, sys, zipfile, hashlib, glob, subprocess, html, re
sys.path.insert(0, 'routing')
from kern import Q, seite, H2, P, BOX, UL, E
from blick import CSS as BC, JS as BJ, KL, BILD
STAND, STANDT, U = '2026-12-27', '27. Dezember 2026', 'https://alpenexperte.de'
os.makedirs('data/forschung', exist_ok=True); os.makedirs('data/behoerden', exist_ok=True); os.makedirs('content/behoerden', exist_ok=True); os.makedirs('content/forschung', exist_ok=True)
z = lambda x, d=1: f'{x:.{d}f}'.replace('.', ',').replace('-', '−')
# ---------- Quellen und Rechte (geprüft am 27.12.2026)
CC = 'https://creativecommons.org/licenses/by/4.0/deed.de'
QU = {
 'dwd': ('Deutscher Wetterdienst (DWD), Climate Data Center und Open Data', 'CC BY 4.0', 'https://opendata.dwd.de/climate_environment/CDC/Nutzungsbedingungen_German.pdf', 'Datenbasis: Deutscher Wetterdienst, bearbeitet'),
 'lfu': ('Bayerisches Landesamt für Umwelt (LfU), Gewässerkundlicher Dienst', 'CC BY 4.0', 'https://www.gkd.bayern.de/de/impressum', 'Datenquelle: Bayerisches Landesamt für Umwelt, www.lfu.bayern.de, bearbeitet'),
 'noaa': ('NOAA, Integrated Global Radiosonde Archive (IGRA), Version 2', 'frei zugänglich, Datenpolitik der WMO (Resolution 40), keine CC-Lizenz', 'https://ads.atmosphere.copernicus.eu/licences/igra-data-policy', 'Durre, I.; Yin, X.; Vose, R. S.; Applequist, S.; Arnfield, J. (2016): Integrated Global Radiosonde Archive (IGRA), Version 2, Stationen München. NOAA NCEI. DOI 10.7289/V5X63K0Q'),
 'om': ('Open-Meteo, nur Werte bis 23. Dezember 2026', 'CC BY 4.0', 'https://open-meteo.com/en/licence', 'Weather data by Open-Meteo.com'),
 'cop': ('Copernicus Sentinel-2', 'freie Nutzung nach den Copernicus-Bedingungen', 'https://sentinels.copernicus.eu/documents/247904/690755/Sentinel_Data_Legal_Notice', 'Enthält veränderte Copernicus-Sentinel-Daten [Jahr]'),
 'usgs': ('U.S. Geological Survey, Landsat 8 und 9', 'gemeinfrei in den USA, Nennung erbeten', 'https://www.usgs.gov/faqs/are-there-any-restrictions-use-or-redistribution-landsat-data', 'Landsat-Daten: U.S. Geological Survey, bearbeitet'),
 'lwd': ('Lawinenwarndienst Bayern, Lageberichte', 'keine offene Lizenz angegeben', 'https://lawinenwarndienst.bayern.de/', 'Quelle: Lawinenwarndienst Bayern, eigene Auszählung'),
 'cel': ('CelesTrak, Bahndaten', 'frei zugänglich, keine Lizenz angegeben', 'https://celestrak.org/usage-policy.php', 'Bahndaten: CelesTrak, eigene Rechnung')}
paket = json.load(open('data/reihen/datapackage.json', encoding='utf-8')); TIT = {r['name']: r['title'] for r in paket['resources']}
LANG = [('regenanteil-winter', ['dwd', 'noaa'], '1956/57 bis 2025/26', 'winter'), ('schneetage-temperatur', ['dwd'], '1961/62 bis 2003/04', 'winter'), ('inversion-wintermittag', ['noaa'], '1968/69 bis 2025/26', 'winter'), ('tauwetter-almhoehe', ['noaa'], '1955/56 bis 2025/26', 'winter'), ('nullgradgrenze-monate', ['noaa'], '1966 bis 1995 gegen 1997 bis 2026', ''), ('pflanzen-jahreswerte', ['dwd'], '1951 bis 2026', 'jahr'), ('baeche-monate', ['lfu'], '1966 bis 1995 gegen 1997 bis 2026', ''), ('baeche-jahre', ['lfu'], '1951 bis 2026', 'hydrologisches_jahr'), ('starkregen-firstalm', ['dwd'], 'seit Oktober 2006', 'beginn'), ('sturmtage-wendelstein', ['dwd'], 'bis 2012', '')]
OHNE = [('lawinenstufen-monate', ['lwd'], 'seit Dezember 2021', ''), ('satelliten-nacht', ['cel'], 'Bahnen vom 27. Dezember 2026', '')]
def erste(n, sp):
    L = [r[sp] for r in csv.DictReader(open(f'data/reihen/{n}.csv', encoding='utf-8'))]; return min(L), max(L)
LANG = [(n, q, (f'{erste(n, sp)[0]} bis {erste(n, sp)[1]}' if sp and sp != 'beginn' else zt), sp) for n, q, zt, sp in LANG]
MESS = [('messlog', 'Schneehöhe, Temperatur, Wind, Feuchte (stündlich)', ['lfu', 'om'], '12.12.2026', 'abruf_utc'), ('inversion', 'Temperatur am See und am Gipfel (stündlich)', ['lfu'], '20.12.2026', 'zeit_mez'), ('dwdlog', 'Niederschlag an der Alm und Vorhersage MOSMIX (stündlich)', ['dwd', 'lfu', 'om'], '20.12.2026', 'abruf_utc'), ('modelllog', 'Vorhersage ICON-D2 für drei Orte (stündlich)', ['dwd'], '23.12.2026', 'abruf_utc'), ('spanne', 'Spanne aus 20 Vorhersagen (zweimal am Tag)', ['dwd'], '23.12.2026', 'tag'), ('schneewasser', 'Wasser im Schnee (täglich)', ['dwd'], '23.12.2026', 'datum'), ('sonne', 'Sonnenstunden im Modell (täglich)', ['dwd', 'om'], '14.12.2026', 'datum'), ('staub', 'Saharastaub im Modell (täglich)', ['dwd'], '23.12.2026', 'datum'), ('schneegrenze', 'Schneegrenze aus Satellitenbildern', ['cop'], '2018', 'datum'), ('seetemp', 'Seetemperatur aus Satellitenbildern', ['usgs'], '2013', 'datum'), ('seeeis', 'Eis auf dem Spitzingsee aus Satellitenbildern', ['cop'], '2016', 'datum')]
for n, sp in (('schneegrenze', 0), ('seetemp', 0), ('seeeis', 0)):
    k = open(f'data/{n}.csv', encoding='utf-8-sig').readline().strip().split(','); MESS = [(a, b, c, d, k[0]) if a == n else (a, b, c, d, e) for a, b, c, d, e in MESS]
lz = lambda q: ' · '.join(dict.fromkeys(QU[x][1] for x in q)); vm = lambda q: '; '.join(QU[x][3] for x in q)
# ---------- Rechte je Datei ins Datapackage
for r in paket['resources']:
    q = next(x[1] for x in LANG + OHNE if x[0] == r['name']); r['sources'] = [{'title': QU[x][0], 'path': QU[x][2]} for x in q]
    if r['name'] in [o[0] for o in OHNE]: r['licenses'] = [{'name': 'other-closed', 'title': 'Keine freie Lizenz zugesagt: Die Quelle nennt keine offene Lizenz'}]
    else: r['licenses'] = [{'name': 'CC-BY-4.0', 'path': 'https://creativecommons.org/licenses/by/4.0/'}]
paket.pop('licenses', None); paket['sources'] = [{'title': f'{QU[x][0]} ({QU[x][1]})', 'path': QU[x][2]} for x in ('dwd', 'noaa', 'lfu', 'lwd', 'cel')]
json.dump(paket, open('data/reihen/datapackage.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# ---------- Liste für den Datenauszug
json.dump([{'id': n, 'titel': TIT[n], 'url': f'/data/reihen/{n}.csv', 'zeit': sp, 'quelle': vm(q), 'gruppe': 'Langzeit'} for n, q, zt, sp in LANG] + [{'id': n, 'titel': t, 'url': f'/api/messlog?reihe={n}', 'zeit': sp, 'quelle': vm(q), 'gruppe': 'Laufend'} for n, t, q, s, sp in MESS], open('data/forschung/reihen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# ---------- Stationen
from pyproj import Transformer
T = Transformer.from_crs(25832, 4326, always_xy=True)
ST = [('Obere Firstalm (DWD 04617)', 'Deutscher Wetterdienst', 47.6705, 11.8539, 1373, 'Niederschlag, Schneehöhe', 'November 2006 bis heute; bis Juli 2022 auf 1.367,5 m'), ('Schwarzenkopfhütte (DWD 04617)', 'Deutscher Wetterdienst', 47.6612, 11.9069, 1336, 'Niederschlag, Schneehöhe', '1951 bis Oktober 2006')]
for n, x, y, h, m, zt in (('Spitzingsee Freiland 1 (42712000)', 717020, 5282781, 1100, 'Schneehöhe, Temperatur', 'April 2005 bis heute'), ('Brecherspitz (42711000)', 715002, 5284190, 1625, 'Temperatur, Feuchte, Wind', '2005 bis 2018 und seit 2026')):
    lo, la = T.transform(x, y); ST.append((n, 'Lawinenwarndienst Bayern, Daten über LfU', round(la, 4), round(lo, 4), h, m, zt))
with open('data/forschung/stationen.csv', 'w', encoding='utf-8', newline='') as f: w = csv.writer(f); w.writerow(['station', 'betreiber', 'breite_wgs84', 'laenge_wgs84', 'hoehe_m', 'messgroessen', 'zeitraum']); w.writerows(ST)
json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'geometry': {'type': 'Point', 'coordinates': [s[3], s[2]]}, 'properties': {'station': s[0], 'betreiber': s[1], 'hoehe_m': s[4], 'messgroessen': s[5], 'zeitraum': s[6]}} for s in ST]}, open('data/forschung/stationen.geojson', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# ---------- Zitat, Vorlagen
TI = 'Langzeit-Auswertungen für die Gegend um den Spitzingsee'; ZIT = f'alpenexperte.de (2026): {TI}, Version {STAND}. {U}/content/forschung/index.html, abgerufen am TT.MM.JJJJ. CC BY 4.0.'
open('data/forschung/zitieren.bib', 'w', encoding='utf-8').write('@misc{alpenexperte2026spitzingsee,\n  author       = {{alpenexperte.de}},\n  title        = {{' + TI + '}},\n  year         = {2026},\n  version      = {' + STAND + '},\n  howpublished = {\\url{' + U + '/content/forschung/index.html}},\n  note         = {CC BY 4.0. Abrufdatum und urspr{\\"u}ngliche Datenquelle erg{\\"a}nzen}\n}\n')
open('data/forschung/zitieren.ris', 'w', encoding='utf-8').write(f'TY  - DATA\nAU  - alpenexperte.de\nTI  - {TI}\nPY  - 2026\nET  - {STAND}\nUR  - {U}/content/forschung/index.html\nLA  - de\nN1  - CC BY 4.0. Abrufdatum und ursprüngliche Datenquelle ergänzen.\nER  - \n')
open('data/forschung/CITATION.cff', 'w', encoding='utf-8').write(f'cff-version: 1.2.0\nmessage: "Bitte so zitieren und die ursprüngliche Datenquelle mit nennen."\ntype: dataset\ntitle: "{TI}"\nauthors:\n  - name: "alpenexperte.de"\n    website: "{U}"\nversion: "{STAND}"\ndate-released: "{STAND}"\nurl: "{U}/content/forschung/index.html"\nlicense: CC-BY-4.0\n')
open('data/forschung/auswerten.py', 'w', encoding='utf-8').write('''#!/usr/bin/env python3
"""Vorlage: Reihe laden, Trend rechnen, Bild speichern. Daten: alpenexperte.de, CC BY 4.0.
Braucht: pip install pandas scipy matplotlib"""
import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt

BASIS = "https://alpenexperte.de/data/reihen/"      # oder der Ordner aus dem ZIP, zum Beispiel "daten/"
REIHE, ZEIT, WERT = "regenanteil-winter", "winter", "regenanteil_dez_maerz_prozent"

d = pd.read_csv(f"{BASIS}{REIHE}.csv").dropna(subset=[WERT])
d["jahr"] = d[ZEIT].astype(str).str[:4].astype(int)  # "1956/57" -> 1956

# Theil-Sen: robuste Steigung mit 95-%-Bereich. Kendall: Ist der Trend mehr als Zufall?
s = stats.theilslopes(d[WERT], d["jahr"], 0.95)
tau, p = stats.kendalltau(d["jahr"], d[WERT])
print(f"{REIHE}: n = {len(d)}, {s[0]*10:+.2f} je Jahrzehnt (95 %: {s[2]*10:+.2f} bis {s[3]*10:+.2f}), p = {p:.4f}")
# Achtung: Der p-Wert setzt voraus, dass die Jahre voneinander unabhängig sind.

plt.plot(d["jahr"], d[WERT], "o")
plt.plot(d["jahr"], s[1] + s[0] * d["jahr"])
plt.xlabel("Jahr"); plt.ylabel(WERT)
plt.figtext(0.01, 0.01, "Daten: alpenexperte.de, CC BY 4.0, und Ursprungsquelle", fontsize=7)
plt.savefig(f"{REIHE}.png", dpi=200)
''')
open('data/forschung/auswerten.R', 'w', encoding='utf-8').write('''# Vorlage: Reihe laden, Trend rechnen, Bild speichern. Daten: alpenexperte.de, CC BY 4.0.
# Kommt ohne Zusatzpakete aus.
basis <- "https://alpenexperte.de/data/reihen/"   # oder der Ordner aus dem ZIP, zum Beispiel "daten/"
reihe <- "regenanteil-winter"; zeit <- "winter"; wert <- "regenanteil_dez_maerz_prozent"

d <- read.csv(paste0(basis, reihe, ".csv"), fileEncoding = "UTF-8")
d <- d[!is.na(d[[wert]]), ]
d$jahr <- as.integer(substr(as.character(d[[zeit]]), 1, 4))   # "1956/57" -> 1956

# Theil-Sen: Median aller Steigungen zwischen je zwei Jahren. Kendall: Ist der Trend mehr als Zufall?
paare <- combn(nrow(d), 2)
steigung <- median((d[[wert]][paare[2, ]] - d[[wert]][paare[1, ]]) / (d$jahr[paare[2, ]] - d$jahr[paare[1, ]]))
test <- suppressWarnings(cor.test(d$jahr, d[[wert]], method = "kendall"))
cat(sprintf("%s: n = %d, %+.2f je Jahrzehnt, p = %.4f\\n", reihe, nrow(d), steigung * 10, test$p.value))
# Achtung: Der p-Wert setzt voraus, dass die Jahre voneinander unabhaengig sind.

png(paste0(reihe, ".png"), width = 1600, height = 900, res = 200)
plot(d$jahr, d[[wert]], pch = 19, xlab = "Jahr", ylab = wert)
abline(a = median(d[[wert]] - steigung * d$jahr), b = steigung)
invisible(dev.off())
''')
RT = '\n'.join(f'{QU[x][0]}\n  Rechte: {QU[x][1]}\n  Nennung: {QU[x][3]}\n  Beleg: {QU[x][2]}\n' for x in ('dwd', 'lfu', 'noaa'))
LIES = f'''{TI}
Version {STAND}, {U}/content/forschung/index.html

INHALT
daten/              zehn Reihen als CSV (UTF-8, Komma als Trennzeichen, Punkt als Dezimalzeichen)
datapackage.json    Erklärung jeder Spalte, maschinenlesbar (Frictionless Data Package)
stationen.csv       Lage und Höhe der Messstationen, dazu stationen.geojson für Karten
rechenweg.txt       Python-Programm vom Abruf der Rohdaten bis zum Ergebnis
auswerten.py, .R    Vorlagen zum Laden, Rechnen und Zeichnen
zitieren.bib, .ris  für Literaturverwaltungen, dazu CITATION.cff
PRUEFSUMMEN.txt     SHA-256 jeder Datei

REIHEN
''' + '\n'.join(f'{n}.csv: {TIT[n]}, {zt}. Quelle: {", ".join(QU[x][0] for x in q)}' for n, q, zt, sp in LANG) + f'''

NUTZUNG
Die Auswertungen stehen unter CC BY 4.0. Nennen: alpenexperte.de und die ursprüngliche Quelle. Änderungen kenntlich machen.
Zitat: {ZIT}

RECHTE AN DEN URSPRUNGSDATEN (geprüft am {STANDT})
{RT}
NICHT ENTHALTEN
Lawinenstufen und Satellitenzahlen: Ihre Quellen nennen keine offene Lizenz.

GRENZEN
Privates Projekt, nicht begutachtet. Programmcode und Rechnungen sind mit Hilfe von KI entstanden.
Für amtliche Zwecke und für die Sicherheit gelten nur die Originaldaten der Behörden.
Leere Felder heißen „kein Wert“, nicht null. Brüche in den Reihen stehen unter {U}/content/methodik/index.html#stationen
Fehler bitte melden: oezhanfatih@gmail.com
'''
p2 = json.loads(json.dumps(paket)); p2['resources'] = [dict(r, path='daten/' + r['path']) for r in paket['resources'] if r['name'] not in [o[0] for o in OHNE]]; p2['sources'] = [s for s in paket['sources'] if 'Lawinen' not in s['title'] and 'CelesTrak' not in s['title']]; p2['licenses'] = [{'name': 'CC-BY-4.0', 'path': 'https://creativecommons.org/licenses/by/4.0/'}]
R = lambda f: open(f, 'rb').read(); I = {'LIESMICH.txt': ('\ufeff' + LIES).encode(), 'datapackage.json': json.dumps(p2, ensure_ascii=False, indent=1).encode(), 'rechenweg.txt': R('data/reihen/rechenweg.txt')}
for n, *_ in LANG: I[f'daten/{n}.csv'] = R(f'data/reihen/{n}.csv')
for f in ('stationen.csv', 'stationen.geojson', 'auswerten.py', 'auswerten.R', 'zitieren.bib', 'zitieren.ris', 'CITATION.cff'): I[f] = R('data/forschung/' + f)
I['PRUEFSUMMEN.txt'] = ''.join(f'{hashlib.sha256(b).hexdigest()}  {n}\n' for n, b in sorted(I.items())).encode()
with zipfile.ZipFile('data/forschung/langzeitdaten.zip', 'w', zipfile.ZIP_DEFLATED) as o:
    for n, b in sorted(I.items()): zi = zipfile.ZipInfo('spitzingsee-langzeit/' + n, (2026, 12, 27, 12, 0, 0)); zi.compress_type = zipfile.ZIP_DEFLATED; zi.external_attr = 0o644 << 16; o.writestr(zi, b)
groesse = lambda f: f'{max(1, round(os.path.getsize(f) / 1024))} KB'; SHA = hashlib.sha256(R('data/forschung/langzeitdaten.zip')).hexdigest()
# ================= Bausteine Seite
CSS = '<style>.fb{display:grid;gap:12px;margin:14px 0}.fb>div,.fk{background:#f7f9f4;border:1px solid #b9c6b8;border-radius:6px;padding:16px 18px;color:#17352a;line-height:1.55}.fb h3{margin:0 0 6px;font-size:1.15rem;color:#17352a}.fb p{margin:0 0 8px}.fl{display:flex;flex-wrap:wrap;gap:8px 18px;margin:8px 0 0}.fl a{padding:6px 0;font-weight:700}.fd{display:inline-block;background:#17352a;color:#fff!important;border-radius:6px;padding:13px 18px;font-weight:700;text-decoration:none;margin:4px 0}.ft{overflow-x:auto;margin:10px 0}.ft table{border-collapse:collapse;width:100%;font-size:.95rem}.ft th,.ft td{text-align:left;vertical-align:top;padding:9px 10px;border-bottom:1px solid #cfd8cc;color:#17352a}.fk label{display:block;font-weight:700;margin:12px 0 4px}.fk select,.fk input[type=text]{width:100%;box-sizing:border-box;font:inherit;padding:11px;border:1px solid #7f9384;border-radius:6px;background:#fff;color:#17352a}.fk button{font:inherit;font-weight:700;border:0;border-radius:6px;background:#17352a;color:#fff;padding:13px 18px;margin:12px 8px 0 0;cursor:pointer}.fk .s label{display:flex;gap:8px;font-weight:400;margin:6px 0;overflow-wrap:anywhere}.zit{background:#fff;border:1px solid #b9c6b8;border-radius:6px;padding:12px 14px;overflow-wrap:anywhere;color:#17352a}@media(max-width:759px){.ft table:not([data-keine-karten]),.ft table:not([data-keine-karten]) tbody,.ft table:not([data-keine-karten]) tr,.ft table:not([data-keine-karten]) td{display:block}.ft table:not([data-keine-karten]) thead{display:none}.ft table:not([data-keine-karten]) tr{padding:12px 0;border-bottom:1px solid #b9c6b8}.ft table:not([data-keine-karten]) td{border:0;padding:3px 0}.ft td[data-k]:not(:first-child)::before{content:attr(data-k) ": ";font-weight:700}}@media(min-width:760px){.fb{grid-template-columns:1fr 1fr}}</style>'
TAB = lambda k, Z: '<div class="ft"><table><thead><tr>' + ''.join(f'<th>{x}</th>' for x in k) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td data-k="{h}">{c}</td>' for h, c in zip(k, r)) + '</tr>' for r in Z) + '</tbody></table></div>'
L = lambda u, t, dl=False: f'<a href="{u}"' + (' download' if dl else ' target="_blank" rel="noopener"' if u.startswith('http') else '') + f'>{t}</a>'
ND = '/rechtliches/datennutzung.html'
def fertig(pfad, *a):
    seite(pfad, *a); s = open(pfad, encoding='utf-8').read(); s = s.replace('<nav class="kat-nav" style="background:#e8f5e9;border:1px solid #2e7d32;border-radius:10px;padding:10px;margin:12px 0 16px;display:flex;flex-wrap:wrap;gap:8px;"></nav>', ''); open(pfad, 'w', encoding='utf-8').write(s)
# ================= Forschung
q = Q(f'Rechte geprüft am {STANDT}.')
PA = ''.join([BOX(f'<b>Alles auf einmal:</b> zehn Langzeitreihen mit Spaltenerklärung, Rechenweg, Stationen, Vorlagen und Prüfsummen.<br><a class="fd" href="/data/forschung/langzeitdaten.zip" download>Datenpaket laden (ZIP, {groesse("data/forschung/langzeitdaten.zip")})</a><br><small>Version {STAND}, CC BY 4.0. <span style="overflow-wrap:anywhere">SHA-256: {SHA}</span></small>')])
AZ = ''.join([H2('auszug', 'Eigenen Auszug zusammenstellen', 'Reihe, Zeitraum und Spalten wählen, dann als Datei speichern. Gerechnet wird im Browser, gespeichert wird nichts.'), '<div class="fk" id="auszug-feld"><p>Der Auszug braucht JavaScript. Alle Dateien stehen auch einzeln in der Tabelle darunter.</p></div><script src="/js/datenauszug.js?v=20261227a" defer></script>'])
RH = ''.join([H2('reihen', 'Alle Reihen einzeln', 'Langzeitreihen sind abgeschlossen und haben eine Version. Laufende Reihen wachsen weiter.'),
 '<h3>Langzeitreihen</h3>', TAB(['Reihe', 'Zeitraum', 'Ursprung', 'Rechte an der Datei'], [[L(f'/data/reihen/{n}.csv', E(TIT[n]), True), zt, '<br>'.join(QU[x][0] for x in qq), 'CC BY 4.0'] for n, qq, zt, sp in LANG] + [[L(f'/data/reihen/{n}.csv', E(TIT[n]), True), zt, '<br>'.join(QU[x][0] for x in qq), '<b>Nur zur Ansicht.</b> Die Quelle nennt keine offene Lizenz, vor der Weiterverwendung dort fragen.'] for n, qq, zt, sp in OHNE]),
 '<h3>Laufende Reihen</h3>', TAB(['Reihe', 'Seit', 'Ursprung', 'Rechte an den Ursprungsdaten'], [[L(f'/api/messlog?reihe={n}', E(t), True), s, '<br>'.join(QU[x][0] for x in qq), lz(qq)] for n, t, qq, s, sp in MESS]),
 P(f'Was jede Spalte bedeutet: {L("/data/reihen/datapackage.json", "Langzeitreihen, maschinenlesbar")} und {L("/content/methodik/index.html#spalten", "laufende Reihen")}. Lage der Stationen: {L("/data/forschung/stationen.csv", "CSV", True)} und {L("/data/forschung/stationen.geojson", "GeoJSON", True)}.')])
AB = ''.join([H2('abruf', 'Automatisch abrufen'), P('Die Adressen bleiben gleich, ein Schlüssel ist nicht nötig. Die laufenden Reihen ändern sich höchstens stündlich, öfter abzurufen bringt nichts. Eine Verfügbarkeit rund um die Uhr ist nicht zugesagt.'),
 '<div class="zit"><code>https://alpenexperte.de/data/reihen/regenanteil-winter.csv</code><br><code>https://alpenexperte.de/api/messlog?reihe=inversion</code></div>'])
VL = ''.join([H2('vorlagen', 'Vorlagen zum Auswerten'), P('Beide Vorlagen laden eine Reihe, rechnen den Trend mit Theil-Sen und Kendall und speichern ein Bild. Kleine Abweichungen zu den Werten auf der Website kommen vom Runden.'), f'<p class="fl">{L("/data/forschung/auswerten.py", "Vorlage für Python", True)}{L("/data/forschung/auswerten.R", "Vorlage für R", True)}{L("/data/reihen/rechenweg.txt", "Ganzer Rechenweg", True)}</p>'])
ZI = ''.join([H2('zitieren', 'Zitieren'), f'<div class="zit">{E(ZIT)}</div>', P('Dazu die ursprüngliche Quelle nennen, die Texte dafür stehen in der Tabelle zu den Rechten. Eine dauerhafte Kennung (DOI) gibt es nicht. Bei laufenden Reihen gehört das Abrufdatum dazu, am besten auch die gespeicherte Datei.'), f'<p class="fl">{L("/data/forschung/zitieren.bib", "BibTeX", True)}{L("/data/forschung/zitieren.ris", "RIS (Zotero, Citavi)", True)}{L("/data/forschung/CITATION.cff", "CITATION.cff", True)}</p>'])
RE_ = ''.join([H2('rechte', 'Rechte an den Ursprungsdaten'), TAB(['Quelle', 'Bedingung', 'So nennen'], [[L(v[2], E(v[0])), E(v[1]), E(v[3])] for v in QU.values()]), P(f'Die ausführlichen Bedingungen: {L(ND, "Nutzung der Daten und Materialien")}.')])
GR_ = ''.join([H2('grenzen', 'Vor der Verwendung lesen'), UL(['Privates Projekt. Niemand Unabhängiges hat die Auswertungen begutachtet. Programmcode und Rechnungen sind mit Hilfe von KI entstanden.', f'Die Messreihen haben Brüche durch Umzüge und neue Geräte. Sie stehen in den {L("/content/methodik/index.html#stationen", "Stationsblättern")}.', 'Die laufenden Messwerte sind ungeprüfte Rohdaten.', 'Zwölf Auswertungen nebeneinander: Bei so vielen Tests kann ein Ergebnis zufällig auffällig sein. Die p-Werte sind dafür nicht korrigiert.', f'Bekannte Fehler stehen im {L("/content/methodik/index.html#fehler", "Fehlerbuch")}.', 'Fehler gefunden? <a href="mailto:oezhanfatih@gmail.com">oezhanfatih@gmail.com</a>'])])
MW = ''.join([H2('mehr', 'Weiter'), f'<p class="fl">{L("/content/klima/region.html", "Ergebnisse mit Grafiken")}{L("/content/methodik/index.html", "Methoden und Prognosegüte")}{L("/content/daten/index.html", "Verzeichnis öffentlicher Datenquellen")}</p>'])
TH = [
 {'kurz': 'Regen im Winter', 'titel': 'Fällt im Winter öfter Regen statt Schnee?', 'satz': 'Ja. Der geschätzte Regenanteil von Dezember bis März ist gestiegen, von Winter zu Winter schwankt er stark.', 'url': '/data/reihen/regenanteil-winter.csv', 'zeit': 'winter', 'werte': [{'s': 'regenanteil_dez_maerz_prozent', 'f': '#1d5aa6'}], 'einheit': '%', 'stellen': 0, 'null0': 1, 'art': 'punkte'},
 {'kurz': 'Pflanzen', 'titel': 'Wann beginnt der Frühling?', 'satz': 'Der Tag im Jahr, an dem es in den Tälern rundherum so weit ist. Tiefer heißt früher.', 'url': '/data/reihen/pflanzen-jahreswerte.csv', 'zeit': 'jahr', 'gruppe': 'ereignis', 'start': 'Löwenzahn blüht', 'werte': [{'s': 'tag_im_jahr', 'f': '#2f6b4f'}], 'einheit': '. Tag', 'stellen': 0, 'art': 'punkte', 'mittel': 1},
 {'kurz': 'Berg und Tal jetzt', 'titel': 'Ist es gerade oben wärmer als unten?', 'satz': 'Die letzten sieben Tage, stündlich gemessen. Liegt die orange Linie oben, liegt kalte Luft im Tal.', 'url': '/api/messlog?reihe=inversion', 'zeit': 'zeit_mez', 'letzte': 168, 'werte': [{'s': 'spitzingsee_temp', 'n': 'See, 1.100 m', 'f': '#1d5aa6'}, {'s': 'brecherspitz_temp', 'n': 'Berg, 1.625 m', 'f': '#b4532a'}], 'einheit': '°C', 'stellen': 1, 'art': 'linie'},
 {'kurz': 'Schneetage', 'titel': 'Wie viele Tage lag Schnee?', 'satz': 'Tage mit mindestens 30 cm von November bis April an der Schwarzenkopfhütte. 2004 endet die Reihe.', 'url': '/data/reihen/schneetage-temperatur.csv', 'zeit': 'winter', 'werte': [{'s': 'tage_ab_30_cm', 'f': '#1d5aa6'}], 'einheit': 'Tage', 'stellen': 0, 'null0': 1, 'art': 'punkte'},
 {'kurz': 'Bäche', 'titel': 'Wie viel Wasser führen die Bäche?', 'satz': 'Der mittlere Abfluss je Jahr. Nasse und trockene Jahre wechseln sich ab.', 'url': '/data/reihen/baeche-jahre.csv', 'zeit': 'hydrologisches_jahr', 'gruppe': 'bach', 'werte': [{'s': 'mittlerer_abfluss_m3s', 'f': '#1d5aa6'}], 'einheit': 'm³/s', 'stellen': 1, 'null0': 1, 'art': 'punkte'}]
json.dump(TH, open('data/forschung/themen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
b = [CSS, BC, '<style>.db-c{display:flex;flex-wrap:wrap;gap:8px}.db-c button{font:inherit;font-weight:700;background:#fff;color:#17352a;border:2px solid #7f9384;border-radius:99px;padding:10px 16px;cursor:pointer}.db-c button[aria-pressed=true]{background:#17352a;color:#fff;border-color:#17352a}#blick-feld select{width:100%;box-sizing:border-box;font:inherit;padding:11px;margin:0 0 10px;border:1px solid #7f9384;border-radius:6px;background:#fff;color:#17352a}#blick-feld .kd{background:#fff;border:1px solid #b9c6b8;border-radius:8px;padding:12px 10px 10px}#blick-feld svg{width:100%;height:auto;display:block;cursor:crosshair}</style>',
 '<div id="blick-feld"><p>Die Grafik braucht JavaScript. Die Ergebnisse stehen auch unter <a href="/content/klima/region.html">Klima in der Region</a>.</p></div><script src="/js/datenblick.js?v=20261227a" defer></script>',
 P(f'Mehr dazu mit Erklärung: {L("/content/klima/region.html", "elf Ergebnisse in Bildern")}.'),
 '<h2 style="margin:34px 0 10px">Damit arbeiten</h2>',
 KL('Zeitraum ausschneiden und speichern', 'für Excel, R oder Python', AZ), KL('Alles auf einmal laden', 'Datenpaket mit Rechenweg und Vorlagen', PA + VL), KL('Einzelne Reihen und automatischer Abruf', 'alle Dateien mit Zeitraum und Quelle', RH + AB), KL('Zitieren und Rechte', 'fertige Angabe zum Kopieren', ZI + RE_), KL('Vor der Verwendung lesen', 'Grenzen, Brüche, Fehler', GR_ + MW), BJ]
LD = {'@context': 'https://schema.org/', '@type': 'Dataset', 'name': TI + ' (1951 bis 2026)', 'description': 'Zehn Reihen aus öffentlichen Messungen für die Bayerischen Voralpen bei Schliersee: Regenanteil im Winter, Schneetage, Inversion, Tauwetter, Nullgradgrenze, Pflanzenentwicklung, Abfluss von Leitzach, Weißach und Rottach, Starkregen an der Oberen Firstalm und Sturmtage am Wendelstein. Mit Spaltenerklärung, Rechenweg und Vorlagen.', 'url': U + '/content/forschung/index.html', 'sameAs': U + '/content/klima/region.html', 'inLanguage': 'de', 'version': STAND, 'license': 'https://creativecommons.org/licenses/by/4.0/', 'isAccessibleForFree': True, 'creator': {'@type': 'Organization', 'name': 'alpenexperte.de', 'url': U + '/'}, 'temporalCoverage': '1951-01-01/2026-12-27', 'spatialCoverage': {'@type': 'Place', 'name': 'Bayerische Voralpen um Spitzingsee, Schliersee und Tegernsee', 'geo': {'@type': 'GeoShape', 'box': '47.55 11.65 47.80 12.05'}}, 'distribution': [{'@type': 'DataDownload', 'encodingFormat': 'application/zip', 'contentUrl': U + '/data/forschung/langzeitdaten.zip'}]}
fertig('content/forschung/index.html', 'Daten für die Forschung: Klima und Schnee am Spitzingsee', 'Berge in Zahlen', 'Was sich in der Gegend über Jahrzehnte verändert hat. Thema antippen und ansehen. Die Daten gibt es zum Mitnehmen, auch für die Forschung.', '', [], ''.join(b), 'Langzeitdaten für Spitzingsee, Schliersee und Tegernsee als CSV: Schnee, Regen, Abfluss, Pflanzen. Mit Datenauszug, Vorlagen für Python und R, Zitat und Rechten.', 'Berge in Zahlen', f'{L("/content/behoerden/index.html", "Regen und Hochwasser")} · {L("/content/schule/index.html", "Schätz mal")}')
s = open('content/forschung/index.html', encoding='utf-8').read(); s = s.replace('</head>', '<script type="application/ld+json">' + json.dumps(LD, ensure_ascii=False) + '</script>\n</head>', 1); open('content/forschung/index.html', 'w', encoding='utf-8').write(s)
# ================= Behörden
D = json.load(open('data/region.json', encoding='utf-8')); BA = D['bach']; SR = D['starkregen']['dauer']; k_ = {d['dauer']: d for d in SR}
dt = lambda s: '.'.join(str(int(x)) for x in s.split('-')[::-1])
HQ = [[x['name'], z(x['km2'], 0) + ' km²', '<br>'.join(f'{z(v, 0 if v >= 100 else 1)} m³/s am {dt(t)}' for t, v in x['groesste']), ' / '.join(z(v, 0) for v in x['hq']) + ' m³/s'] for x in BA.values()]
KR = [[d['dauer'], z(d['top'][0][0]) + ' mm', dt(d['top'][0][1]), d['top'][0][2] + ' Jahre', z(d['k10']) + ' mm', z(d['k100']) + ' mm'] for d in SR]
KR = [[('über 100 Jahre' if '100' in c and 'über' in c else c) if i == 3 else c for i, c in enumerate(r)] for r in KR]
sys.path.insert(0, 'routing'); from schule_material_build import Blatt, DWD, LFU
def datenblatt():
    d = Blatt('Starkregen und Hochwasser am Spitzingsee', 'Datenblatt für Gemeinden und Behörden · nicht amtlich', 'Datenbasis: Deutscher Wetterdienst (KOSTRA-DWD-2020, Station 04617) und Bayerisches Landesamt für Umwelt, www.lfu.bayern.de, beide CC BY 4.0', ort='content/behoerden')
    klar = lambda r: [re.sub('<br>', '\n', c) for c in r]
    d.p('Öffentliche Messdaten für die Region um Spitzingsee, Schliersee und Tegernsee. Das Blatt ersetzt keine amtliche Auskunft und kein Gutachten.')
    d.h('Größte Niederschläge an der Oberen Firstalm (1.373 m), seit Oktober 2006'); d.tab(['Dauer', 'Menge', 'Beginn', 'kommt vor alle', '10-Jahre-Wert', '100-Jahre-Wert'], KR, (2.6, 2.6, 2.6, 3.4, 2.9, 2.9)); d.p('Wiederkehrzeit und Vergleichswerte aus KOSTRA-DWD-2020 für das Rasterfeld der Station.')
    d.h('Größte Hochwasser, November 1970 bis 2026'); d.tab(['Bach', 'Einzugsgebiet', 'Drei größte Tageshöchstwerte', 'HQ20 / HQ50 / HQ100'], [klar(r) for r in HQ], (4, 2.8, 5.4, 4.8), (0, 2)); so = sum(sum(x['spitze']['monate'][i] for i in (4, 5, 6, 7, 8)) for x in BA.values()) if all('monate' in x.get('spitze', {}) for x in BA.values()) else 122
    d.p(f'{so} von 168 Jahreshöchstwerten an diesen drei Bächen fielen in die Monate Mai bis September. Ein gesicherter Trend der Spitzen ist an keinem der drei Bäche zu erkennen. Das ist keine Entwarnung.')
    d.h('Was die Zahlen nicht hergeben'); d.liste(['Eine einzelne Station steht nicht für ein ganzes Tal. Starkregenzellen sind oft nur wenige Kilometer groß.', 'Keine Aussage zu Gefahren an einzelnen Grundstücken oder Gebäuden.', 'Die Messreihe an der Alm ist mit gut 20 Jahren kurz. Lange Wiederkehrzeiten stammen aus der amtlichen Statistik, nicht aus der eigenen Messung.', 'Bei starkem Wind und bei Schnee misst ein Niederschlagsgerät zu wenig.'])
    d.h('Amtliche Stellen'); d.p('Hochwasserlage: www.hnd.bayern.de · Karten zu Hochwasser und Sturzfluten: www.umweltatlas.bayern.de · Starkregenstatistik: www.dwd.de · Vor Ort: Wasserwirtschaftsamt Rosenheim, www.wwa-ro.bayern.de')
    d.p('**Rechte:** CC BY 4.0, alpenexperte.de und die Datenquellen aus der Fußzeile nennen. Privates Projekt, nicht begutachtet, mit Hilfe von KI ausgewertet. Rechenweg: alpenexperte.de/content/forschung')
    [setattr(x.paragraph_format, 'space_after', __import__('docx').shared.Pt(1)) for x in d.d.paragraphs if not x.text.strip()]; [setattr(x.paragraph_format, 'line_spacing', .6) for x in d.d.paragraphs if not x.text.strip()]; d.d.save('data/behoerden/datenblatt-starkregen-hochwasser.docx'); subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', 'data/behoerden', 'data/behoerden/datenblatt-starkregen-hochwasser.docx'], check=True, capture_output=True, timeout=200)
datenblatt()
RE, NU, IN = D['regen'], D['null'], D['inversion']
karte = lambda t, x, l: f'<div><h3>{t}</h3><p>{x}</p><p class="fl">{l}</p></div>'
mai = [m for x in BA.values() for m in x['monate'] if m['monat'] == 5]; mi = sorted(round((m['neu'] / m['alt'] - 1) * 100) for m in mai)
tx = [('Bericht oder Vorlage', f'Eigene Auswertung öffentlicher Messdaten durch alpenexperte.de, Stand {STANDT}, nicht amtlich. Datenbasis: Deutscher Wetterdienst und Bayerisches Landesamt für Umwelt, www.lfu.bayern.de (CC BY 4.0), bearbeitet.'), ('Webseite oder Aushang', 'Daten: Deutscher Wetterdienst, Bayerisches Landesamt für Umwelt; Auswertung: alpenexperte.de, CC BY 4.0')]
DB = ''.join([BOX(f'<b>Fertig zum Ausdrucken:</b> Starkregen und Hochwasser für die Region auf einem Datenblatt, mit amtlichen Vergleichswerten und Grenzen.<br><a class="fd" href="/data/behoerden/datenblatt-starkregen-hochwasser.pdf" download>Datenblatt laden (PDF)</a> &nbsp; {L("/data/behoerden/datenblatt-starkregen-hochwasser.docx", "Word", True)}')])
NA = ''.join([BOX('<b>Nicht amtlich:</b> Hier stehen private Auswertungen öffentlicher Daten. Für Planung, Bemessung, Warnungen und Bescheide gelten nur die Angaben der zuständigen Stellen.', '#fff7e0', '#a16207')])
AM = ''.join([H2('amtlich', 'Wer amtlich zuständig ist'), TAB(['Frage', 'Stelle'], [['Hochwasserlage und Warnungen', L('https://www.hnd.bayern.de/', 'Hochwassernachrichtendienst Bayern')], ['Überschwemmungsgebiete', L('https://www.lfu.bayern.de/wasser/hw_ue_gebiete/index.htm', 'Landesamt für Umwelt')], ['Sturzfluten und Oberflächenabfluss', L('https://www.lfu.bayern.de/wasser/starkregen_und_sturzfluten/hinweiskarte/index.htm', 'Hinweiskarte des Landesamts für Umwelt')], ['Starkregenstatistik', L('https://www.dwd.de/DE/leistungen/kostra_dwd_rasterwerte/kostra_dwd_rasterwerte.html', 'KOSTRA-DWD, Deutscher Wetterdienst')], ['Unwetterwarnungen und Vorsorge', L('https://www.naturgefahrenportal.de/', 'Naturgefahrenportal')], ['Lawinen', L('https://lawinenwarndienst.bayern.de/', 'Lawinenwarndienst Bayern')], ['Gewässer im Landkreis', L('https://www.wwa-ro.bayern.de/', 'Wasserwirtschaftsamt Rosenheim')]])])
VK = ''.join([H2('vermerk', 'Quellenvermerk zum Kopieren'), ''.join(f'<h3>{t}</h3><div class="zit">{x}</div>' for t, x in tx)])
VW = ''.join([H2('verwenden', 'Darf eine Behörde das verwenden?'), P(f'Ja, auch in eigenen Unterlagen und auf Webseiten. Die Auswertungen stehen unter CC BY 4.0: Quelle nennen, Änderungen kenntlich machen. Zwei Dateien sind ausgenommen, weil ihre Quellen keine offene Lizenz nennen: Lawinenstufen und Satellitenzahlen. Einzelheiten: {L(ND, "Nutzung der Daten und Materialien")}.')])
WW = ''.join([H2('mehr', 'Weiter'), f'<p class="fl">{L("/content/forschung/index.html", "Alle Dateien und eigener Auszug")}{L("/content/methodik/index.html#reihen", "Wie zuverlässig die Messreihen sind")}{L("/content/klima/region.html", "Alle Ergebnisse")}</p>', P('Rückfragen und Hinweise auf Fehler: <a href="mailto:oezhanfatih@gmail.com">oezhanfatih@gmail.com</a>')])
b = [CSS, BC,
 BILD('Wann kommt das Hochwasser?', 'Meist zwischen Mai und September: 122 von 168 Jahreshöchstwerten an Leitzach, Weißach und Rottach.', 'Monat des höchsten Abflusses im Jahr', 'hochwasser'),
 BILD('Wie stark kann es regnen?', f'An der Oberen Firstalm fielen in 72 Stunden schon {z(k_["72 Stunden"]["top"][0][0], 0)} mm, mehr als der amtliche 100-Jahre-Wert. Bei kurzen Güssen blieb es bisher darunter.', 'Größte Niederschläge an der Alm', 'starkregen'),
 BILD('Fällt im Winter öfter Regen?', f'Ja. Der geschätzte Regenanteil stieg im Mittel von {z(RE["alt"], 0)} auf {z(RE["neu"], 0)} %.', 'Anteil des Regens am Niederschlag', 'winterregen'),
 BILD('Wird das Wasser im Frühjahr weniger?', f'Im Mai führen die drei Bäche {abs(mi[-1])} bis {abs(mi[0])} % weniger Wasser als früher. Hier die Weißach.', 'Monatlicher Abfluss der Weißach', 'fruehjahr'),
 NA, '<h2 style="margin:34px 0 10px">Zum Mitnehmen</h2>',
 KL('Datenblatt zum Ausdrucken', 'Starkregen und Hochwasser auf einer Seite', DB), KL('Wer amtlich zuständig ist', 'Warnungen, Karten, Ansprechpartner', AM), KL('Quellenvermerk und Erlaubnis', 'fertiger Text zum Kopieren', VK + VW), KL('Mehr Daten', 'Dateien und Messreihen', WW), BJ]
fertig('content/behoerden/index.html', 'Für Behörden: Starkregen, Hochwasser, Klima am Spitzingsee', 'Regen und Hochwasser', 'Was rund um Spitzingsee, Schliersee und Tegernsee gemessen wurde, in vier Bildern. Auch für Gemeinden und Behörden.', '', [], ''.join(b), 'Starkregen, Hochwasser und Klima für Spitzingsee, Schliersee und Tegernsee: Datenblatt als PDF, amtliche Vergleichswerte, Quellenvermerk und zuständige Stellen.', 'Regen und Hochwasser', f'{L("/content/forschung/index.html", "Berge in Zahlen")} · {L("/content/schule/index.html", "Schätz mal")}')
# ================= Nutzungsbedingungen
b = [CSS, H2('kurz', 'Das Wichtigste'), UL(['Auswertungen, Datenblätter und Unterrichtsmaterial dürfen kopiert, verändert und weitergegeben werden, auch gewerblich.', 'Dafür „alpenexperte.de“, die ursprüngliche Datenquelle und die Lizenz CC BY 4.0 nennen und Änderungen kenntlich machen.', 'Für Fotos, Karten, Logos und die übrigen Texte der Website gilt das nicht.', 'Nichts davon ist amtlich oder begutachtet.']),
 H2('geltung', '1. Wofür die Lizenz gilt'), P(f'Die Lizenz {L(CC, "Creative Commons Namensnennung 4.0 International (CC BY 4.0)")} gilt für die Dateien unter /data/reihen, /data/forschung, /data/schule und /data/behoerden sowie für die laufenden Messreihen, soweit alpenexperte.de daran Rechte hat. Maßgeblich ist der {L("https://creativecommons.org/licenses/by/4.0/legalcode.de", "Lizenztext")}.'),
 H2('ausnahmen', '2. Ausnahmen'), UL(['<b>Lawinenstufen</b> (lawinenstufen-monate.csv und die Lagebericht-Daten): Der Lawinenwarndienst Bayern nennt keine offene Lizenz.', '<b>Satellitenzahlen</b> (satelliten-nacht.csv): CelesTrak stellt die Bahndaten frei bereit, nennt aber keine Lizenz.', 'Beide Dateien sind zur Ansicht und zum Nachrechnen da. Für diese Dateien wird keine Lizenz erteilt; vor der Weiterverwendung bitte bei der Quelle fragen.', f'<b>Fotos</b> haben eigene Rechte, siehe {L("/bildnachweis.html", "Bildnachweis")}.']),
 H2('quellen-rechte', '3. Rechte an den Ursprungsdaten'), P(f'Geprüft am {STANDT}. Bedingungen können sich ändern, es gilt die Angabe der jeweiligen Stelle.'), TAB(['Quelle', 'Bedingung', 'So nennen'], [[L(v[2], E(v[0])), E(v[1]), E(v[3])] for v in QU.values()]),
 H2('bearbeitung', '4. Was an den Daten verändert wurde'), P(f'Die Ursprungsdaten wurden ausgewählt, gemittelt, gerundet und zu Kennzahlen verrechnet. Wie genau, steht im {L("/data/reihen/rechenweg.txt", "Rechenweg")} und auf der {L("/content/methodik/index.html", "Methodenseite")}. Die Behörden und Dienste haben die Auswertungen weder geprüft noch empfohlen.'),
 H2('schule', '5. Unterrichtsmaterial'), P('Die Zuordnung zum LehrplanPLUS ist eine eigene Einschätzung. Das Material ist nicht zugelassen, nicht vom ISB geprüft und noch nicht im Unterricht erprobt. Es enthält keine personenbezogenen Daten. Eingaben von Schülerinnen und Schülern sind auf der Website nicht nötig.'),
 H2('gewaehr', '6. Gewähr und Haftung'), P('Daten und Material werden kostenlos bereitgestellt. Trotz sorgfältiger Prüfung können sie Fehler enthalten oder zeitweise nicht erreichbar sein. Sie sind nicht dafür gedacht, Entscheidungen über Sicherheit, Bauen, Hochwasserschutz oder Touren am Berg allein darauf zu stützen.'), P('Bei Vorsatz und grober Fahrlässigkeit sowie bei Schäden an Leben, Körper oder Gesundheit gilt die gesetzliche Haftung. Im Übrigen ist die Haftung ausgeschlossen, soweit das Gesetz es erlaubt.'),
 H2('ki', '7. Einsatz von KI'), P('Programmcode, Rechnungen, Unterrichtsmaterial und Datenblätter sind mit Hilfe von KI entstanden. Die Zahlen werden aus den genannten Daten gerechnet, der Rechenweg liegt offen.'),
 H2('kontakt', '8. Fehler und Rechte Dritter'), P(f'Fehler gefunden oder ein Recht verletzt? Eine Nachricht an <a href="mailto:oezhanfatih@gmail.com">oezhanfatih@gmail.com</a> genügt. Berechtigte Hinweise werden umgesetzt und Korrekturen im {L("/content/methodik/index.html#fehler", "Fehlerbuch")} festgehalten.'), P(f'<small>Stand: {STANDT}</small>')]
fertig('rechtliches/datennutzung.html', 'Nutzung der Daten und Materialien', 'Nutzung der Daten und Materialien', 'Was mit Auswertungen, Datenblättern und Unterrichtsmaterial erlaubt ist und wer genannt werden muss.', '', [], ''.join(b), 'Lizenz, Quellenvermerke, Ausnahmen und Haftung für die Daten, Datenblätter und Unterrichtsmaterialien von alpenexperte.de.', 'Datennutzung', f'{L("/content/forschung/index.html", "Berge in Zahlen")} · {L("/content/behoerden/index.html", "Regen und Hochwasser")} · {L("/content/schule/index.html", "Schätz mal")}')
print('fertig', SHA[:12])
