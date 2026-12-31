#!/usr/bin/env python3
"""Wertet die Prüfung der fremden Links aus (lychee, .github/workflows/fremdlinks.yml). Aufruf: fremdlinks.py lychee.json
TOT = 404, 410 oder Adresse gibt es nicht mehr. UNSICHER = Zeitüberschreitung, Serverfehler oder Sperre für Programme: von Hand ansehen, nie allein deshalb löschen."""
import collections, json, re, sys
d = json.load(open(sys.argv[1])); tot, uns = collections.defaultdict(set), collections.defaultdict(set)
for art in ('error_map', 'timeout_map', 'fail_map'):
    for datei, L in (d.get(art) or {}).items():
        for x in L:
            st = x.get('status') or {}; code = st.get('code') if isinstance(st, dict) else None; txt = (st.get('text') or '') + ' ' + str(st.get('details') or '') if isinstance(st, dict) else str(st)
            if 'building URL' in x['url'] or not x['url'].startswith('http'): continue  # Adressen der eigenen Seite prüft routing/linkcheck.py
            if '(cached)' in txt: txt = 'wie oben'
            k = (x['url'], code or re.sub(r'\s+', ' ', txt)[:90])
            weg = code in (404, 410) or re.search(r'dns|resolve|name or service|failed to lookup', txt, re.I)
            (tot if weg else uns)[k].add(datei.replace('./', ''))
GESPERRT = re.compile(r'https?://([\w-]+\.)*(bayern\.de|theuiaa\.org|geologie\.ac\.at)/')  # antworten auf Rechner von GitHub nicht (31.12.2026), im Browser einzeln ansehen
stumm = {u for (u, c) in uns if GESPERRT.match(u)}
for k in [k for k in uns if k[0] in stumm]: del uns[k]
if stumm: print(f'NICHT PRÜFBAR von GitHub aus: {len(stumm)} Adressen, vor allem Behörden (bayern.de)')
for name, m in (('TOT', tot), ('UNSICHER', uns)):
    for (u, c), f in sorted(m.items()): print(name, c, u, '|', ', '.join(sorted(f)[:4]) + (f' und {len(f) - 4} weitere' if len(f) > 4 else ''))
print(f"ERGEBNIS Fremde Links: {d.get('successful', '?')} erreichbar, {len(tot)} tot, {len(uns)} unsicher")
