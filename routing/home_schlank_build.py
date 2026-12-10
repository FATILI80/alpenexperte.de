#!/usr/bin/env python3
"""Startseite verschlanken: die langen Themen-, Wissens-, Quiz- und FAQ-Abschnitte ziehen auf /entdecken.html um;
auf der Startseite bleibt eine kompakte Themen-Übersicht. Inhalte werden unverändert verschoben, nichts gelöscht.
Idempotent: läuft nur, wenn die Abschnitte noch auf der Startseite stehen."""
import re, sys
sys.path.insert(0, 'routing')
from kern import seite

F = 'index.html'
s = open(F, encoding='utf-8').read()
a = s.find('<section class="section section--lounge" aria-labelledby="aktivitaeten-title">')
z = s.find('<section class="section" id="sterne-start"')
if a < 0 or z < 0:
    print('schon verschlankt'); sys.exit(0)
block = s[a:z]
# Startseiten-Karten-Skripte ohne Kartencontainer entfernen (laden sonst unnötig)
s = s.replace('<script src="js/routen-karte.js?v=20260604" defer></script>', '').replace('<script src="js/wildschutz-karte.js?v=20260608" defer></script>', '')

THEMEN = [('🥾', 'Wandern', '/content/wandern/index.html'), ('🚴', 'Gravel', '/gravel.html'), ('🚵', 'Mountainbike', '/content/mtb/index.html'),
          ('🧗', 'Klettern', '/content/klettern/index.html'), ('❄️', 'Winter & Rodeln', '/content/winter/index.html'), ('⛷️', 'Skigebiete', '/content/skigebiete/index.html'),
          ('🏠', 'Hütten & Almen', '/huetten.html'), ('🍽️', 'Restaurants', '/restaurants.html'), ('🛏️', 'Übernachten', '/content/uebernachten/index.html'),
          ('🌌', 'Sternenhimmel', '/content/sternenhimmel/index.html'), ('🦌', 'Tiere', '/content/fauna/index.html'), ('🌸', 'Pflanzen', '/content/botanik/index.html'),
          ('🐄', 'Almwirtschaft', '/content/almwirtschaft/index.html'), ('🏛️', 'Kultur & Geschichte', '/content/kultur_geschichte/index.html'),
          ('🎒', 'Ausrüstung', '/content/ausruestung/index.html'), ('🧥', 'Schichtenprinzip', '/content/layering/index.html'), ('⛑️', 'Sicherheit', '/content/sicherheit/index.html'),
          ('👨‍👩‍👧', 'Familie', '/content/familie/index.html'), ('🌧️', 'Schlechtwetter', '/content/schlechtwetter/index.html'), ('🚆', 'Anreise', '/anreise.html'),
          ('⛅', 'Wetter & Webcams', '/wetter-webcams.html'), ('📋', 'Packlisten', '/packlisten.html')]
kach = ''.join(f'<a href="{u}" style="display:flex;align-items:center;gap:8px;background:#fff;border:1px solid #cbd5e1;border-radius:10px;padding:10px 12px;text-decoration:none;color:#14532d;font-weight:700;">'
               f'<span style="font-size:1.3rem;">{e}</span>{t}</a>' for e, t, u in THEMEN)
KOMPAKT = ('<!--HOME-THEMEN-START--><section id="themen" style="max-width:1100px;margin:26px auto;padding:0 16px;">'
           '<h2 style="color:#14532d;font-size:1.45rem;margin:0 0 4px;">🗂️ Alle Themen</h2>'
           '<p style="color:#4b5563;margin:0 0 12px;">Jede Kategorie mit eigener Seite, Touren und Kompendium.</p>'
           f'<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:8px;">{kach}</div>'
           '<p style="margin:14px 0 0;"><a href="/entdecken.html" style="display:inline-block;background:#14532d;color:#fff;font-weight:700;padding:10px 16px;border-radius:8px;text-decoration:none;">'
           'Mehr entdecken: Naturwissen, Klassiker-Routen, DAV-Hütten, Schwurbel-Alarm, Quiz &amp; FAQ →</a></p></section><!--HOME-THEMEN-ENDE-->\n')
s = s[:a] + KOMPAKT + s[z:]
open(F, 'w', encoding='utf-8').write(s)

seite('entdecken.html', 'Entdecken – Themen, Naturwissen, Quiz und FAQ rund um den Spitzingsee',
      '🧭 Entdecken rund um Spitzingsee und Schliersee',
      'Alles, was früher auf der Startseite stand: Aktivitäten, Hütten, Naturwissen, Klassiker-Routen, DAV-Hütten, Schwurbel-Alarm, das große Quiz und die häufigen Fragen.',
      '', [('aktivitaeten-title', 'Aktivitäten'), ('fauna-title', 'Natur'), ('toprouten-title', 'Klassiker'), ('schwurbel-title', 'Schwurbel-Alarm'), ('faq-title', 'FAQ')],
      block, 'Themen, Naturwissen, Klassiker-Routen, DAV-Hütten, Schwurbel-Alarm, Quiz und FAQ zum Spitzingsee und Mangfallgebirge.',
      'Entdecken', 'Zurück zur <a href="/">Startseite</a>')
import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
print('Startseite verschlankt, verschoben:', len(block), 'Zeichen')
