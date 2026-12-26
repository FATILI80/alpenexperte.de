#!/usr/bin/env python3
"""Baut content/warnung/index.html: Unwetterwarnung als Push-Nachricht für Fatih (Probebetrieb, nicht verlinkt, noindex).
Kopf/Fuß wie content/beobachtung. Rechnung und Versand: api/_warnung.js, Takt: .github/workflows/warnung.yml, Test: routing/warnung_test.js."""
import re, os
SRC, F = 'restaurants.html', 'content/warnung/index.html'
s = open(SRC, encoding='utf-8').read()
a = s.find('<main'); z = s.find('</main>') + 7
fix = lambda t: re.sub(r'((?:href|src)=")(?![a-z]+:|/|#|data:)', r'\1/', t)
head, tail = fix(s[:a]), fix(s[z:])
T, D = 'Alm-Warnung | alpenexperte.de', 'Unwetterwarnung für die Obere Firstalm als Push-Nachricht, im Probebetrieb.'
head = re.sub(r'<title>.*?</title>', f'<title>{T}</title>', head, count=1, flags=re.S)
head = re.sub(r'<script type="application/ld\+json">.*?</script>', '', head, flags=re.S)
head = re.sub(r'<link rel="canonical"[^>]*>|<meta name="robots"[^>]*>', '', head)
head = re.sub(r'(<meta (?:name|property)="(?:og:|twitter:)?description"\s+content=")[^"]*', lambda m: m.group(1) + D, head)
head = re.sub(r'(<meta (?:name|property)="(?:og|twitter):title"\s+content=")[^"]*', lambda m: m.group(1) + T, head)
head = re.sub(r'(<meta property="og:url"\s+content=")[^"]*', lambda m: m.group(1) + 'https://alpenexperte.de/' + F, head)
head = head.replace('</head>', '<meta name="robots" content="noindex, nofollow">\n<link rel="manifest" href="/warnung.webmanifest">\n<link rel="apple-touch-icon" href="/images/push-192.png">\n</head>', 1)
K = 'display:block;width:100%;box-sizing:border-box;border-radius:10px;font-weight:800;font-size:1.05rem;padding:14px;min-height:48px;cursor:pointer;'
H = 'color:#14532d;font-size:1.25rem;margin:26px 0 6px;'
body = f'''<main id="main"><article class="container" style="max-width:640px;margin:0 auto;padding:24px 16px 48px;">
<style>[hidden],#navi-knopf,#langPick{{display:none!important}}</style>
<h1 style="color:#14532d;margin:0 0 8px;">⛈️ Alm-Warnung</h1>
<p style="margin:0 0 12px;">Bei Hagel, Gewitter, Sturm oder viel Schnee an der Oberen Firstalm kommt eine Nachricht auf dieses Handy. Du leitest sie mit einem Tipp an WhatsApp weiter.</p>
<label id="w-codefeld" style="display:block;font-weight:700;color:#14532d;margin:0 0 10px;">Code aus dem Einladungslink<input id="w-code" type="text" autocomplete="off" autocapitalize="off" spellcheck="false" style="display:block;width:100%;box-sizing:border-box;margin-top:6px;padding:11px 12px;border:1px solid #94a3b8;border-radius:10px;font-size:1rem;min-height:44px;"></label>
<button id="w-an" type="button" style="{K}background:#14532d;color:#fff;border:0;">🔔 Warnungen erlauben</button>
<div id="w-aktiv" hidden><p style="margin:0 0 10px;font-weight:700;color:#14532d;">✅ Dieses Handy bekommt die Warnungen.</p>
<div style="background:#fff;border:1px solid #cbd5e1;border-radius:12px;padding:14px;margin:0 0 12px;color:#1f2933;"><p style="color:#14532d;font-size:1.15rem;font-weight:800;margin:0 0 4px;">Regenwarnung für die Terrasse</p><p id="w-terrasse-text" style="margin:0 0 10px;">Wird geladen …</p><button id="w-terrasse" type="button" style="{K}background:#14532d;color:#fff;border:0;">Terrasse steht</button></div>
<button id="w-test" type="button" style="{K}background:#14532d;color:#fff;border:0;margin-bottom:10px;">Testnachricht schicken</button>
<button id="w-aus" type="button" style="{K}background:#fff;color:#334155;border:1px solid #94a3b8;">Dieses Handy abmelden</button></div>
<p id="w-msg" role="status" aria-live="polite" style="margin:10px 0;font-weight:600;"></p>
<h2 style="{H}">Jetzt an der Alm</h2>
<p id="w-stand" style="margin:0 0 6px;">Stand wird geladen …</p><div id="w-jetzt"></div>
<h2 style="{H}">Zuletzt verschickt</h2><div id="w-log"></div>
<h2 style="{H}">Wann kommt eine Warnung?</h2>
<ul style="margin:0;padding-left:20px;line-height:1.6;"><li><b>Hagel und Gewitter:</b> Eine Zelle im DWD-Radar zieht in der nächsten Stunde nah an der Alm vorbei oder über sie hinweg.</li><li><b>Amtliche Warnung</b> des Deutschen Wetterdienstes für die Gemeinde, ab der zweiten von vier Stufen.</li><li><b>Sturm:</b> Die Vorhersage zeigt in den nächsten 6 Stunden Böen ab 80 km/h.</li><li><b>Regen:</b> Nur wenn jemand „Terrasse steht“ angetippt hat. Das Regenradar rechnet zwei Stunden voraus, gemeldet wird bis zu 100 Minuten vorher. Leichten, flächigen Regen sieht es in den Bergen oft schlecht. Dann meldet die Vorhersage „Regen möglich“. Um 22 Uhr schaltet es sich ab.</li><li><b>Schnee:</b> Es sollen in 12 Stunden mindestens 10 cm fallen.</li></ul>
<p style="background:#fef9c3;border-left:5px solid #a16207;border-radius:10px;padding:12px 14px;margin:16px 0;color:#1f2933;">Das ist ein Probebetrieb. Es wird Fehlalarme geben, und eine Warnung kann zu spät oder gar nicht kommen. Verlass dich nicht allein darauf. Es gelten die <a href="https://www.dwd.de/warnungen" target="_blank" rel="noopener">amtlichen Warnungen des DWD</a>.</p>
<details id="w-iphone" style="margin:10px 0;"><summary style="font-weight:700;color:#14532d;cursor:pointer;padding:8px 0;">So geht es auf dem iPhone</summary><ol style="line-height:1.6;padding-left:22px;"><li>Seite in Safari öffnen, unten auf „Teilen“ tippen.</li><li>„Zum Home-Bildschirm“ wählen.</li><li>Das neue Symbol „Alm-Warnung“ öffnen, den Code eintragen und auf „Warnungen erlauben“ tippen.</li></ol></details>
<p style="font-size:.88rem;color:#475569;">Gespeichert wird nur die technische Push-Adresse dieses Browsers, kein Name und keine Telefonnummer. Mehr dazu im <a href="/datenschutz.html">Datenschutz</a>. Quellen: Deutscher Wetterdienst (KONRAD3D, Regenradar, Warnungen, ICON), CC BY 4.0; Warnungen und Radar über brightsky.dev.</p>
</article></main><script src="/js/warnung.js?v=20261226" defer></script>'''
os.makedirs('content/warnung', exist_ok=True)
open(F, 'w', encoding='utf-8').write(head + body + tail)
print('ok', F)
