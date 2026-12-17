"""Grafiken für das Kapitel „Der Wald ist krank“ (Natur am Spitzing).
Werte von Hand aus den amtlichen Berichten übernommen – Quellen stehen im Kapitel."""

HELL, DUNKEL, TXT, GRID = '#a7c4b0', '#2e7d32', '#1f2933', '#e2e8f0'


def paare(titel, erkl, alt, neu, zeilen, aria, quelle):
    """zeilen: (Name, alter Wert, neuer Wert, Hinweis-Text oder '')"""
    breite, links, rechts = 380, 98, 44
    zh = 46
    hoehe = 34 + zh * len(zeilen) + 16
    maxw = 50.0
    sk = (breite - links - rechts) / maxw
    s = [f'<svg viewBox="0 0 {breite} {hoehe}" style="width:100%;height:auto;display:block;font-family:system-ui,sans-serif" role="img" aria-label="{aria}">']
    # Legende
    s.append(f'<rect x="{links}" y="6" width="12" height="12" rx="3" fill="{HELL}"/><text x="{links+17}" y="16" font-size="12" fill="{TXT}">{alt}</text>')
    s.append(f'<rect x="{links+70}" y="6" width="12" height="12" rx="3" fill="{DUNKEL}"/><text x="{links+87}" y="16" font-size="12" fill="{TXT}">{neu}</text>')
    for v in range(0, 51, 25):
        x = links + v * sk
        s.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="28" y2="{hoehe-16}" stroke="{GRID}" stroke-width="1"/>')
        s.append(f'<text x="{x:.1f}" y="{hoehe-3}" text-anchor="middle" font-size="11" fill="#4b5563">{v} %</text>')
    y = 34
    for name, a, b, hinweis in zeilen:
        s.append(f'<text x="{links-8}" y="{y+19}" text-anchor="end" font-size="13" font-weight="600" fill="{TXT}">{name}</text>')
        for i, (w, f, lab) in enumerate(((a, HELL, alt), (b, DUNKEL, neu))):
            yy = y + 4 + i * 17
            bw = max(w * sk, 2)
            s.append(f'<g><title>{name}, {lab}: {str(w).replace(".", ",")} %</title>'
                     f'<rect x="{links}" y="{yy}" width="{bw:.1f}" height="14" rx="4" fill="{f}"/>'
                     f'<text x="{links+bw+4:.1f}" y="{yy+11}" font-size="12" fill="{TXT}">{str(w).replace(".", ",")} %</text></g>')
        y += zh
    s.append('</svg>')
    return ('<div style="background:#fff;border:1px solid #cbd5e1;border-radius:12px;padding:14px 16px;margin:14px 0;">'
            f'<h3 style="margin:0 0 4px;color:#14532d;font-size:1.05rem;">{titel}</h3>'
            f'<p style="margin:0 0 8px;font-size:.9rem;color:#374151;">{erkl}</p>' + ''.join(s)
            + f'<p style="margin:6px 0 0;font-size:.8rem;color:#4b5563;">{quelle}</p></div>')


KRONEN = paare('🌲 Kronenzustand in Bayern',
               'Anteil der Bäume mit deutlichen Schäden (ab 26 % Nadel- oder Blattverlust, Schadstufen 2–4). Tippe auf einen Balken für den Wert.',
               '2024', '2025',
               [('Alle Arten', 37.4, 38.8, ''), ('Fichte', 36.2, 35.3, ''), ('Tanne', 25.4, 36.3, ''), ('Buche', 26.9, 22.4, '')],
               'Anteil deutlich geschädigter Bäume in Bayern 2024 und 2025 nach Baumart',
               'Daten: Waldzustandserhebung Bayern 2025 (StMELF) und waldwissen.net.')

VERBISS = paare('🦌 Verbiss an jungen Bäumen im Landkreis Miesbach',
                'Anteil der jungen Bäume, deren Leittrieb (die Spitze) von Reh, Hirsch oder Gams abgefressen wurde. Hochwild-Hegegemeinschaft Miesbach.',
                '2021', '2024',
                [('Tanne', 16, 26, ''), ('Edellaubholz', 26, 30, ''), ('Buche', 15, 13, ''), ('Fichte', 2, 1, '')],
                'Leittriebverbiss 2021 und 2024 in der Hochwild-Hegegemeinschaft Miesbach nach Baumart',
                'Daten: Forstliches Gutachten zur Situation der Waldverjüngung 2024, AELF Holzkirchen.')
