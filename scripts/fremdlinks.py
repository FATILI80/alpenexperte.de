#!/usr/bin/env python3
"""Wertet die Prüfung der fremden Links aus (lychee, .github/workflows/fremdlinks.yml). Aufruf: fremdlinks.py lychee.json
TOT = 404, 410 oder Adresse gibt es nicht mehr. UNSICHER = Zeitüberschreitung, Serverfehler oder Sperre für Programme: von Hand ansehen, nie allein deshalb löschen."""
import collections, json, re, sys
d = json.load(open(sys.argv[1])); tot, uns = collections.defaultdict(set), collections.defaultdict(set)
for art in ('error_map', 'timeout_map', 'fail_map'):
    for datei, L in (d.get(art) or {}).items():
        for x in L:
            st = x.get('status') or {}; code = st.get('code') if isinstance(st, dict) else None; txt = (st.get('text') or '') + ' ' + str(st.get('details') or '') if isinstance(st, dict) else str(st)
            k = (x['url'], code or re.sub(r'\s+', ' ', txt)[:90])
            weg = code in (404, 410) or re.search(r'dns|resolve|name or service|failed to lookup', txt, re.I)
            (tot if weg else uns)[k].add(datei.replace('./', ''))
for name, m in (('TOT', tot), ('UNSICHER', uns)):
    for (u, c), f in sorted(m.items()): print(name, c, u, '|', ', '.join(sorted(f)[:4]) + (f' und {len(f) - 4} weitere' if len(f) > 4 else ''))
print(f"ERGEBNIS Fremde Links: {d.get('total', '?')} geprüft, {len(tot)} tot, {len(uns)} unsicher")
