"""Gemeinsamer Kasten „Abend an der Oberen Firstalm planen“ für Rodelbahn, Sternenhimmel und Übernachten."""


def ABEND(ohne=''):
    """ohne: 'rodel', 'sterne' oder 'uebernachten' – der Link auf die eigene Seite entfällt."""
    rodel = '' if ohne == 'rodel' else ' (<a href="/content/winter/firstalm-rodelbahn.html#rodelwetter">Rodelwetter</a>)'
    sterne = ('Danach ist die Bahn dunkel – in klaren Nächten der Moment für den Sternenhimmel.'
              + ('' if ohne == 'sterne' else ' <a href="/content/sternenhimmel/index.html#heute">Was heute am Himmel steht →</a>'))
    bleiben = ('' if ohne == 'uebernachten' else
               '<li><strong>Nicht mehr runter?</strong> Einfach oben bleiben: <a href="/content/uebernachten/index.html">Zimmer an der Firstalm</a>.</li>')
    return (
        '<div id="abend" style="background:#fffbeb;border:1px solid #f59e0b;border-radius:12px;padding:14px 16px;margin:14px 0 18px;color:#1f2933;line-height:1.6;scroll-margin-top:140px;">'
        '<h3 style="margin:0 0 8px;color:#92400e;font-size:1.1rem;">🌙 Einen Winterabend an der Oberen Firstalm planen</h3>'
        '<ol style="margin:0 0 8px;padding-left:20px;">'
        f'<li><strong>Wetter checken</strong>{rodel} – trocken und windstill ist ideal.</li>'
        '<li><strong>Tisch reservieren</strong> – an Winterabenden wird es voll: '
        '<a href="https://www.firstalm.de/" target="_blank" rel="noopener">firstalm.de</a> oder <a href="tel:+4980267302">08026 7302</a>.</li>'
        '<li><strong>Aufsteigen</strong>: vom Spitzingsattel etwa 40 Minuten auf der beleuchteten Rodelbahn.</li>'
        '<li><strong>Essen</strong> – die Küche hat bis 21 Uhr offen. Mein Menü-Tipp steht unten.</li>'
        '<li><strong>Abfahrt</strong> mit dem Schlitten – die Bahn ist von Dezember bis Mitte März bis 22:30 Uhr beleuchtet, Leihschlitten 7 €.</li>'
        f'<li>{sterne}</li>'
        f'{bleiben}'
        '</ol>'
        '<div style="background:#fff;border-radius:10px;padding:10px 12px;border:1px solid #fde68a;">'
        '<strong>🍽️ Mein Menü-Tipp für den Abend</strong> <small style="color:#6b7280;">(Fatih, arbeitet auf der Oberen Firstalm)</small>'
        '<ul style="margin:6px 0 0;padding-left:18px;">'
        '<li><strong>Vorspeise:</strong> unsere legendären Brezenchips</li>'
        '<li><strong>Suppe:</strong> Gulaschsuppe – für mich die beste der Region</li>'
        '<li><strong>Hauptgang:</strong> Wildburger oder Spinatknödel</li>'
        '<li><strong>Nachspeise:</strong> fluffiger Kaiserschmarrn, ohne Rosinen, mit Zwetschgen- und Apfelkompott</li>'
        '</ul>'
        '<small style="color:#6b7280;display:block;margin-top:6px;">Persönliche Empfehlung, keine bezahlte Werbung. Karte und Preise können sich ändern – aktuell bei der Alm erfragen.</small>'
        '</div></div>')
