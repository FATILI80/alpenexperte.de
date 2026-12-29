"""Gemeinsame Teile der beiden Seen-Seiten (tegernsee_build.py, schliersee_build.py): Heute-Kasten, Zeit bis Sonnenuntergang, gezeichnete Karte,
Sonne am Ufer, Berge auf dem Foto, Wassertemperatur übers Jahr. Dazu gehört js/seetag.js.
Feste Daten: seen_karte.json (Umrisse aus OpenStreetMap, Stand 29.12.2026), seen_daten.json (Berghorizont je Uferplatz aus Copernicus GLO-30,
Wassertemperatur 2016 bis 2026 vom Gewässerkundlichen Dienst: je Woche unteres Zehntel, Mitte, oberes Zehntel)."""
import json, math, html, re
E = lambda t: html.escape(t, quote=True)
KARTE = json.load(open('routing/seen_karte.json', encoding='utf-8')); FEST = json.load(open('routing/seen_daten.json', encoding='utf-8'))
CSS = '''<style>.sh{background:#17352a;color:#fff;border-radius:6px;padding:4px 16px;margin:16px 0 8px}html.neu main .sh{scroll-margin-top:122px}.sh>div{border-top:1px solid #3d5c4d;padding:13px 0 12px}.sh>div:first-child{border-top:0}
.sh .z{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:0 14px}.sh span{font-size:1rem;color:#dce8de}.sh b{font-size:1.32rem;line-height:1.25;color:#fff}.sh p{margin:3px 0 0;font-size:.96rem;line-height:1.45;color:#fff}.sh a{color:#fff!important;text-decoration:underline!important}
@media(min-width:760px){.sh{display:grid;grid-template-columns:1fr 1fr;column-gap:40px}.sh>div:nth-child(2){border-top:0}}
.ts-t{border-top:1px solid #b9c6b8}.ts-t:last-of-type{border-bottom:1px solid #b9c6b8}.ts-t summary{cursor:pointer;padding:14px 34px 14px 0;position:relative;list-style:none}.ts-t summary::-webkit-details-marker{display:none}.ts-t summary::after{content:"";position:absolute;right:6px;top:22px;width:9px;height:9px;border:solid #17352a;border-width:0 2px 2px 0;transform:rotate(45deg)}.ts-t[open] summary::after{transform:rotate(225deg);top:27px}
.ts-t summary strong{display:block;font-size:1.15rem;line-height:1.3}.ts-t summary span{display:block;margin-top:2px;line-height:1.45}.ts-t ol{margin:0 0 10px;padding-left:1.4em;line-height:1.55}.ts-t li{margin:0 0 6px}.ts-t>p{margin:0 0 12px;line-height:1.55}
.ts-w{list-style:none!important;margin:10px 0;padding:0!important}.ts-w li{border-top:1px solid #b9c6b8;padding:12px 0;line-height:1.5}.ts-w strong{display:block;font-size:1.08rem}.ts-w .warn{color:#8a3b12}
.ts-f{width:100%;border-collapse:collapse;margin:10px 0}.ts-f th,.ts-f td{text-align:left;padding:9px 6px 9px 0;border-bottom:1px solid #b9c6b8;vertical-align:top;line-height:1.35}.ts-f td+td,.ts-f th+th{white-space:nowrap;text-align:right;padding:9px 0 9px 14px}.ts-f tr.g td{font-weight:700}
.st-a{list-style:none!important;margin:12px 0 10px;padding:0!important}.st-a li{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:4px 14px;border-top:1px solid #b9c6b8;padding:12px 0;line-height:1.4}.st-a div{flex:1 1 12em}.st-a strong{display:block;font-size:1.08rem}.st-a b{background:#17352a;color:#fff;border-radius:6px;padding:7px 11px;font-size:1rem;line-height:1.25}.st-a b.eng{background:#8a4f0c}.st-a b.aus{background:#d3dbd1;color:#33463b}
.st-a .zu{display:block}
.pl{list-style:none!important;margin:10px 0;padding:0!important}.pl li{display:flex;justify-content:space-between;align-items:baseline;gap:4px 16px;border-top:1px solid #b9c6b8;padding:11px 0;line-height:1.45}.pl strong{display:block}.pl b{flex:none;text-align:right;font-size:1.08rem;line-height:1.35}.pl li.warn strong,.pl li.warn b{color:#8a3b12}
.so-r{border-top:1px solid #b9c6b8;padding:11px 0 12px}.so-r p{display:flex;flex-wrap:wrap;justify-content:space-between;gap:0 12px;margin:0 0 7px;line-height:1.35}.so-r p span{white-space:nowrap}.so-b{position:relative;height:12px;border-radius:6px;background:#ccd6ca;overflow:hidden}.so-b i{position:absolute;top:0;bottom:0;background:#c47f1d}.so-b u{position:absolute;top:0;bottom:0;width:3px;margin-left:-1px;background:#17352a}.so-u{position:relative;height:1.4em;font-size:.85rem;margin-top:3px}.so-u span{position:absolute;transform:translateX(-50%)}
.so-f{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:12px 0}.so-f label{display:flex;flex-wrap:wrap;align-items:center;gap:8px}.so-f input{min-height:44px;padding:0 10px;border:1px solid #8b9d8d;border-radius:6px;background:#f6f9f4;color:#17352a;font-size:1rem}
.kn{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}.kn button{min-height:44px;padding:0 14px;border:1px solid #17352a;border-radius:6px;background:#f6f9f4;color:#17352a;font-weight:600;font-size:1rem;cursor:pointer}.kn button[aria-pressed=true]{background:#17352a;color:#fff}
.ka{max-width:620px;margin:0 0 8px;border:1px solid #b9c6b8;border-radius:6px;overflow:hidden;background:#f1f4ee}.ka svg{display:block;width:100%;height:auto}.ka-m{cursor:pointer}.ka-m[hidden]{display:none}.ka-m.an circle.r{fill:#8a4f0c}.ka-m:focus{outline:none}.ka-m:focus-visible circle.r{stroke:#8a4f0c;stroke-width:3}#ka-i{min-height:3.2em;margin:0 0 10px;line-height:1.5}
.be{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:12px 0 0;border-radius:6px}.be>div{position:relative}.be img{display:block;width:100%;height:auto;border-radius:0!important}.be span{position:absolute;transform:translate(-50%,-100%);display:flex;flex-direction:column;align-items:center}.be span b{display:flex;align-items:center;justify-content:center;min-width:26px;height:26px;border-radius:6px;background:#fff;color:#17352a;font:700 15px/1 'Schibsted Grotesk',system-ui,sans-serif}.be span::after{content:"";width:2px;height:13px;background:#fff}
.be-l{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,15em),1fr));gap:2px 24px;margin:10px 0 8px;line-height:1.5}
.wa{max-width:680px;margin:12px 0 4px}.wa svg{display:block;width:100%;height:auto}.kl{font-size:.9rem;line-height:1.5}
.mehr{border:1px solid #b9c6b8;margin:10px 0;padding:0 14px}.mehr summary{cursor:pointer;padding:12px 0;font-weight:600}.mehr[open]{padding-bottom:12px}.mehr>.pl:first-of-type,.mehr>.ts-f{margin-top:0}.mehr>.pl li:first-child{border-top:0}
.zwei{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:12px 0 0;max-width:640px}.zwei figure{margin:0}.zwei img{display:block;width:100%;height:auto;border-radius:6px}.zwei figcaption{margin-top:6px;line-height:1.35}.zwei strong{display:block}.zwei+.kl,.kl+p{margin-top:10px}</style>'''

