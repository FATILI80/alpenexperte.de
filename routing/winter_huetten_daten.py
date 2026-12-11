"""Liest die winteroffenen Hütten aus huetten_build.py (ohne die Seite zu bauen) und leitet Winter-Ruhetage ab."""
import re
WT = {'Mo': 1, 'Montag': 1, 'Di': 2, 'Dienstag': 2, 'Mi': 3, 'Mittwoch': 3, 'Do': 4, 'Donnerstag': 4, 'Fr': 5, 'Freitag': 5, 'Sa': 6, 'Samstag': 6, 'So': 0, 'Sonntag': 0}
def lade():
    src = open('routing/huetten_build.py', encoding='utf-8').read()
    src = src[:src.index('\nfor h in ALLE:')]
    ns = {'__name__': 'huettendaten'}; exec(compile(src, 'huetten_build.py', 'exec'), ns)
    out = []
    for sek_id, sek_titel, liste in ns['SEKTIONEN']:
        for h in liste:
            if 'w' not in h.get('tags', ''): continue
            g = next((v for k, v in h.get('f', []) if k == 'Geöffnet'), '')
            txt = re.sub(r'<[^>]+>', '', g)
            ruhe = []
            m = re.search(r'Winter ((?:Mo|Di|Mi|Do|Fr|Sa|So)(?:/(?:Mo|Di|Mi|Do|Fr|Sa|So))*) Ruhetag', txt)
            if m: ruhe = [WT[x] for x in m.group(1).split('/')]
            else:
                m = re.search(r'((?:Mo|Di|Mi|Do|Fr|Sa|So)(?:/(?:Mo|Di|Mi|Do|Fr|Sa|So))+) Ruhetag', txt) or re.search(r'(Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonntag) Ruhetag', txt) or re.search(r'Ruhetag laut \w+ (Montag|Dienstag|Mittwoch|Donnerstag|Freitag)', txt)
                if m: ruhe = [WT[x] for x in m.group(1).split('/')]
            zu = re.search(r'Hüttenruhe (\d+)\.(\d+)\.–(\d+)\.(\d+)\.(\d{4})', txt)
            out.append({'id': h['id'], 'name': h['name'], 'bereich': sek_titel, 'text': txt or 'Öffnungszeiten im Hüttenführer nicht angegeben', 'ruhe': ruhe,
                        'zu': [int(zu.group(5)), int(zu.group(2)), int(zu.group(1)), int(zu.group(4)), int(zu.group(3))] if zu else None})
    return out
if __name__ == '__main__':
    for h in lade(): print(h['name'], h['ruhe'], h['zu'], '|', h['text'][:70])
