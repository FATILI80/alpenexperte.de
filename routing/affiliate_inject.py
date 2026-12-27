#!/usr/bin/env python3
"""Fügt passende Amazon-Partnerlinks (Anzeige) idempotent vor den Quellen ein.
Wird am Ende der jeweiligen Builder aufgerufen; Marker <!--AFF--> ... <!--/AFF-->."""
import os, re
from urllib.parse import quote_plus
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AMZ = lambda s: f'https://www.amazon.de/s?k={quote_plus(s)}&amp;linkCode=ll2&amp;tag=bb8ozi-21'
SEITEN = {
 'content/winter/rodeln-familie.html': ('Fürs Rodeln', [('Rodel / Holzschlitten','Rodel Holzschlitten'),('Helm für Kinder','Kinder Skihelm'),('Stirnlampe','Stirnlampe'),('Grödel für den Aufstieg','Grödel Schuhspikes')]),
 'content/winter/firstalm-rodelbahn.html': ('Für den Abend an der Firstalm', [('Stirnlampe mit Rotlicht','Stirnlampe Rotlicht'),('Warme Handschuhe','Winterhandschuhe wasserdicht'),('Sitzkissen','Sitzkissen Outdoor'),('Grödel','Grödel Schuhspikes'),('Helm','Skihelm')]),
 'content/winter/lawinenkunde-grundlagen.html': ('Notfallausrüstung', [('LVS-Gerät','LVS Gerät'),('Lawinensonde','Lawinensonde'),('Lawinenschaufel','Lawinenschaufel'),('Erste-Hilfe-Set','Erste Hilfe Set Bergsport')]),
 'content/winter/skitouren-anfaenger.html': ('Für die ersten Skitouren', [('LVS-Set','LVS Set Sonde Schaufel'),('Steigfelle','Steigfelle Skitouren'),('Harscheisen','Harscheisen'),('Tourenrucksack','Skitourenrucksack'),('Stirnlampe','Stirnlampe')]),
 'content/wandern/mit-hund.html': ('Für Touren mit Hund', [('Hundeleine','Hundeleine 2 m'),('Hundegeschirr','Hundegeschirr Wandern'),('Pfotenschutz','Pfotenschutz Hund'),('Faltnapf','Faltnapf Hund'),('Kotbeutel','Kotbeutel Hund')]),
 'content/sternenhimmel/sonne-licht.html': ('Für Sonnenaufgang & Alpenglühen', [('Fernglas','Fernglas 8x42'),('Kamerastativ','Kamerastativ'),('Stirnlampe mit Rotlicht','Stirnlampe Rotlicht'),('Thermoskanne','Thermoskanne 1 Liter')]),
 'content/fauna/index.html': ('Zum Beobachten', [('Fernglas','Fernglas 8x42'),('Vogelbestimmungsbuch','Vögel bestimmen Buch'),('Tierspuren-Buch','Tierspuren bestimmen Buch')]),
 'content/botanik/index.html': ('Zum Bestimmen', [('Alpenblumen-Bestimmungsbuch','Alpenblumen bestimmen Buch'),('Einschlaglupe','Einschlaglupe')]),
 'content/natur/index.html': ('Zum Nachlesen & Hinschauen', [('Gesteine bestimmen (Buch)','Gesteine bestimmen Buch'),('Geologie der Alpen (Buch)','Geologie der Alpen Buch'),('Einschlaglupe','Einschlaglupe')]),
 'content/kultur_geschichte/spitzing-chronik.html': ('Bücher zur Region', [('Spitzingsee','Spitzingsee Buch'),('Schliersee','Schliersee Geschichte Buch'),('Tegernsee','Tegernsee Geschichte Buch')]),
 'content/kultur_geschichte/index.html': ('Bücher zur Region', [('Schliersee','Schliersee Geschichte Buch'),('Tegernsee','Tegernsee Geschichte Buch'),('Bayerisches Brauchtum','Bayerisches Brauchtum Buch')]),
 'content/almkultur/index.html': ('Zum Weiterlesen', [('Almen in Bayern (Buch)','Almen Bayern Buch'),('Almkochbuch','Almküche Kochbuch')]),
 'content/regional/index.html': ('Für die Tourenplanung', [('Wanderführer Tegernsee/Schliersee','Wanderführer Tegernsee Schliersee'),('Alpenvereinskarte Mangfallgebirge','Alpenvereinskarte Mangfallgebirge')]),
 'wetter-webcams.html': ('Gegen Wetterumschwünge', [('Regenjacke','Regenjacke wasserdicht Wandern'),('Wanderschirm','Trekkingschirm'),('Uhr mit Höhenmesser/Barometer','Outdoor Uhr Barometer Höhenmesser')]),
}
# Persönliche Ausrüstung (nur was Fatih selbst angegeben hat, Stand 1.12.2026)
ERFAHRUNG = {
 'content/ausruestung/index.html': ('before', r'<h2 id="rucksack"', 'Aus der Praxis an der Alm',
   'Im Alltag bewährt: <strong>adidas Terrex</strong> – Schuhe, Jacken, Hosen. Bei Schuhen lohnt eine <strong>Gore-Tex-Membran</strong>. Bei den Gästen der Alm ist Terrex am häufigsten zu sehen, dazu oft <strong>Patagonia</strong>. Das ist persönliche Erfahrung, kein Test: Welcher Schuh passt, entscheidet dein Fuß – anprobieren, am besten nachmittags und mit Wandersocken.',
   [('Terrex Wanderschuhe Gore-Tex','adidas Terrex Gore-Tex Wanderschuhe'),('Terrex Jacken','adidas Terrex Jacke'),('Terrex Hosen','adidas Terrex Wanderhose'),('Patagonia','Patagonia Outdoor Jacke')]),
 'content/layering/index.html': ('before', r'<h2 id="quellen"', 'Aus der Praxis an der Alm',
   'Alle drei Schichten – Funktionsshirt, Fleece bzw. Isolationsjacke und Hardshell – haben sich hier von <strong>adidas Terrex</strong> bewährt. Bei den Gästen auf der Alm ist außerdem oft <strong>Patagonia</strong> zu sehen. Entscheidend ist nicht die Marke, sondern dass die Schichten zusammen funktionieren.',
   [('Terrex Funktionsshirt','adidas Terrex Funktionsshirt'),('Terrex Fleece','adidas Terrex Fleecejacke'),('Terrex Hardshell Gore-Tex','adidas Terrex Gore-Tex Jacke'),('Patagonia','Patagonia Fleece Jacke')]),
 'content/wandern/index.html': ('after', r'<!--ERF-ANKER-->', 'Womit ich unterwegs bin',
   'Auf all diesen Touren trage ich <strong>adidas Terrex</strong>, die Schuhe immer mit <strong>Gore-Tex</strong>. Bei Gästen sehe ich Terrex am häufigsten, dazu oft <strong>Patagonia</strong>.',
   [('Terrex Wanderschuhe Gore-Tex','adidas Terrex Gore-Tex Wanderschuhe'),('Terrex Bekleidung','adidas Terrex Outdoor Bekleidung'),('Patagonia','Patagonia Outdoor')]),
 'gravel.html': ('after', r'<!--ERF-ANKER-->', 'Womit ich fahre',
   'Auf meinen Touren fahre ich <strong>40 mm breite Reifen</strong> – breit genug für die Schotterabfahrten in die Valepp, schmal genug für die Asphalt-Verbindungen. Eine bestimmte Reifenmarke empfehle ich bewusst nicht.',
   [('Gravel-Reifen 40 mm','Gravel Reifen 40 mm')]),
 'content/winter/ausruestung-winter.html': ('before', r'<h2[^>]*>Quellen', 'Aus der Praxis an der Firstalm',
   'Im Winter trage ich <strong>adidas Terrex</strong> von Kopf bis Fuß, die Schuhe mit <strong>Gore-Tex</strong>. Bei <strong>Grödeln</strong> und <strong>Stirnlampen</strong> habe ich dagegen keine Lieblingsmarke und wechsle ständig: Die Grödel müssen auf dem vereisten Weg greifen, die Stirnlampe muss den Weg ausleuchten – mehr braucht es auf dem Weg zur Alm nicht. Für Skitouren und steiles Gelände gelten strengere Anforderungen.',
   [('Terrex Winterschuhe Gore-Tex','adidas Terrex Winterschuhe Gore-Tex'),('Terrex Winterjacke','adidas Terrex Winterjacke'),('Grödel','Grödel Schuhspikes'),('Stirnlampe','Stirnlampe')]),
 'content/winter/schneeschuh/index.html': ('before', r'</main>', 'Aus der Praxis an der Firstalm',
   'Im Schnee bewährt: <strong>adidas Terrex</strong> mit <strong>Gore-Tex</strong>-Schuhen. Grödel und Stirnlampe: keine feste Marke – Hauptsache, sie greifen bzw. leuchten den Weg aus.',
   [('Terrex Winterschuhe Gore-Tex','adidas Terrex Winterschuhe Gore-Tex'),('Grödel','Grödel Schuhspikes')]),
 'packlisten.html': ('before', r'<h2[^>]*>[^<]*Quellen', 'Aus der Praxis an der Alm',
   'Kleidung und Schuhe: komplett <strong>adidas Terrex</strong>, Schuhe immer mit Gore-Tex. Gravel: 40-mm-Reifen. Grödel und Stirnlampe: keine feste Marke – Hauptsache, sie greifen bzw. leuchten den Weg aus. Bei Gästen auf der Alm ist neben Terrex oft Patagonia zu sehen.',
   [('Terrex Gore-Tex Schuhe','adidas Terrex Gore-Tex Wanderschuhe'),('Terrex Bekleidung','adidas Terrex Outdoor Bekleidung'),('Gravel-Reifen 40 mm','Gravel Reifen 40 mm'),('Patagonia','Patagonia Outdoor')]),
}
def erf_box(titel, text, links):
    return ('<!--ERF--><aside style="background:#f0fdf4;border:1px solid #bbf7d0;border-left:5px solid #15803d;border-radius:12px;padding:14px 16px;margin:18px auto;max-width:1100px;color:#1f2933;">'
            f'<strong style="color:#14532d;">🏔️ {titel}</strong><p style="margin:6px 0 10px;line-height:1.55;">{text}</p>'
            '<div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;"><span style="background:#6c757d;color:#fff;padding:2px 7px;border-radius:4px;font-size:.72rem;font-weight:700;">Anzeige</span>'
            + ''.join(f'<a href="{AMZ(q)}" target="_blank" rel="sponsored noopener" style="display:inline-block;padding:6px 12px;border-radius:999px;background:#fff;border:1px solid #15803d;color:#14532d;font-weight:600;font-size:.88rem;text-decoration:none;">{t} →</a>' for t,q in links)
            + '</div></aside><!--/ERF-->')