def HEUTE(zeilen):
    """zeilen: (id, Name, Platzhalter, Zusatz)"""
    return '<div class="sh" id="jetzt">' + ''.join(f'<div><div class="z"><span>{n}</span><b id="ts-{i}">{w}</b></div><p id="ts-{i}2">{t}</p></div>' for i, n, w, t in zeilen) + '</div>'

def IDEE(t, satz, schritte, ende='', offen=False):
    return (f'<details class="ts-t"{" open" if offen else ""}><summary><strong>{t}</strong><span>{satz}</span></summary><ol>' + ''.join(f'<li>{s}</li>' for s in schritte) + f'</ol>{ende}</details>')

def HU(a, n, t): return f'<li><strong><a href="/huetten.html#{a}">{n.replace(" m", chr(160) + "m")}</a></strong>{t}</li>'
def LI(t, x, k=''): return f'<li><strong{" class=" + chr(34) + k + chr(34) if k else ""}>{t}</strong>{x}</li>'
def PL(zeilen):
    """Liste mit Wert rechts: (Name, Zusatz, Wert[, warn])"""
    return '<ul class="pl">' + ''.join(f'<li{" class=" + chr(34) + "warn" + chr(34) if len(z) > 3 else ""}><div><strong>{z[0]}</strong>{z[1]}</div><b>{z[2]}</b></li>' for z in zeilen) + '</ul>'
