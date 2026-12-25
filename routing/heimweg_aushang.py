#!/usr/bin/env python3
"""Aushang A4 -> downloads/aushang-heimweg.pdf (Bus, sechs nächste Taxis, QR-Code). Braucht segno und playwright."""
import sys; sys.path.insert(0, 'routing')
import segno
from playwright.sync_api import sync_playwright
from heimweg_build import NAH, STAND
qr = segno.make('https://alpenexperte.de/content/heimweg/index.html', error='m').svg_inline(scale=5, dark='#14532d', border=0)
z = ''.join(f'<tr><td>{n}<small>{o}{", bis 7 Fahrgäste" if n == "Taxi am See" else ""}</small></td><td>{a}</td></tr>' for n, o, a, t, x, s in NAH)
h = f'''<!DOCTYPE html><html lang="de"><meta charset="utf-8"><style>@page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;font-family:Inter,sans-serif;color:#1f2933;width:210mm;height:297mm;padding:16mm 17mm 12mm;display:flex;flex-direction:column}}
h1{{font-size:36pt;line-height:1.05;margin:0 0 7mm;color:#14532d}}.bus{{background:#14532d;color:#fff;border-radius:5mm;padding:7mm 9mm}}.bus p{{margin:0 0 3mm;font-size:16pt}}.bus div{{display:flex;justify-content:space-between;align-items:baseline;font-size:19pt}}.bus b{{font-size:34pt}}
h2{{font-size:22pt;margin:9mm 0 1mm;color:#14532d}}.tipp{{font-size:14.5pt;line-height:1.4;margin:0 0 4mm}}table{{width:100%;border-collapse:collapse}}td{{border-bottom:.3mm solid #cbd5e1;padding:2.6mm 0;font-size:18pt;font-weight:700}}td:last-child{{text-align:right;font-size:22pt;white-space:nowrap}}small{{display:block;font-size:12pt;font-weight:400}}
.fuss{{margin-top:auto;padding-top:6mm;display:flex;gap:7mm;align-items:center;font-size:13pt;line-height:1.45}}.fuss svg{{width:30mm;height:30mm;flex:none}}.fuss small{{font-size:10pt;color:#4b5563;margin-top:1mm}}</style>
<h1>So kommst du abends heim</h1><div class="bus"><p>Letzter Bus 362 ab Spitzingsattel</p><div><span>Montag bis Freitag</span><b>17:32</b></div><div><span>Wochenende, Feiertag</span><b>18:02</b></div></div>
<h2>Danach: Taxi</h2><p class="tipp">Bitte eine halbe bis eine Stunde vorher anrufen. Treffpunkt ist der Spitzingsattel.</p><table>{z}</table>
<div class="fuss">{qr}<div><b>Mehr Nummern und aktueller Stand</b><br>alpenexperte.de/content/heimweg<small>Busfahrplan gültig bis 31. Oktober 2027. Stand der Nummern: {STAND}. Keine Werbung. Privates Projekt, kein Angebot der Hütte.</small></div></div></html>'''
with sync_playwright() as pw:
    b = pw.chromium.launch(); p = b.new_page(); p.set_content(h); p.pdf(path='downloads/aushang-heimweg.pdf', format='A4', print_background=True, prefer_css_page_size=True); b.close()
