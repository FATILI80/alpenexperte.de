"""Haengt die vier Grafiken aus content/schule/index.html an das Themenfeld (data/klima-themen.json). Nach forschung_build laufen lassen."""
import re, json
P = 'data/klima-themen.json'; T = [t for t in json.load(open(P, encoding='utf-8')) if 'svg' not in t]; s = open('content/schule/index.html', encoding='utf-8').read()
N = [('Schneehöhe', 'Wie viel Schnee lag früher?', 'Mittlere Schneehöhe von Dezember bis März in Zentimetern, je Winter. In den zehn Wintern bis 2006 waren es im Schnitt 74 cm, in den zehn Wintern ab 1961 rund 120 cm. Die Winter schwanken stark. Gemessen an der Schwarzenkopfhütte (1.336 m), 2006 endet die Reihe, weil die Station umgezogen ist. Quelle: Deutscher Wetterdienst.', 'Mittlere Schneehöhe Dezember bis März je Winter'),
     ('Vorhersage', 'Wie gut war die Vorhersage für Heiligabend?', 'Vorhergesagt am Tag davor für die Brecherspitz. Im Schnitt lag sie 1,2 °C daneben, am Nachmittag fast drei Grad. Quellen: Deutscher Wetterdienst, Bayerisches Landesamt für Umwelt.', 'Vorhergesagte und gemessene Temperatur an Heiligabend'),
     ('See und Berg', 'Mittags im Winter: Wo ist es wärmer?', 'So war es am 22. Dezember 2026 um 12 Uhr. Kalte Luft ist schwer und sammelt sich im Tal, darüber liegt die mildere. An den meisten Tagen ist es oben kälter. Quelle: Bayerisches Landesamt für Umwelt.', 'Am 22. Dezember mittags: See'),
     ('Löwenzahn', 'Blüht der Löwenzahn früher?', 'Ja, rund 12 Tage. Beobachtet in den Tälern rundherum seit 1951. Die Striche zeigen den Durchschnitt für 1961 bis 1990 und für 1997 bis 2026. Quelle: Deutscher Wetterdienst.', 'Beginn der Löwenzahnblüte 1951 bis 2026')]
for k, t, x, a in N:
    i = s.index(f'aria-label="{a}'); i = s.rindex('<svg', 0, i); g = s[i:s.index('</svg>', i) + 6]; g = re.sub(r'(<svg[^>]*?) style="[^"]*"', r'\1', g, count=1); T.append({'kurz': k, 'titel': t, 'satz': x, 'svg': g})
open(P, 'w', encoding='utf-8').write(json.dumps(T, ensure_ascii=False, separators=(',', ':'))); print('ok', P, len(T))