def MEHR(titel, inhalt): return f'<details class="mehr"><summary>{titel}</summary>{inhalt}</details>'
def T(kopf, zeilen, letzte=False):
    return ('<table class="ts-f"><thead><tr>' + ''.join(f'<th scope="col">{k}</th>' for k in kopf) + '</tr></thead><tbody>'
            + ''.join(f'<tr{" class=" + chr(34) + "g" + chr(34) if letzte and i == len(zeilen) - 1 else ""}>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for i, r in enumerate(zeilen)) + '</tbody></table>')

def std(minuten): return f'{minuten} Min.' if minuten < 60 else f'{minuten // 60}:{minuten % 60:02d} Std.'
def ZEIT(zeilen):
    """zeilen: dict(t Titel, x Zusatz, min Gehzeit in Minuten, href, zu Wochentage mit Ruhetag (0 = Sonntag)); bei Seilbahnen statt min: bis 'HH:MM[,HH:MM]' späteste Auffahrt (Winter, Sommer), ende letzter Tag, für den das gilt"""
    aus = []
    for z in zeilen:
        a = f' data-min="{z["min"]}"' if 'min' in z else f' data-bis="{z["bis"]}"'
        if z.get('ende'): a += f' data-ende="{z["ende"]}"'
        if z.get('zu'): a += ' data-zu="' + ','.join(map(str, z['zu'])) + '"'
        t = f'<a href="{z["href"]}">{z["t"]}</a>' if z.get('href') else z['t']
        aus.append(f'<li{a}><div><strong>{t}</strong>{z["x"]}</div><b>{std(z["min"]) if "min" in z else "nach Fahrplan"}</b></li>')
    return '<ul class="st-a" id="st">' + ''.join(aus) + '</ul>'

BILD = {'wc': '<text y="3" font-size="8.4" font-weight="800" text-anchor="middle">WC</text>', 'p': '<text y="4.3" font-size="12.5" font-weight="800" text-anchor="middle">P</text>',
        'bad': '<path d="M-5.5-1.6q1.4-1.6 2.75 0t2.75 0 2.75 0 2.75 0M-5.5 2.2q1.4-1.6 2.75 0t2.75 0 2.75 0 2.75 0" fill="none" stroke="#fff" stroke-width="1.5"/>',
        'spiel': '<path d="M-4.6-5V4.6M-1.8-5V4.6M-4.6-2.6h2.8M-4.6.8h2.8M-1.8-4.6C1.4-4.4 1 3.6 5.4 4" fill="none" stroke="#fff" stroke-width="1.5" stroke-linecap="round"/>',
        'schiff': '<path d="M-6 1.4H6L4.2 4.8H-4.2ZM-2.8.4V-2.6H2.8V.4ZM-.7-3.4V-5.6H.7V-3.4Z"/>', 'bahn': '<path fill-rule="evenodd" d="M-3.8-5.4h7.6a1 1 0 0 1 1 1V1.8a1 1 0 0 1-1 1h-7.6a1 1 0 0 1-1-1v-6.2a1 1 0 0 1 1-1ZM-3.4-4V-.8H3.4V-4ZM-4 3.6h1.7L-3.6 5.6H-5.3ZM2.3 3.6H4L5.3 5.6H3.6Z"/>'}
BILD['wasser'] = '<path d="M0-6C2.6-2.6 4-.6 4 1.6A4 4 0 0 1-4 1.6C-4-.6-2.6-2.6 0-6Z"/>'
BILD['boot'] = '<path d="M-6.4 .6H6.4L4.4 4.2H-4.4ZM-1.4-5.4 5.6-1.2 4.9-.2-2-4.4Z"/>'
BILD['seil'] = '<path d="M-6.2-4.2 6.2-6 6.3-5-6.1-3.2ZM-.6-5H.6V-2H-.6ZM-4-2H4a1 1 0 0 1 1 1V4a1 1 0 0 1-1 1H-4a1 1 0 0 1-1-1V-1a1 1 0 0 1 1-1Z"/>'
THEMEN = [('wc', 'Toiletten'), ('p', 'Parken'), ('bad', 'Baden'), ('spiel', 'Spielplätze'), ('boot', 'Boote'), ('fahrt', 'Schiff und Bahn')]
def KARTEN(see, punkte, namen, titel):
    """punkte: {thema: [(Name, Breite, Länge, Zusatz[, Zeichen])]}, namen: [(Text, Breite, Länge, Anker)]"""
    K = KARTE[see]; x0, y0, x1, y1 = K['rahmen']; c = math.cos(math.radians((y0 + y1) / 2)); k = 360 / ((x1 - x0) * c); H = K['hoehe']
    f = lambda la, lo: ((lo - x0) * c * k, (y1 - la) * k)
    s = [f'<svg viewBox="0 0 360 {H:.0f}" role="group" aria-label="{E(titel)}" font-family="Schibsted Grotesk,system-ui,sans-serif">',
         f'<path d="{K["ort"]}" fill="#dfe5da"/><path d="{K["fluss"]}" fill="none" stroke="#a9c7cf" stroke-width="2"/><path d="{K["see"]}" fill="#a9c7cf"/><path d="{K["insel"]}" fill="#f1f4ee"/>',
         f'<path d="{K["strasse"]}" fill="none" stroke="#fff" stroke-width="2.4"/><path d="{K["bahn"]}" fill="none" stroke="#5c6f62" stroke-width="1.6" stroke-dasharray="5 2.5"/>',
         f'<path d="{K["weg"]}" fill="none" stroke="#2f7a52" stroke-width="2" stroke-linejoin="round"/>']
    for t, la, lo, an in namen:
        x, y = f(la, lo); s.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="12.5" font-weight="600" fill="#33463b" text-anchor="{an}" stroke="#f1f4ee" stroke-width="3" paint-order="stroke">{E(t)}</text>')
    liste = []
    for thema, name in THEMEN:
        P = punkte.get(thema, []); Z = [f(p[1], p[2]) for p in P]; Q = [list(z) for z in Z]
        for _ in range(400):   # Zeichen, die sich überdecken, sanft auseinanderschieben
            ruhe = True
            for i in range(len(Q)):
                for j in range(i):
                    dx, dy = Q[i][0] - Q[j][0], Q[i][1] - Q[j][1]; d = math.hypot(dx, dy) or .01
                    if d < 21:
                        ruhe = False; w = (21 - d) / 2 * .5 + .05; ux, uy = dx / d, dy / d
                        Q[i][0] += ux * w; Q[i][1] += uy * w; Q[j][0] -= ux * w; Q[j][1] -= uy * w
            for q in Q: q[0] = min(348, max(12, q[0])); q[1] = min(H - 12, max(12, q[1]))
            if ruhe: break
        for i, p in enumerate(P):
            (x, y), (u, v) = Q[i], Z[i]; art = p[4] if len(p) > 4 else thema
            strich = f'<path d="M{u - x:.1f} {v - y:.1f}L0 0" stroke="#17352a" stroke-width="1.3"/><circle cx="{u - x:.1f}" cy="{v - y:.1f}" r="2" fill="#17352a"/>' if math.hypot(u - x, v - y) > 6 else ''
            s.append(f'<g class="ka-m" data-g="{thema}" transform="translate({x:.1f} {y:.1f})" tabindex="0" role="button" aria-label="{E(p[0])}" data-t="{E(p[0])}" data-x="{E(p[3])}" data-o="{p[1]:.5f},{p[2]:.5f}"{"" if thema == "wc" else " hidden"}>'
                     f'{strich}<circle r="15" fill="transparent"/><circle class="r" r="10" fill="#17352a" stroke="#fff" stroke-width="1.2"/><g fill="#fff">{BILD[art]}</g></g>')
        liste.append(f'<p style="margin:10px 0 2px"><strong>{name}</strong></p><ul>' + ''.join(f'<li><a href="https://www.google.com/maps/search/?api=1&amp;query={p[1]:.5f},{p[2]:.5f}" target="_blank" rel="noopener">{E(p[0])}</a>{": " + E(p[3]) if p[3] else ""}</li>' for p in P) + '</ul>')
    s.append('</svg>')
    return ('<div class="kn" id="ka-k">' + ''.join(f'<button type="button" data-g="{g}" aria-pressed="{"true" if g == "wc" else "false"}">{n}</button>' for g, n in THEMEN) + '</div>'
            '<div class="ka" id="ka">' + ''.join(s) + '</div><p id="ka-i" aria-live="polite">Tippe auf ein Zeichen in der Karte.</p><details class="mehr"><summary>Alles als Liste</summary>' + ''.join(liste) + '</details>')

def SONNE(): return ('<div class="kn" id="so-k"><button type="button" data-s="abend" aria-pressed="true">Abendsonne</button><button type="button" data-s="frueh" aria-pressed="false">Morgensonne</button></div>'
                     '<div id="so"><p>Die Zeiten werden im Browser gerechnet, dafür muss JavaScript an sein.</p></div><div class="so-f"><label>Anderer Tag <input type="date" id="so-t"></label></div>')

def BERGE(bild, alt, breite, hoehe, minbreite, pins, unter):
    """pins: (Name, Höhe, x, y) in Bildpunkten des Fotos"""
    return (f'<div class="be" tabindex="0" role="region" aria-label="{E(alt)}"><div style="min-width:{minbreite}px"><img src="/images/{bild}" alt="{E(alt)}" width="{breite}" height="{hoehe}" loading="lazy">'
            + ''.join(f'<span style="left:{100 * x / breite:.1f}%;top:{100 * (y - 4) / hoehe:.1f}%" aria-hidden="true"><b>{i}</b></span>' for i, (n, h, x, y) in enumerate(pins, 1)) + '</div></div>'
            + '<ol class="be-l">' + ''.join(f'<li>{n}, {h} m</li>' for n, h, x, y in pins) + f'</ol><p class="kl">{unter}</p>')

MON = ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember']
def WASSER(see, name, anderer, name2):
    W, V = FEST[see]['wasser'], FEST[anderer]['wasser']; X = lambda t: 26 + t / 365 * 328; Y = lambda g: 178 - g * 6.5
    L = lambda A, i: 'L'.join(f'{X(w * 7):.1f} {Y(a[i]):.1f}' for w, a in enumerate(A)); z = lambda n: f'{n:.1f}'.replace('.', ',')
    s = [f'<svg viewBox="0 0 360 200" role="img" aria-label="Wassertemperatur im Lauf des Jahres, {name} und {name2}" font-family="Schibsted Grotesk,system-ui,sans-serif" font-size="12" fill="#33463b">']
    for g in (0, 5, 10, 15, 20, 25): s.append(f'<path d="M26 {Y(g):.1f}H354" stroke="{"#8b9d8d" if g == 20 else "#c9d3c7"}" stroke-width="1"/><text x="21" y="{Y(g) + 4:.1f}" text-anchor="end">{g}</text>')
    s.append(f'<path d="M{L(W, 2)}L' + 'L'.join(f'{X(w * 7):.1f} {Y(W[w][0]):.1f}' for w in range(len(W) - 1, -1, -1)) + 'Z" fill="#a9c7cf"/>')
    s.append(f'<path d="M{L(V, 1)}" fill="none" stroke="#8a4f0c" stroke-width="1.8" stroke-dasharray="4 3"/><path d="M{L(W, 1)}" fill="none" stroke="#17352a" stroke-width="2.4" stroke-linejoin="round"/>')
    s += [f'<text x="{X((i + .5) * 365 / 12):.0f}" y="196" text-anchor="middle">{m[0]}</text>' for i, m in enumerate(MON)]
    s.append('<g id="wa-p" hidden><path d="M0 0V0" stroke="#17352a" stroke-width="1"/><circle r="5.5" fill="#8a4f0c" stroke="#fff" stroke-width="2"/></g></svg>')
    zeilen = []
    for i, m in enumerate(MON):
        a = [W[w] for w in range(len(W)) if i * 365 / 12 <= w * 7 < (i + 1) * 365 / 12]; zeilen.append((m, f'{z(min(x[0] for x in a))} bis {z(max(x[2] for x in a))} °C'))
    return ('<div class="wa">' + ''.join(s) + f'</div><p class="kl">Grad Celsius. Linie: der übliche Wert im {name}. Fläche: so liegt er an acht von zehn Tagen. Gestrichelt: der {name2}. Punkt: der letzte Messwert.</p>'
            + MEHR('Zahlen je Monat', T(['Monat', 'üblicher Bereich'], zeilen)))

def DATEN(see, lat, lon, hoehe):
    return ('<script type="application/json" id="see-daten">' + json.dumps(dict(la=lat, lo=lon, h=hoehe, sonne=FEST[see]['sonne'], wasser=FEST[see]['wasser']), ensure_ascii=False, separators=(',', ':')) + '</script>')

def SATELLIT():
    B = lambda d, n, z, alt: f'<figure><img src="/images/satellit-{d}-2026-01-30.webp" alt="{alt}" width="600" height="780" loading="lazy"><figcaption><strong>{n}</strong>{z}</figcaption></figure>'
    return ('<div class="zwei">' + B('tegernsee', 'Tegernsee', 'offen, das Wasser ist schwarz', 'Satellitenbild vom 30. Januar 2026: der Tegernsee ist offen und dunkel') + B('schliersee', 'Schliersee', 'zugefroren und verschneit', 'Satellitenbild vom 30. Januar 2026: der Schliersee ist zugefroren und weiß') + '</div>')

def FEST_LEER(h):
    """Zahl und Einheit bleiben in einer Zeile (nicht in Zeichnungen und Skripten)."""
    return ''.join(t if i % 2 else re.sub(r'(\d) (€|km|°C|m|%|kmh|Std\.|Min\.)(?![\wäöüß])', '\\1&nbsp;\\2', t) for i, t in enumerate(re.split(r'(<svg.*?</svg>|<script.*?</script>|<style.*?</style>)', h, flags=re.S)))
