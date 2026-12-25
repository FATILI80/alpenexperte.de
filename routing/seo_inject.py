#!/usr/bin/env python3
"""SEO-Nachbearbeitung für alle indexierbaren HTML-Seiten (idempotent).

- <meta name="description"> ergänzen, wenn nur og:description vorhanden ist
- og:image / twitter:image aus dem ersten Inhaltsbild ergänzen (Fallback: Startseiten-Bild)
- zu lange <title> mechanisch kürzen (Nummer-Präfix, „| X-Kompendium“, „– mit Quellen“, Marken-Suffix)
- JSON-LD (WebPage + BreadcrumbList, Autor/Herausgeber, dateModified aus „Stand: …“) mit Marker einfügen

Wird am Ende der Builder aufgerufen (import seo_inject; seo_inject.main()) und kann einzeln laufen.
"""
import html, json, os, re, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://alpenexperte.de'
FALLBACK_IMG = '/images/obere-firstalm-schnee-nov-2026.jpg'
MON = {'januar': 1, 'februar': 2, 'märz': 3, 'april': 4, 'mai': 5, 'juni': 6, 'juli': 7, 'august': 8,
       'september': 9, 'oktober': 10, 'november': 11, 'dezember': 12}
AUTOR = {'@type': 'Person', 'name': 'Fatih Özhan', 'url': BASE + '/about.html'}
VERLAG = {'@type': 'Organization', 'name': 'alpenexperte.de', 'url': BASE + '/',
          'logo': {'@type': 'ImageObject', 'url': BASE + '/images/logo.svg'}}


VORLAGE_BILDER = ['https://alpenexperte.de/images/Schliersee.jpg', 'https://alpenexperte.de/images/obere-firstalm-schnee-nov-2026.jpg']


def dateien():
    out = subprocess.run(['git', 'ls-files', '*.html'], cwd=ROOT, capture_output=True, text=True).stdout.split()
    neu = subprocess.run(['git', 'ls-files', '--others', '--exclude-standard', '*.html'], cwd=ROOT, capture_output=True, text=True).stdout.split()
    return [f for f in sorted(set(out + neu)) if not f.startswith(('_', 'node_modules')) and f != 'offline.html']


TITEL_FIX = {
 'content/winter/skitouren/index.html': 'Skitouren Spitzingsee: aktuelle Verhältnisse und vier Touren',
 'content/kultur_geschichte/spitzing-chronik.html': 'Chronik Spitzingsee: Hütten, Valepp &amp; Geschichte | alpenexperte.de',
}
DESC_FIX = {
 'produktvergleich.html': 'Produktsuche im Sortiment von Lucky Bike (Partnerlink): Gravelbikes, E-Bikes und Rad-Zubehör direkt durchsuchen.',
}


def kurz(t):
    roh = html.unescape(t)
    if len(roh) <= 65:
        return t
    s = re.sub(r'^\d+\.\s+', '', roh)
    s = re.sub(r'\s*\|\s*\w+-Kompendium', '', s)
    s = s.replace(' – mit Quellen', '').replace(' mit Quellen', '')
    if len(s) > 65:
        s = re.sub(r'\s*\|\s*(alpenexperte\.de|alpenexperte.de)\s*$', '', s)
    elif not re.search(r'\|\s*(alpenexperte\.de|alpenexperte.de)\s*$', s):
        pass
    s = re.sub(r'\|\s*alpenexperte.de\s*$', '| alpenexperte.de', s)
    return html.escape(s, quote=False)


def stand(text):
    m = re.search(r'Stand[:\s]+(\d{1,2})\.\s*(\d{1,2})\.\s*(20\d\d)', text)
    if m:
        return f'{m.group(3)}-{int(m.group(2)):02d}-{int(m.group(1)):02d}'
    m = re.search(r'Stand[:\s]+(\d{1,2})\.\s*([A-Za-zäÄ]+)\s+(20\d\d)', text)
    if m and m.group(2).lower() in MON:
        return f'{m.group(3)}-{MON[m.group(2).lower()]:02d}-{int(m.group(1)):02d}'
    m = re.search(r'Stand[:\s]+([A-Za-zäÄ]+)\s+(20\d\d)', text)
    if m and m.group(1).lower() in MON:
        return f'{m.group(2)}-{MON[m.group(1).lower()]:02d}-01'
    return None


OHNE_DATUM = {'impressum.html', 'haftungsausschluss.html', 'kontakt.html', 'produktvergleich.html', 'datenschutz.html'}