def box(titel, links):
    return ('<!--AFF--><aside style="background:#f8fafc;border:1px solid #e2e8f0;border-left:5px solid #f59e0b;border-radius:12px;padding:14px 16px;margin:22px 0;color:#1f2933;">'
            f'<div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;"><span style="background:#6c757d;color:#fff;padding:2px 7px;border-radius:4px;font-size:.72rem;font-weight:700;">Anzeige</span><strong style="color:#14532d;">🛒 {titel}</strong></div>'
            '<div style="display:flex;flex-wrap:wrap;gap:8px;">'
            + ''.join(f'<a href="{AMZ(q)}" target="_blank" rel="sponsored noopener" style="display:inline-block;padding:7px 12px;border-radius:999px;background:#fff;border:1px solid #f59e0b;color:#92400e;font-weight:600;font-size:.9rem;text-decoration:none;">{t} →</a>' for t,q in links)
            + '</div><p style="font-size:.8rem;color:#4b5563;margin:8px 0 0;">Partnerlinks zu einer Amazon-Suche – keine bestimmte Marke. Kaufst du darüber, erhält alpenexperte.de eine Provision; der Preis ändert sich nicht. <a href="/packlisten.html">Zu den Packlisten</a></p></aside><!--/AFF-->')
def main():
    for rel,(titel,links) in SEITEN.items():
        p=os.path.join(ROOT,rel); s=open(p,encoding='utf-8').read()
        s=re.sub(r'<!--AFF-->.*?<!--/AFF-->','',s,flags=re.S)
        m=re.search(r'<h2[^>]*>[^<]*Quellen[^<]*</h2>',s)
        pos=m.start() if m else s.rfind('</main>')
        s=s[:pos]+box(titel,links)+s[pos:]
        open(p,'w',encoding='utf-8').write(s)
def erfahrung():
    for rel,(wo,muster,titel,text,links) in ERFAHRUNG.items():
        p=os.path.join(ROOT,rel); s=open(p,encoding='utf-8').read()
        s=re.sub(r'<!--ERF-->.*?<!--/ERF-->','',s,flags=re.S)
        m=re.search(muster,s)
        if not m: print('ERF: Anker fehlt',rel); continue
        pos=m.start() if wo=='before' else m.end()
        s=s[:pos]+erf_box(titel,text,links)+s[pos:]
        open(p,'w',encoding='utf-8').write(s)
_main=main
def main():
    _main(); erfahrung()
if __name__=='__main__': main(); print('affiliate ok', len(SEITEN))
