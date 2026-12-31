#!/usr/bin/env python3
"""Wöchentlicher Test der echten Website wie ein Besucher am Handy (.github/workflows/wochentest.yml). Exit-Code 1, wenn etwas nicht geht.
Ein zweiter Versuch nach zwei Minuten verhindert Fehlalarme bei kurzen Ausfällen. Jede Zeile beginnt mit OK, FEHLER oder HINWEIS."""
import os, re, sys, time
from playwright.sync_api import sync_playwright
B = os.environ.get('SEITE', 'https://alpenexperte.de')
LADE = re.compile(r'(wird|werden)\s+(gerade\s+)?(geladen|berechnet)|\blade\s+\w+', re.I)
def text(pg, wahl, muss=None, mind=12):
    """Element muss sichtbaren Text haben, keinen Ladehinweis mehr zeigen und (falls angegeben) das Muster enthalten"""
    t = ''
    for _ in range(20):
        t = pg.evaluate("w=>{const e=document.querySelector(w);return e?e.textContent.replace(/\\s+/g,' ').trim():null}", wahl)
        if t is None: return f'{wahl} fehlt auf der Seite'
        if len(t) >= mind and not LADE.search(t) and (not muss or re.search(muss, t)): return None
        pg.wait_for_timeout(1000)
    return f'{wahl} zeigt nach 20 s: „{t[:120]}“'
def gemalt(pg, wahl):
    """Zeichenfläche muss mehr als eine Farbe haben"""
    for _ in range(15):
        n = pg.evaluate("""w=>{const c=[...document.querySelectorAll(w)].find(c=>c.width>50&&c.height>50);if(!c)return -1;let k;try{k=c.getContext('2d').getImageData(0,0,c.width,c.height).data}catch(e){return -2}
          const s=new Set();for(let i=0;i<k.length;i+=404)s.add((k[i]<<16)+(k[i+1]<<8)+k[i+2]);return s.size}""", wahl)
        if n > 3 or n == -2: return None
        pg.wait_for_timeout(1000)
    return f'{wahl} ist leer ({n} Farben)'
def auf(pg, wahl): pg.evaluate("w=>{let e=document.querySelector(w);while(e){if(e.tagName==='DETAILS')e.open=true;e=e.parentElement}document.querySelector(w)?.scrollIntoView()}", wahl)
def menue(pg):
    pg.locator('button[aria-haspopup=dialog]').first.click(timeout=8000)
    n = pg.evaluate("[document.querySelectorAll('#menue details').length,document.querySelectorAll('#menue details a').length]")
    return None if n[0] >= 5 and n[1] >= 40 else f'Menü hat nur {n[0]} Gruppen und {n[1]} Links'
def start(pg): return [text(pg, w) for w in ['#l-wetter', '#l-lawine'] + ([] if pg.evaluate("document.querySelector('#l-rodeln')?.hidden") else ['#l-rodeln'])] + [menue(pg)]
def ampel(pg): auf(pg, '#wh-ampel'); return [text(pg, '#wh-ampel', mind=20)]
def wetter(pg): auf(pg, '#nk-box'); a = [text(pg, '#ms-out', r'\d.*°'), gemalt(pg, '#nk-box canvas') if pg.evaluate("!!document.querySelector('#nk-box canvas')") else text(pg, '#nk-box')]; return a
def sterne(pg):
    auf(pg, '#himmel-heute'); auf(pg, '#lern-karte'); pg.wait_for_timeout(1500)
    return [text(pg, '#himmel-heute', r'über den Berg|Bergkante'), gemalt(pg, '#lern-karte')]
def berg(pg): n = pg.evaluate("document.querySelectorAll('#pa-s *').length"); return [None if n > 100 else f'Rundumblick zeichnet nur {n} Teile']
def tuerkisch(pg): return [text(pg, 'main', '112'), None if pg.evaluate("document.querySelectorAll('.sprachzeile a').length") >= 3 else 'Sprachzeile fehlt']
TESTS = [('Startseite und Menü', '/', start), ('Rodel-Ampel', '/content/winter/index.html', ampel), ('Wetter und Radar', '/wetter-webcams.html', wetter), ('Sternkarte und Heute Nacht', '/content/sternenhimmel/index.html', sterne),
         ('Welcher Berg ist das', '/content/panorama/index.html', berg), ('Türkische Seite', '/content/tr/guvenlik.html', tuerkisch)]
def lauf(b, name, pfad, f):
    c = b.new_context(viewport={'width': 412, 'height': 900}, locale='de-DE', timezone_id='Europe/Berlin'); pg = c.new_page(); js = []
    pg.on('pageerror', lambda e: js.append(str(e)[:160]))
    try:
        r = pg.goto(B + pfad, wait_until='load', timeout=45000)
        if not r or r.status != 200: return [f'HTTP {r.status if r else "?"}']
        pg.wait_for_timeout(2500); m = [x for x in f(pg) if x]
        return m + ['Skriptfehler: ' + x for x in js]
    except Exception as e: return [str(e).split('\n')[0][:200]]
    finally: c.close()
with sync_playwright() as p:
    b = p.chromium.launch(channel=os.environ.get('BROWSER') or None); offen = TESTS
    for runde in (1, 2):
        rest = []
        for t in offen:
            m = lauf(b, *t)
            if m: rest.append(t); print(('HINWEIS' if runde == 1 else 'FEHLER'), t[0], '|', ' · '.join(m), flush=True)
            else: print('OK', t[0], flush=True)
        offen = rest
        if not offen: break
        if runde == 1: time.sleep(int(os.environ.get('PAUSE', 120)))
    b.close()
print(f'ERGEBNIS Live-Test: {len(TESTS) - len(offen)} von {len(TESTS)} in Ordnung'); sys.exit(1 if offen else 0)