def git_datum(rel):
    geaendert = subprocess.run(['git', 'status', '--porcelain', rel], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    if geaendert:
        import datetime
        return datetime.date.today()
    out = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', rel], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    if out:
        import datetime
        return datetime.date.fromisoformat(out)
    return None


AUTOR_SEITEN = {
 'gravel.html': 'Gravel ist mein Steckenpferd – die Touren mit dem Vermerk „selbst gefahren“ kenne ich aus eigener Erfahrung.',
 'content/wandern/index.html': 'Die meisten Wanderrouten rund um den Spitzingsee bin ich selbst gegangen.',
 'huetten.html': 'Viele der Hütten kenne ich von meinen eigenen Touren und aus Gesprächen mit Gästen auf der Alm.',
 'content/winter/firstalm-rodelbahn.html': 'Die Rodelbahn beginnt vor meiner Haustür.',
 'content/kultur_geschichte/firstalm-geschichte.html': 'Die Geschichte des Hauses sammle ich aus alten Ansichtskarten, Chroniken und Gesprächen mit Gästen.',
 'content/winter/rodeln-familie.html': 'Die Hausbahn an der Oberen Firstalm erlebe ich jeden Winter aus nächster Nähe.',
 'content/winter/schneeschuh/firstalm.html': 'Den Weg zur Oberen Firstalm gehe ich im Winter fast täglich.',
}


def autorbox(rel):
    return ('<!--AUTOR--><p style="max-width:1100px;margin:22px auto;padding:0 16px;font-size:.88rem;color:#4b5563;line-height:1.55;"><strong>Aus erster Hand, Obere Firstalm (1.375 m)</strong> · '
            + AUTOR_SEITEN[rel] + ' <a href="/about.html" style="color:#15803d;font-weight:700;">Mehr über alpenexperte.de →</a></p><!--/AUTOR-->')


def main():
    import rechtslinks_inject; rechtslinks_inject.main()
    import breadcrumb_inject; breadcrumb_inject.main()
    import analytics_inject; analytics_inject.main()
    for rel in dateien():
        p = os.path.join(ROOT, rel)
        s = open(p, encoding='utf-8').read()
        if re.search(r'<meta name="robots" content="[^"]*noindex', s):
            continue
        alt = s
        url = BASE + '/' + rel if rel != 'index.html' else BASE + '/'
        can = re.search(r'<link rel="canonical" href="([^"]+)"', s)
        if can:
            url = can.group(1)
        # Titel
        if rel in TITEL_FIX:
            s = re.sub(r'<title>.*?</title>', '<title>' + TITEL_FIX[rel] + '</title>', s, count=1, flags=re.S)
        if rel in DESC_FIX and not re.search(r'<meta name="description"', s):
            s = s.replace('</title>', '</title>\n<meta name="description" content="' + DESC_FIX[rel] + '">', 1)
        s = re.sub(r'<title>(.*?)</title>', lambda m: f'<title>{kurz(m.group(1).strip())}</title>', s, count=1, flags=re.S)
        titel = html.unescape(re.search(r'<title>(.*?)</title>', s, re.S).group(1)) if '<title>' in s else ''
        # Description
        if not re.search(r'<meta name="description"', s):
            og = re.search(r'<meta property="og:description" content="([^"]*)"', s)
            if og:
                s = s.replace('</title>', f'</title>\n<meta name="description" content="{og.group(1)}">', 1)
        desc = re.search(r'<meta name="description" content="([^"]*)"', s)
        desc = html.unescape(desc.group(1)) if desc else ''
        # og:image
        body = s[s.find('<main'):] if '<main' in s else s
        img = None
        for m in re.finditer(r'<img\b[^>]*src="(/images/[^"?]+)', body):
            cand = m.group(1)
            if cand.endswith('.webp'):
                basis = re.sub(r'-800\.webp$|\.webp$', '', cand)
                for ext in ('.jpg', '.jpeg', '.png', '.JPG'):
                    if os.path.exists(os.path.join(ROOT, __import__('urllib.parse').parse.unquote(basis + ext).lstrip('/'))):
                        cand = basis + ext; break
            if 'logo' not in cand and not cand.endswith('.svg'):
                img = cand
                break
        fb = '/images/Gravel Pause.jpg' if rel.startswith('content/gravel/') else '/images/wandern-brecherspitz.jpg' if rel.startswith('content/wandern/') else FALLBACK_IMG
        img = BASE + (img or fb).replace(' ', '%20')
        # Vorlagen-Bild (aus restaurants.html kopiert) durch eigenes Bild ersetzen
        if rel != 'restaurants.html' and img:
            for vorlage in VORLAGE_BILDER:
                if vorlage in s and vorlage != img:
                    s = s.replace(f'content="{vorlage}"', f'content="{img}"')
        # LCP: erstes Inhaltsbild nicht verzögert laden
        mi = s.find('<main')
        if mi > 0:
            m1 = re.search(r'<img\b[^>]*>', s[mi:])
            if m1 and '/images/' in m1.group(0) and 'logo' not in m1.group(0):
                tag = m1.group(0)
                neu = tag.replace(' loading="lazy"', '')
                if 'fetchpriority' not in neu:
                    neu = neu.replace('<img ', '<img fetchpriority="high" ', 1)
                s = s[:mi] + s[mi:].replace(tag, neu, 1)
        if 'property="og:image"' not in s:
            s = s.replace('</title>', f'</title>\n<meta property="og:image" content="{img}">', 1)
        else:
            m = re.search(r'<meta property="og:image" content="([^"]+)"', s)
            if m:
                img = m.group(1) if m.group(1).startswith('http') else BASE + m.group(1)
        if 'name="twitter:image"' not in s:
            s = s.replace('</title>', f'</title>\n<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:image" content="{img}">', 1) if 'name="twitter:card"' not in s else s.replace('</title>', f'</title>\n<meta name="twitter:image" content="{img}">', 1)
        # hreflang DE/EN
        if rel in ('index.html', 'content/en/index.html') and 'hreflang="x-default"' not in s:
            s = s.replace('</head>', '<link rel="alternate" hreflang="de" href="https://alpenexperte.de/">\n<link rel="alternate" hreflang="en" href="https://alpenexperte.de/content/en/index.html">\n<link rel="alternate" hreflang="x-default" href="https://alpenexperte.de/">\n</head>', 1)
        # JSON-LD (nur wenn die Seite noch keines hat oder unseres)
        s = re.sub(r'<!--LD-->.*?<!--/LD-->\n?', '', s, flags=re.S)
        if 'application/ld+json' not in s:
            crumbs = [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': BASE + '/'}]
            nav = re.search(r'<nav aria-label="Breadcrumb"[^>]*>(.*?)</nav>', s, re.S)
            if nav:
                for m in re.finditer(r'<a href="([^"]+)"[^>]*>(.*?)</a>', nav.group(1)):
                    if m.group(1) in ('/', '/index.html'):
                        continue
                    crumbs.append({'@type': 'ListItem', 'position': len(crumbs) + 1,
                                   'name': html.unescape(re.sub('<[^>]+>', '', m.group(2))).strip(),
                                   'item': BASE + m.group(1) if m.group(1).startswith('/') else m.group(1)})
            h1 = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
            name = html.unescape(re.sub('<[^>]+>', ' ', h1.group(1))).strip() if h1 else titel
            name = re.sub(r'\s+', ' ', name)
            if rel != 'index.html':
                crumbs.append({'@type': 'ListItem', 'position': len(crumbs) + 1, 'name': name, 'item': url})
            seite = {'@context': 'https://schema.org', '@type': 'WebPage', 'name': titel, 'headline': name[:110],
                     'description': desc, 'url': url, 'inLanguage': 'de-DE' if 'lang="en"' not in s else 'en',
                     'image': img, 'author': AUTOR, 'publisher': VERLAG,
                     'breadcrumb': {'@type': 'BreadcrumbList', 'itemListElement': crumbs}}
            d = stand(re.sub('<[^>]+>', ' ', s))
            if d:
                seite['dateModified'] = d
            ld = '<!--LD--><script type="application/ld+json">' + json.dumps(seite, ensure_ascii=False) + '</script><!--/LD-->\n'
            s = s.replace('</head>', ld + '</head>', 1)
        # Autorenkasten vor den Quellen bzw. am Ende des Hauptinhalts
        s = re.sub(r'<!--AUTOR-->.*?<!--/AUTOR-->', '', s, flags=re.S)
        if rel in AUTOR_SEITEN and '</main>' in s:
            mq = re.search(r'<h2[^>]*>[^<]*Quellen[^<]*</h2>', s)
            pos = mq.start() if mq else s.find('</main>')
            s = s[:pos] + autorbox(rel) + s[pos:]
        # Datum, wenn die Seite keins nennt
        s = re.sub(r'<!--DATUM-->.*?<!--/DATUM-->', '', s, flags=re.S)
        if rel not in OHNE_DATUM and not re.search(r'(Stand|Aktualisiert|aktualisiert)[^<]{0,30}20\d\d', re.sub(r'<script.*?</script>', '', s, flags=re.S)) and '</main>' in s:
            d = git_datum(rel)
            if d:
                s = s.replace('</main>', f'<!--DATUM--><p style="max-width:1100px;margin:8px auto 24px;padding:0 16px;font-size:.85rem;color:#4b5563;">{"Last updated" if 'lang="en"' in s else "Zuletzt aktualisiert"}: {d.day}.{d.month}.{d.year}</p><!--/DATUM--></main>', 1)
        if s != alt:
            open(p, 'w', encoding='utf-8').write(s)


def _wz():
    try:
        import werkzeug_inject; werkzeug_inject.main()
    except Exception as e:
        print('werkzeug_inject:', e)

_alt_main = main
def main():
    _alt_main(); _wz()
    import amazon_hinweis_inject; amazon_hinweis_inject.main()
    import tageslicht_inject; tageslicht_inject.main()
    import rtab_inject; rtab_inject.main()
    import nav_werkzeuge_inject; nav_werkzeuge_inject.main()
    import css_build; css_build.main()
    import vorschau_inject; vorschau_inject.main()

if __name__ == '__main__':
    main()
    print('seo ok')
